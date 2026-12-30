"""Upset watch (12/29/26, Deon). TRACKING ONLY: no units, never changes the card or the full-game rules.
  python3 upset_watch.py slate/MMDD   -> slate/MMDD/upset_watch.csv (tonight's candidates)
  python3 upset_watch.py grade        -> upset_watch_log.csv + upset_watch_report.md (rebuilt from every slate with final scores in ats_log.csv)
A candidate is the market UNDERDOG in a game where the model's spread is 6+ points friendlier to the dog than the market's.
  group watch   = dog of +9.5 or less (the 10/28-12/27 replay: 14 of 34 won outright vs the market's 32%, about +5u on the ML)
  group big_dog = dog of +10 or more (comparison only: 2 of 21 won outright in the replay)
Graded both ways, flat 1u, so we learn which pays: moneyline (median book price, and the Kalshi / Novig price when we have it)
and spread (at the listed spread price, -110 when missing). Replay = slates before 12/29 (the rule was picked after looking
at them, so not proof). Live = from 12/29 on. Lines are the slate's last saved lines.json; a price far from the pregame market (saved after tip) is\nreplaced by an estimate from the locked pregame no-vig chance (book) or dropped (Kalshi / Novig)."""
import sys, os, json, glob
import pandas as pd

LOG, REP = 'upset_watch_log.csv', 'upset_watch_report.md'
LIVE_FROM = '2026-12-29'
GAP, WATCH_MAX = 6.0, 9.5
COLS = ['date', 'game', 'group', 'dog', 'fav', 'dog_spread', 'model_spread_dog', 'gap', 'mkt_win', 'model_win',
        'ml_book', 'ml_kalshi', 'ml_novig', 'spread_price']


def mult(o):
    o = float(o); return 1 + o / 100 if o > 0 else 1 + 100 / abs(o)


def est(p):
    """book price estimate from the pregame no-vig chance (about 4.5% vig), used when the saved book price was in-game"""
    q = min(p * 1.045, 0.99); return round(100 * (1 - q) / q) if q < 0.5 else -round(100 * q / (1 - q))


def slate_date(D):
    m = os.path.basename(D.rstrip('/'))
    return f"{'2026' if m[:2] in ('10', '11', '12') else '2027'}-{m[:2]}-{m[2:]}"


def find(D):
    gf, lf = f'{D}/games.csv', f'{D}/lines.json'
    if os.path.exists(f'{D}/lines_pretip.json'): lf = f'{D}/lines_pretip.json'      # 12/30: last pre-tip line per game
    if os.path.exists(f'{D}/games_pretip.csv'): gf = f'{D}/games_pretip.csv'
    if not (os.path.exists(gf) and os.path.exists(lf)): return pd.DataFrame(columns=COLS)
    G = pd.read_csv(gf)
    if not {'model_spread_home', 'mkt_spread_home', 'mkt_home_win', 'p_home_win'} <= set(G.columns): return pd.DataFrame(columns=COLS)
    L = {f"{g['away']}@{g['home']}": g for g in json.load(open(lf)).get('games', [])}
    out = []
    for r in G.dropna(subset=['model_spread_home', 'mkt_spread_home', 'mkt_home_win', 'p_home_win']).itertuples():
        away, home = r.game.split('@')
        dog_home = r.mkt_home_win < 0.5
        # home spread s: home dog when s > 0. Dog's spread = |market spread|; model's view of the dog's spread on the same scale
        dog_spread = abs(r.mkt_spread_home)
        model_dog = r.model_spread_home if dog_home else -r.model_spread_home
        gap = dog_spread - model_dog   # gap > 0 = model friendlier to the dog than the market's spread
        if gap < GAP or dog_spread == 0: continue
        g = L.get(r.game, {}); apps = g.get('apps', {}) or {}
        i = 0 if dog_home else 1
        pw = r.mkt_home_win if dog_home else 1 - r.mkt_home_win
        def sane(o):
            # a saved price whose chance is far from the pregame no-vig market is an in-game price (lines saved after tip): drop it
            try: o = float(o)
            except Exception: return None
            if pd.isna(o) or o == 0: return None
            return o if abs(1 / mult(o) - pw) <= 0.08 else None
        def app_ml(a):
            try: return sane(apps[a]['ml'][i])
            except Exception: return None
        so = g.get('spread_odds') or [None, None]
        out.append(dict(date=slate_date(D), game=r.game, group='watch' if dog_spread <= WATCH_MAX else 'big_dog',
                        dog=home if dog_home else away, fav=away if dog_home else home, dog_spread=dog_spread,
                        model_spread_dog=round(model_dog, 1), gap=round(gap, 1),
                        mkt_win=round(r.mkt_home_win if dog_home else 1 - r.mkt_home_win, 3),
                        model_win=round(r.p_home_win if dog_home else 1 - r.p_home_win, 3),
                        ml_book=sane(g.get('ml_home') if dog_home else g.get('ml_away')) or est(pw),
                        ml_kalshi=app_ml('kalshi'), ml_novig=app_ml('novig'),
                        spread_price=(so[0] if dog_home else so[1]) if len(so) > 1 else None))
    return pd.DataFrame(out, columns=COLS)


def started_games(D):
    """games that have tipped, or left the odds feed (finished), per lines.json and the last saved file"""
    import datetime as dt
    now, st, live = dt.datetime.now(dt.timezone.utc), set(), set()
    try:
        for g in json.load(open(f'{D}/lines.json')).get('games', []):
            k = f"{g['away']}@{g['home']}"; live.add(k)
            if dt.datetime.fromisoformat(g['commence'].replace('Z', '+00:00')) < now: st.add(k)
    except Exception:
        pass
    return st, live


