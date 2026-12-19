"""Sharp-book EV+ for full games (moneyline, spread, total), Outlier-style. Added 12/3 (Deon).

  python3 sharp_ev.py YYYY-MM-DD          -> slate/MMDD/sharp_ev.csv (every side priced, EV+ tags), from the newest odds_raw_*.json
  python3 sharp_ev.py grade YYYY-MM-DD    -> appends that day's EV+ tags with results to sharp_ev_log.csv, rewrites sharp_ev_report.md
  python3 sharp_ev.py backtest            -> Circa-only replay over every past slate with odds_raw files (no Pinnacle history)

How it works (same as Outlier's "Expected Value+" panel):
 1. Take the SHARP book's two prices for a market: Pinnacle (pulled separately in fetch_lines.py, raw['sharp']) and
    Circa (circasports, in the normal US pull). Each sharp is priced on its own, so we can compare them.
 2. Remove the vig five ways: multiplicative, additive, power, Shin, probit -> fair chance per side; 'avg' = mean of the five.
 3. Compare to the BEST soft price for the same side and point at the US books (sharps excluded):
    EV = fair chance x decimal payout - 1; full Kelly = EV / (decimal - 1).
 4. Tag EV+ when EV(avg) >= 2% AND EV(power) >= 0 (power is the harshest on underdogs, so this guards against
    multiplicative over-rating longshots). Spreads/totals only use the sharp's own point.
Games already started at pull time keep the rows from the last pre-tip pull (live odds are never priced).
Deon's apps (Kalshi/Novig/DFS) are not in the odds feed: fair_avg is the price his app must BEAT to be +EV.
TRACKING: graded flat 1u at the best book price. Not a card rule until it has a sample."""
import sys, os, glob, json, math, datetime as dt
from statistics import NormalDist
import pandas as pd

ABB = {'Dallas Mavericks': 'DAL', 'Minnesota Timberwolves': 'MIN', 'San Antonio Spurs': 'SA', 'Denver Nuggets': 'DEN', 'Golden State Warriors': 'GS',
       'Los Angeles Clippers': 'LAC', 'LA Clippers': 'LAC', 'Los Angeles Lakers': 'LAL', 'Boston Celtics': 'BOS', 'Brooklyn Nets': 'BKN',
       'Cleveland Cavaliers': 'CLE', 'Miami Heat': 'MIA', 'New York Knicks': 'NY', 'Philadelphia 76ers': 'PHI', 'Washington Wizards': 'WSH',
       'New Orleans Pelicans': 'NO', 'Phoenix Suns': 'PHX', 'Sacramento Kings': 'SAC', 'Utah Jazz': 'UTAH', 'Houston Rockets': 'HOU',
       'Chicago Bulls': 'CHI', 'Oklahoma City Thunder': 'OKC', 'Atlanta Hawks': 'ATL', 'Charlotte Hornets': 'CHA', 'Indiana Pacers': 'IND',
       'Orlando Magic': 'ORL', 'Milwaukee Bucks': 'MIL', 'Portland Trail Blazers': 'POR', 'Memphis Grizzlies': 'MEM', 'Toronto Raptors': 'TOR',
       'Detroit Pistons': 'DET'}
SHARPS = ('pinnacle', 'circasports')
NOT_SOFT = set(SHARPS) | {'kalshi', 'novig', 'betfair_ex_eu', 'betfair_ex_uk', 'betfair_ex_au', 'matchbook'}
EV_MIN, LOG, REPORT = 0.02, 'sharp_ev_log.csv', 'sharp_ev_report.md'
N = NormalDist()


def imp(o): return -o / (-o + 100) if o < 0 else 100 / (o + 100)
def dec(o): return 1 + (o / 100 if o > 0 else 100 / -o)
def american(p):
    if p <= 0 or p >= 1: return None
    return round(-100 * p / (1 - p)) if p >= 0.5 else round(100 * (1 - p) / p)


def _solve(f, lo, hi):
    """bisection for an increasing-or-decreasing f with a sign change on [lo, hi]"""
    flo = f(lo)
    for _ in range(100):
        mid = (lo + hi) / 2; fm = f(mid)
        if (fm > 0) == (flo > 0): lo, flo = mid, fm
        else: hi = mid
    return (lo + hi) / 2


