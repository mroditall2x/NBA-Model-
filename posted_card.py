"""Posted picks stay on the card (Deon, 12/30/26: "once a pick is posted it stays").

The card is rebuilt every hour. Before this, a pick the 8:30 AM / 4:55 PM review had already sent Deon could
silently fall off the next build (12/29: the 5:24 PM run dropped Nembhard AST O8.5, Nesmith AST O2.5 and Naz Reid
REB O8.5 after Siakam, Jarace Walker and Diabate were cleared; all three went Over). From 12/30:

  POSTED = review_log.csv rows for today with kind card and call AGREE (what the reviews told him to play).
  A posted pick in a game that has not tipped stays on card.csv, at the line and price he was given, unless:
    1. news about HIM: out / questionable / doubtful (injury_report.json, lineups.json), a reported minutes
       limit, or confirmed bench when the model had him starting (24+ min)            -> status dropped
    2. an Under blocked by the starter_out rule (a teammate starter out tonight: his minutes +4 or his
       per-game rate on that stat +5% without him, main_out.csv)                       -> status dropped
    (Deon picked this on 12/30: a model shift never takes a posted pick off. If the model at HIS line and price no
     longer clears break-even, the pick stays, tagged "⚠️ below break-even now: model X%". DROP_BELOW turns a removal
     back on if he ever wants one. 12/29 replay: Nembhard / Nesmith / Naz Reid fell to 34-45% after teammates were
     cleared and all three still went Over.)
  Teammate / opponent news alone is never a drop: the pick is re-checked at his line and stays,
  tagged in flags ("posted HH:MM; model now X% at 8.5 (board Less 7.5)").
  New picks from the rebuild are added on top (one per player, posted picks first, MAX_CARD rows).

Every check is written to slate/MMDD/posted_status.csv (kept / dropped / downgraded + reason) so the
reviews and lineup checks can tell him what changed. Replay 12/18-12/29 (21 traceable drops): picks dropped
after news about a teammate/opponent went 6-3 (+2.9u), drops with no news 2-4: small sample, rule chosen
after looking, so never call it proven.
"""
import os, json, re, datetime as dt
import numpy as np, pandas as pd
from statistics import NormalDist

START = '2026-12-30'
MAX_CARD = 12
DROP_BELOW = None   # None = a model shift never removes a posted pick (only news about him); a number = remove when the model at his line is that far under break-even
_N = NormalDist()
_PARTS = {'PTS': ['PTS'], 'REB': ['REB'], 'AST': ['AST'], '3PM': ['3PM'], 'STL': ['STL'], 'BLK': ['BLK'],
          'PRA': ['PTS', 'REB', 'AST'], 'PR': ['PTS', 'REB'], 'PA': ['PTS', 'AST'], 'RA': ['REB', 'AST']}
_BAD_NOTE = re.compile(r'questionable|doubtful|ruled out|will not play|won\'t play|minutes (restriction|limit)|limited minutes|minute limit', re.I)


def _need(px):
    try:
        px = float(px)
    except (TypeError, ValueError):
        return 119 / 219                     # flat PrizePicks / Underdog (-119)
    if np.isnan(px): return 119 / 219
    return 100 / (px + 100) if px > 0 else -px / (-px + 100)


def _p_at(row, line, side):
    """Model chance for `side` at `line`, from his board row (p_over at the board line + mean)."""
    L, po, mu = float(row['line']), row.get('p_over'), float(row['mean'])
    if po is None or pd.isna(po):
        po = row['model'] if row['side'] == 'More' else 1 - row['model']
    po = min(max(float(po), 0.01), 0.99)
    if abs(L - float(line)) < 1e-9:
        p = po
    else:
        z = _N.inv_cdf(1 - po)
        sd = (L - mu) / z if abs(z) > 0.05 and (L - mu) / z > 0 else None
        if not sd:
            sd = max((float(row['hi']) - float(row['lo'])) / 2.56, 0.5)
        p = 1 - _N.cdf((float(line) - mu) / sd)
    return p if side == 'More' else 1 - p


def _news_about(player, team, game, D):
    """Hard news about the player himself, or ''."""
    try:
        for x in json.load(open(f'{D}/injury_report.json')).get('games', {}).get(game, []):
            if x.get('player') == player:
                if x.get('status') == 'Out': return 'listed out'
                if _BAD_NOTE.search(x.get('note', '') or ''): return 'injury report: ' + (x.get('note') or '')[:80]
    except Exception:
        pass
    try:
        lu = json.load(open(f'{D}/lineups.json')).get(team, {})
        for k, lab in (('out', 'out'), ('doubt', 'doubtful'), ('ques', 'questionable')):
            if player in lu.get(k, []): return f'{lab} (RotoWire)'
    except Exception:
        pass
    return ''


def _bench(player, team, model_min, D):
    try:
        lu = json.load(open(f'{D}/lineups.json')).get(team, {})
        if lu.get('status') == 'confirmed' and player not in lu.get('starters', []) and model_min >= 24:
            return 'confirmed bench, model had him starting'
    except Exception:
        pass
    return ''


def _starter_out_block(player, team, stat, D):
    try:
        M = pd.read_csv(f'{D}/main_out.csv')
    except Exception:
        return ''
    M = M[(M.status == 'out') & (M.team == team) & (M.player == player)]
    for x in M.itertuples():
        x = x._asdict()
        if x['min_wo'] - x['min_with'] >= 4:
            return f"starter_out: {x['out']} out, min {x['min_with']:.0f}->{x['min_wo']:.0f} ({int(x['g_wo'])} gp)"
        parts = _PARTS.get(stat)
        if parts:
            w = sum(x.get(f'{p}_with', np.nan) for p in parts); wo = sum(x.get(f'{p}_wo', np.nan) for p in parts)
            if w and not np.isnan(w) and not np.isnan(wo) and wo / w - 1 >= 0.05:
                return f"starter_out: {x['out']} out, {stat} {w:.1f}->{wo:.1f} ({int(x['g_wo'])} gp)"
    return ''