def run(D):
    c = find(D)
    # 12/30 fix: runs after tip read IN-GAME lines (12/29 night: IND +1860, MEM +26.5 showed up as 'dogs'). Like the card,
    # a game that has tipped (or left the feed) keeps its last pre-tip rows and never gets new ones.
    f = f'{D}/upset_watch.csv'; st, live = started_games(D)
    if os.path.exists(f):
        try:
            old = pd.read_csv(f)
            st |= set(old.game) - live
            c = pd.concat([old[old.game.isin(st)], c[~c.game.isin(st)]])[COLS]
        except Exception as e:
            print('upset_watch: old file unreadable, rebuilt:', e)
    else:
        c = c[~c.game.isin(st)]
    c.to_csv(f, index=False)
    print(f'{len(c)} upset-watch candidates ({(c.group == "watch").sum()} watch)')


def grade():
    A = pd.read_csv('ats_log.csv').drop_duplicates(['date', 'game'], keep='last')
    A = A.dropna(subset=['home_score', 'away_score'])
    rows = [find(D) for D in sorted(glob.glob('slate/[0-9][0-9][0-9][0-9]'))]
    rows = [r for r in rows if len(r)]
    if not rows: return
    C = pd.concat(rows).merge(A[['date', 'game', 'home', 'home_score', 'away_score']], on=['date', 'game'])
    C['dog_margin'] = (C.home_score - C.away_score).where(C.dog == C.home, C.away_score - C.home_score)
    C['won'] = (C.dog_margin > 0).astype(int)
    C['ats'] = (C.dog_margin + C.dog_spread).apply(lambda x: 'W' if x > 0 else 'P' if x == 0 else 'L')
    def u_ml(r, col):
        p = r[col]
        if pd.isna(p): return None
        return round(mult(p) - 1, 3) if r.won else -1.0
    C['u_ml_book'] = C.apply(lambda r: u_ml(r, 'ml_book'), axis=1)
    C['ml_app'] = C[['ml_kalshi', 'ml_novig']].max(axis=1)
    C['u_ml_app'] = C.apply(lambda r: u_ml(r, 'ml_app'), axis=1)
    C['u_ats'] = C.apply(lambda r: 0.0 if r.ats == 'P' else round(mult(r.spread_price if pd.notna(r.spread_price) else -110) - 1, 3) if r.ats == 'W' else -1.0, axis=1)
    C['src'] = C.date.apply(lambda d: 'live' if d >= LIVE_FROM else 'replay')
    C.drop(columns=['home']).to_csv(LOG, index=False)

    def line(s, name):
        if not len(s): return f'| {name} | 0 | - | - | - | - | - |'
        n = len(s); w = s.won.sum(); a = s[s.ats != 'P']
        mb = s.u_ml_book.dropna(); ma = s.u_ml_app.dropna()
        avg = s.ml_book.dropna()
        return (f"| {name} | {n} | {w}-{n - w} ({w / n:.0%}; market said {s.mkt_win.mean():.0%}, model {s.model_win.mean():.0%}) | "
                f"{mb.sum():+.1f}u ({mb.sum() / max(len(mb), 1):+.1%}) | "
                + (f"{ma.sum():+.1f}u on {len(ma)} ({ma.sum() / len(ma):+.1%})" if len(ma) else '-') + ' | '
                f"{(a.ats == 'W').sum()}-{(a.ats == 'L').sum()} | {s.u_ats.sum():+.1f}u ({s.u_ats.sum() / n:+.1%}) |")
    H = ['| group | games | outright | ML at book (ROI) | ML at Kalshi/Novig | spread | spread units (ROI) |', '|---|---|---|---|---|---|---|']
    out = ['# Upset watch (tracking only: no units, never changes the card)', '',
           'Market underdog with the model 6+ points friendlier to it than the spread. watch = dog of +9.5 or less; big_dog = +10 or more (comparison).',
           'Each graded flat 1u on the moneyline and on the spread, so we see which pays more. A moneyline win pays more, but it hits less often.', '']
    for src, title in [('live', f'## Live (from {LIVE_FROM}: this is the one that counts)'), ('replay', '## Replay (the rule was picked after looking at these, so not proof)')]:
        s = C[C.src == src]; out += [title, '']
        if not len(s): out += ['No graded games yet.', '']; continue
        out += H + [line(s[s.group == 'watch'], '**watch (the record)**'), line(s[s.group == 'big_dog'], 'big_dog (comparison)')]
        w = s[s.group == 'watch']
        if len(w):
            out += ['', 'Watch by dog size: ' + '; '.join(f"+{lo}-{hi}: {x.won.sum()}/{len(x)} outright, ATS {(x.ats == 'W').sum()}-{(x.ats == 'L').sum()}"
                                                  for lo, hi in [(0, 3), (3.5, 6.5), (7, 9.5)] for x in [w[(w.dog_spread >= lo) & (w.dog_spread <= hi)]] if len(x))]
        out += ['']
    lv = C[(C.src == 'live')].sort_values('date', ascending=False).head(15)
    if len(lv):
        out += ['## Latest live', '', '| date | game | dog | spread | ML | result |', '|---|---|---|---|---|---|']
        out += [f"| {r.date} | {r.game} | {r.dog} | +{r.dog_spread:g} | {r.ml_book} | {'won' if r.won else 'lost'} by {abs(r.dog_margin):.0f}, ATS {r.ats} |" for r in lv.itertuples()]
    out += ['', 'Suggest units only after 30+ graded live watch games with a positive ROI, and only if Deon says yes.']
    open(REP, 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'grade': grade()
    elif len(sys.argv) > 1: run(sys.argv[1])
    else: print(__doc__)