def devig(o1, o2):
    """fair chance of side 1 by five methods (+ avg) from a two-way price"""
    p = [imp(o1), imp(o2)]; S = sum(p)
    out = {'mult': p[0] / S, 'add': p[0] - (S - 1) / 2}
    k = _solve(lambda k: p[0] ** k + p[1] ** k - 1, 1.0, 5.0); out['power'] = p[0] ** k
    def shin(z, x): return (math.sqrt(z * z + 4 * (1 - z) * x * x / S) - z) / (2 * (1 - z))
    z = _solve(lambda z: shin(z, p[0]) + shin(z, p[1]) - 1, 0.0, 0.4); out['shin'] = shin(z, p[0])
    q = [N.inv_cdf(x) for x in p]
    c = _solve(lambda c: N.cdf(q[0] - c) + N.cdf(q[1] - c) - 1, 0.0, 1.0); out['probit'] = N.cdf(q[0] - c)
    out['avg'] = sum(out[m] for m in ('mult', 'add', 'power', 'shin', 'probit')) / 5
    return out, S - 1


def two_way(game, book, mkey):
    """{side: (price, point)} for one book's market"""
    for b in game.get('bookmakers', []):
        if b['key'] != book: continue
        for m in b['markets']:
            if m['key'] == mkey:
                return {o['name']: (o['price'], o.get('point')) for o in m['outcomes']}
    return None


def price_slate(raw, date):
    pulled = dt.datetime.fromisoformat(raw['pulled_at'])
    sharp_by_id = {g['id']: g for g in raw.get('sharp', [])}
    rows = []
    for g in raw['games']:
        if dt.datetime.fromisoformat(g['commence_time'].replace('Z', '+00:00')) <= pulled: continue   # live: never price
        home, away = ABB.get(g['home_team'], g['home_team']), ABB.get(g['away_team'], g['away_team'])
        books = {'circasports': g}
        if g['id'] in sharp_by_id: books['pinnacle'] = sharp_by_id[g['id']]
        for sharp, src in books.items():
            for mkey, mk in (('h2h', 'ML'), ('spreads', 'SPREAD'), ('totals', 'TOTAL')):
                sh = two_way(src, sharp, mkey)
                if not sh or len(sh) != 2: continue
                names = list(sh)
                for i, side in enumerate(names):
                    other = names[1 - i]
                    (o1, pt), (o2, _) = sh[side], sh[other]
                    fair, vig = devig(o1, o2)
                    best, bbook = None, ''
                    for b in g['bookmakers']:
                        if b['key'] in NOT_SOFT: continue
                        s = two_way(g, b['key'], mkey)
                        if not s or side not in s or s[side][1] != pt: continue
                        if best is None or dec(s[side][0]) > dec(best): best, bbook = s[side][0], b['key']
                    lab = ABB.get(side, side)
                    r = dict(date=date, game=f'{away}@{home}', market=mk, side=lab, point=pt, sharp=sharp,
                             sharp_price=o1, sharp_other=o2, vig=round(vig, 4), width=abs(abs(o1) - abs(o2)) if (o1 < 0) != (o2 < 0) else abs(o1 - o2),
                             fair_avg=american(fair['avg']), fair_mult=american(fair['mult']), best_price=best, best_book=bbook,
                             commence=g['commence_time'], pulled_at=raw['pulled_at'])
                    for m in ('mult', 'add', 'power', 'shin', 'probit', 'avg'):
                        r[f'p_{m}'] = round(fair[m], 4)
                        r[f'ev_{m}'] = round(fair[m] * dec(best) - 1, 4) if best is not None else None
                    r['kelly_avg'] = round(r['ev_avg'] / (dec(best) - 1), 4) if best is not None else None
                    # 12/19 (Deon): Kalshi / Novig price for the same side and number (pulled with Pinnacle), EV vs this sharp's fair
                    for app in ('kalshi', 'novig'):
                        s = two_way(sharp_by_id.get(g['id'], {}), app, mkey)
                        ap = s[side][0] if s and side in s and s[side][1] == pt else None
                        r[f'{app}_price'] = ap
                        r[f'ev_{app}'] = round(fair['avg'] * dec(ap) - 1, 4) if ap is not None else None
                    r['tag'] = 'EV+' if best is not None and r['ev_avg'] >= EV_MIN and r['ev_power'] >= 0 else ''
                    rows.append(r)
    return pd.DataFrame(rows)