def apply(D, DATE, card, B, started, cols):
    """Return the card with today's posted picks kept (see module doc) and write posted_status.csv."""
    if DATE < START or not os.path.exists('review_log.csv'):
        return card
    try:
        R = pd.read_csv('review_log.csv', dtype=str)
    except Exception as e:
        print('posted_card: review_log unreadable:', e); return card
    R = R[(R.date == DATE) & (R.kind == 'card') & (R.call == 'AGREE')].drop_duplicates(['player', 'stat', 'side'], keep='first')
    if not len(R):
        return card
    posted_at = {}
    for r in R.itertuples():
        posted_at[(r.player, r.stat, r.side)] = str(r.logged_at)[11:16]
    keep, status = [], []
    key = lambda r: (r['player'], r['stat'], r['side'])
    fresh = {key(r): r for _, r in card.iterrows()}
    for _, p in R.iterrows():
        k = (p.player, p.stat, p.side)
        if p.game in started:
            continue                                            # tipped games keep their pre-tip card anyway
        line, px = float(p.line), (float(p.price) if str(p.price) not in ('', 'nan') else np.nan)
        rec = dict(game=p.game, player=p.player, stat=p.stat, side=p.side, line=line, price=p.price, tier=p.tier, posted=posted_at[k])
        b = B[(B.player == p.player) & (B.stat == p.stat)]
        b = b[b.type.isin(['PP standard', 'book line'])] if 'type' in b and b.type.isin(['PP standard', 'book line']).any() else b
        team = b.iloc[0]['team'] if len(b) else (fresh[k]['team'] if k in fresh else '')
        news = _news_about(p.player, team, p.game, D)
        if not news and len(b): news = _bench(p.player, team, float(b.iloc[0]['min']), D)
        if not news and p.side == 'Less': news = _starter_out_block(p.player, team, p.stat, D)
        if news:
            status.append({**rec, 'status': 'dropped', 'reason': news, 'model_now': ''}); continue
        if not len(b):
            row = fresh.get(k)
            if row is None:                                     # props pulled, no news found: keep his posted row, warn
                status.append({**rec, 'status': 'kept', 'reason': 'no line on the board now (props pulled?): check news', 'model_now': ''})
                keep.append(dict(game=p.game, player=p.player, stat=p.stat, side=p.side, line=line, price=px, tier=p.tier,
                                 p=float(p.p) if str(p.p) not in ('', 'nan') else np.nan, where=p.app,
                                 flags=f'posted {posted_at[k]}; ⚠️ no line on the board now: check news'))
            continue
        b = b.iloc[0]
        q = _p_at(b, line, p.side); need = _need(px)
        why_dn = f"model {q:.0%} at {line:g}, needs {need:.0%} at that price (board now {b['side']} {b['line']:g}, model min {b['min']})"
        if q < need and DROP_BELOW is not None and need - q >= DROP_BELOW:
            status.append({**rec, 'status': 'downgraded', 'model_now': round(q, 3), 'reason': why_dn}); continue
        row = fresh[k].to_dict() if k in fresh and float(fresh[k]['line']) == line else {c: b.get(c) for c in cols if c in b}
        p0 = float(p.p) if str(p.p) not in ('', 'nan') else q
        note = f"posted {posted_at[k]}" + ('' if k in fresh and float(fresh[k]['line']) == line else f"; model now {q:.0%} at {line:g} (board {b['side']} {b['line']:g})") + (f"; ⚠️ below break-even now: {why_dn}" if q < need else '')
        row.update(game=p.game, player=p.player, stat=p.stat, side=p.side, line=line, price=px, tier=p.tier, where=p.app or row.get('where'),
                   model=round(q, 4), need=round(need, 4), edge_be=round(q - need, 4), p=p0,
                   flags=(note + ('; ' + str(row.get('flags')) if str(row.get('flags', '')) not in ('', 'nan') else '')))
        keep.append(row)
        status.append({**rec, 'status': 'kept', 'model_now': round(q, 3), 'reason': ('still on the rebuilt card' if k in fresh else 'kept (rebuild had dropped it)') + (f'; below break-even now: {why_dn}' if q < need else '')})
    dropped = {(s['player'], s['stat'], s['side']) for s in status if s['status'] == 'dropped'}   # downgraded: the rebuild may still list it at a new line
    _isdrop = lambda df: df.apply(lambda r: key(r) in dropped, axis=1).astype(bool) if len(df) else pd.Series(False, index=df.index)
    K = pd.DataFrame(keep)
    if len(K):
        rest = card[~card.player.isin(K.player) & ~_isdrop(card)]
        out = pd.concat([K, rest.head(max(MAX_CARD - len(K), 0))], ignore_index=True)
    else:
        out = card[~_isdrop(card)] if dropped else card
    if 'top' in out: out['top'] = [i < 5 for i in range(len(out))]
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=-6))).strftime('%Y-%m-%d %H:%M')
    S = pd.DataFrame(status).assign(checked=now)
    S.to_csv(f'{D}/posted_status.csv', index=False)
    print('posted_card:', S.status.value_counts().to_dict() if len(S) else {})
    return out[[c for c in cols if c in out]]