def build(date):
    D = f'slate/{date[5:7]}{date[8:10]}'
    files = sorted(glob.glob(f'{D}/odds_raw_*.json'))
    if not files: print('no odds_raw files'); return
    raw = json.load(open(files[-1]))
    new = price_slate(raw, date)
    out = f'{D}/sharp_ev.csv'
    if os.path.exists(out):     # keep pre-tip rows for games that have started / dropped off this pull
        old = pd.read_csv(out)
        keep = old[~old.game.isin(set(new.game))] if len(new) else old
        new = pd.concat([keep, new], ignore_index=True)
    if new.empty: print('nothing priced'); return
    new.to_csv(out, index=False)
    t = new[new.tag == 'EV+']
    print(f"sharp EV: {len(new)} sides priced, {len(t)} EV+ ({', '.join(sorted(set(new.sharp)))}) -> {out}")
    for r in t.itertuples():
        print(f"  EV+ [{r.sharp}] {r.game} {r.market} {r.side} {'' if pd.isna(r.point) else r.point} best {r.best_price:+g} ({r.best_book}) fair {r.fair_avg} ev {r.ev_avg:+.1%}")
    for app in ('kalshi', 'novig'):   # 12/19: sides where Deon's app itself beats the sharp fair price
        c = f'ev_{app}'
        if c not in new: continue
        a = new[(new[c] >= EV_MIN) & (new.sharp == 'pinnacle')]
        for r in a.itertuples():
            print(f"  {app.title()} EV+ {r.game} {r.market} {r.side} {'' if pd.isna(r.point) else r.point} {getattr(r, app + '_price'):+g} fair {r.fair_avg} ev {getattr(r, c):+.1%}")


def scores(date):
    D = f'slate/{date[5:7]}{date[8:10]}'
    if os.path.exists(f'{D}/espn_box.csv'):
        E = pd.read_csv(f'{D}/espn_box.csv')
        return {(g, tm): float(x) for (g, tm), x in E.groupby(['game', 'team']).PTS.sum().items()}
    return {}


def result(r, sc):
    a, h = r.game.split('@')
    if (r.game, a) not in sc or (r.game, h) not in sc: return None, None
    hs, as_ = sc[(r.game, h)], sc[(r.game, a)]
    if r.market == 'TOTAL':
        t = hs + as_; m = (t - r.point) if r.side == 'Over' else (r.point - t)
        return t, m
    mine, theirs = (hs, as_) if r.side == h else (as_, hs)
    m = mine - theirs + (0 if r.market == 'ML' else r.point)
    return f'{int(mine)}-{int(theirs)}', m


def grade(date):
    D = f'slate/{date[5:7]}{date[8:10]}'
    f = f'{D}/sharp_ev.csv'
    if not os.path.exists(f): print('no sharp_ev.csv for', date); return report()
    T = pd.read_csv(f); T = T[T.tag == 'EV+']
    sc = scores(date)
    rows = []
    for r in T.itertuples():
        actual, m = result(r, sc)
        if m is None: continue
        res = 'Push' if m == 0 else 'Win' if m > 0 else 'Loss'
        u = round(dec(r.best_price) - 1, 3) if res == 'Win' else 0.0 if res == 'Push' else -1.0
        rows.append(dict(date=date, game=r.game, market=r.market, side=r.side, point=r.point, sharp=r.sharp,
                         best_price=r.best_price, best_book=r.best_book, fair_avg=r.fair_avg, ev_avg=r.ev_avg,
                         ev_power=r.ev_power, kelly_avg=r.kelly_avg, actual=actual, result=res, units=u))
    if rows:
        L = pd.read_csv(LOG) if os.path.exists(LOG) else pd.DataFrame()
        if len(L): L = L[L.date != date]                       # re-grading a day replaces its rows
        pd.concat([L, pd.DataFrame(rows)], ignore_index=True).to_csv(LOG, index=False)
        print(f'{len(rows)} EV+ sides graded for {date} -> {LOG}')
    report()


def _line(g):
    w, l, p = (g.result == 'Win').sum(), (g.result == 'Loss').sum(), (g.result == 'Push').sum()
    u = g.units.sum(); n = w + l + p
    return f"| {w}-{l}" + (f"-{p}" if p else '') + f" | {w / max(w + l, 1):.1%} | {u:+.2f} | {u / max(n, 1):+.1%} |"


def report():
    if not os.path.exists(LOG): return
    L = pd.read_csv(LOG)
    out = ['# Sharp-book EV+ (Outlier-style) - tracking', '',
           f'_Built by `sharp_ev.py` from `{LOG}` (live since 2026-12-03). EV+ = best US book price beats the sharp book\'s '
           f'no-vig fair price by {EV_MIN:.0%}+ (average of 5 devig methods) and power-devig EV >= 0. Flat 1u at the best book price; '
           'his apps (Kalshi/Novig) may pay less or more. Pinnacle and Circa graded separately._', '']
    for title, key in (('By sharp book', ['sharp']), ('By sharp book and market', ['sharp', 'market'])):
        out += [f'## {title}', '', '| ' + ' | '.join(key) + ' | record | win % | units | ROI |', '|' + '---|' * (len(key) + 4)]
        for k, g in L.groupby(key):
            k = k if isinstance(k, tuple) else (k,)
            out.append('| ' + ' | '.join(map(str, k)) + ' ' + _line(g))
        out.append('')
    out += ['## By EV size (avg method, both sharps)', '', '| ev | record | win % | units | ROI |', '|---|---|---|---|---|']
    L['evb'] = pd.cut(L.ev_avg, [0, 0.03, 0.05, 0.10, 9], labels=['2-3%', '3-5%', '5-10%', '10%+'])
    for k, g in L.groupby('evb', observed=True): out.append(f'| {k} ' + _line(g))
    out += ['', '## Last 15', '', '| date | sharp | game | pick | price | fair | ev | result | units |', '|---|---|---|---|---|---|---|---|---|']
    for r in L.tail(15).itertuples():
        pick = f"{r.side} {'' if r.market == 'ML' else r.point} {r.market}".replace('  ', ' ')
        out.append(f'| {r.date} | {r.sharp} | {r.game} | {pick} | {r.best_price:+g} ({r.best_book}) | {r.fair_avg:+g} | {r.ev_avg:+.1%} | {r.result} | {r.units:+.2f} |')
    open(REPORT, 'w').write('\n'.join(out) + '\n')
    print('->', REPORT)


def backtest():
    """Circa-only replay: last pre-tip pull of each past slate vs final scores (nothing written to the live log)."""
    rows = []
    for D in sorted(glob.glob('slate/[01][0-9][0-3][0-9]')):
        mmdd = D[-4:]; date = f"2026-{mmdd[:2]}-{mmdd[2:]}"
        files = sorted(glob.glob(f'{D}/odds_raw_*.json'))
        if not files or not os.path.exists(f'{D}/espn_box.csv'): continue
        T = pd.concat([price_slate(json.load(open(f)), date) for f in files], ignore_index=True)
        if T.empty: continue
        T = T.sort_values('pulled_at').groupby(['game', 'market', 'side', 'sharp']).tail(1)   # last pre-tip price per side
        T = T[T.tag == 'EV+']; sc = scores(date)
        for r in T.itertuples():
            a, m = result(r, sc)
            if m is None: continue
            res = 'Push' if m == 0 else 'Win' if m > 0 else 'Loss'
            rows.append(dict(date=date, market=r.market, ev_avg=r.ev_avg, result=res,
                             units=round(dec(r.best_price) - 1, 3) if res == 'Win' else 0.0 if res == 'Push' else -1.0))
    B = pd.DataFrame(rows)
    if B.empty: print('no backtest rows'); return
    print(f"Circa backtest {B.date.min()}..{B.date.max()}: all {_line(B)}")
    for k, g in B.groupby('market'): print(f'  {k:6s} {_line(g)}')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'grade': [grade(d) for d in a[1:]]
    elif a and a[0] == 'backtest': backtest()
    elif a: build(a[0])
    else: print(__doc__)
