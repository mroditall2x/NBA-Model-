"""One command for a slate.  python3 run_day.py 2026-10-30 [--games MEM@POR,...]
Steps: hoopR pull -> ESPN injuries -> rotations (auto_minutes + rot_blend) -> sim pass1 -> market-implied blend -> pass2
-> board -> card (calibrated, rule-filtered) saved to slate/MMDD/card.csv with model p for grading.
Needs slate/MMDD/lines.json + props_p1.txt (+ pp_compact.json) from the lines source (Outlier scraper or odds API)."""
import sys, os, json, subprocess, urllib.request
import pandas as pd, numpy as np
DATE=sys.argv[1]; MMDD=DATE[5:7]+DATE[8:10]; D=f'slate/{MMDD}'
def sh(c): print('$',c); subprocess.run(c,shell=True,check=True)
if os.path.isdir('repo/.git') and not os.environ.get('CI'): sh('cd repo && git pull -q')
os.makedirs(D, exist_ok=True)
if not os.path.exists(f'{D}/lines.json'): print('no lines for this date (no games?) - nothing to build'); sys.exit(0)
# 12/27 Deon: once a game tips, the odds feed sends LIVE lines, and the rebuild compared the pregame model to them
# (OKC@HOU flipped from OKC +17.5 / Over 219.5 to "HOU +14 77%"). Keep the games.csv rows from before this run;
# started (or finished, gone from the feed) games keep that pregame row at the end of the run (see games.csv write).
_G_pre=pd.read_csv(f'{D}/games.csv') if os.path.exists(f'{D}/games.csv') else None
# injuries (ESPN public feed) -> outs + questionable
_inj_ok=True
try:
    j=json.load(urllib.request.urlopen('https://site.api.espn.com/apis/site/v2/sports/basketball/nba/injuries',timeout=30))
    outs=[i['athlete']['displayName'] for t in j['injuries'] for i in t['injuries'] if i['status']=='Out']
    gtd=[i['athlete']['displayName'] for t in j['injuries'] for i in t['injuries'] if i['status']!='Out']
    json.dump(outs,open(f'slate/{DATE}_out.json','w')); json.dump(gtd,open(f'{D}/gtd.json','w'))
except Exception as e:
    _inj_ok=False; print('injury feed failed:',e)
    if not os.path.exists(f'slate/{DATE}_out.json'): json.dump([],open(f'slate/{DATE}_out.json','w'))
    if not os.path.exists(f'{D}/gtd.json'): json.dump([],open(f'{D}/gtd.json','w'))
# projected lineups (RotoWire, 11/13): their Out list joins ESPN's before minutes are built; starters feed card_slate flags
subprocess.run(f'python3 lineups.py {DATE}', shell=True)
if os.path.exists(f'{D}/lineups.json'):
    _o=json.load(open(f'slate/{DATE}_out.json'))
    _add=[n for t in json.load(open(f'{D}/lineups.json')).values() for n in t.get('out',[]) if n not in _o]
    if _add: json.dump(_o+_add,open(f'slate/{DATE}_out.json','w')); print('RotoWire out added:',_add)
# stale-data check (11/15): warns on the card + emails if box scores / injuries / lines are old; never stops the build
subprocess.run(f"python3 data_check.py {DATE}{'' if _inj_ok else ' --injury-failed'}", shell=True)
sh(f'python3 auto_minutes.py {DATE} slate/{DATE}_rot_last.json > /dev/null')
sh(f'python3 rot_blend.py {DATE} 0.6')
os.environ['NO_OUTGUESS']='1'; os.environ['SAVE_SIM']='1'
sh(f'python3 slate1021.py {DATE} {D} > {D}/p1.log'); sh(f'python3 blend_minutes.py {D}')
# 12/18 RECENT MINUTES LIVE (Deon): the minutes shadow (model minutes pulled 60% toward his last 5 games, then the same 50/50
#  market blend) beat live on 40 slates: minutes MAE 4.24 -> 4.13, Brier 0.2513 -> 0.2499 (market 0.2503), 95% range below 0.
#  The old minutes are kept in min_override_old.json and rerun on the side by min_shadow.py so the comparison keeps going.
if DATE>='2026-12-18':
    try:
        from min_shadow import shadow_override as _so
        _new=_so(D,DATE); os.replace(f'{D}/min_override.json',f'{D}/min_override_old.json'); json.dump(_new,open(f'{D}/min_override.json','w'))
        print('recent-minutes pull applied to',len(_new),'players')
    except Exception as e: print('recent-minutes pull skipped (old minutes used):',e)
sh(f'python3 slate1021.py {DATE} {D} --blend > {D}/p2.log'); sh(f'python3 dvp.py {D}'); sh(f'python3 card_slate.py {D} > /dev/null')
subprocess.run(f'python3 min_shadow.py run {DATE} {D} > {D}/min_shadow.log 2>&1', shell=True)   # minutes shadow test (12/13; never changes the card)
subprocess.run(f'python3 boom.py {D}', shell=True)
subprocess.run(f'python3 longshot.py {D} > {D}/longshot.log', shell=True)   # separate long-shot section (same-player alt combos)
subprocess.run(f'python3 dd.py {D} > {D}/dd.log 2>&1', shell=True)   # 12/23 Deon: double-double / triple-double watch from the sims (tracking only)
subprocess.run(f'python3 style.py {D} {DATE} > {D}/style.log 2>&1', shell=True)   # play-style tracking (notes + log only, never changes the card)
subprocess.run(f'python3 reb_ast_check.py {D} {DATE} > {D}/reb_ast.log 2>&1', shell=True)   # REB/AST/RA last-10 + matchup check for the daily review (11/25; never changes the card)
if os.path.exists(f'{D}/fb_odds.json'):
    _fbold=pd.read_csv(f'{D}/fb_priced.csv') if os.path.exists(f'{D}/fb_priced.csv') else None
    subprocess.run(f'python3 fb_price.py {D} > {D}/fb.log', shell=True)
    if _fbold is not None and os.path.exists(f'{D}/fb_priced.csv'):
        import datetime as _d2; _now=_d2.datetime.now(_d2.timezone.utc)
        _st={f"{g['away']}@{g['home']}" for g in json.load(open(f'{D}/lines.json'))['games'] if _d2.datetime.fromisoformat(g['commence'].replace('Z','+00:00'))<_now}
        _new=pd.read_csv(f'{D}/fb_priced.csv'); pd.concat([_fbold[_fbold.game.isin(_st)],_new[~_new.game.isin(_st)]]).to_csv(f'{D}/fb_priced.csv',index=False)
subprocess.run(f'python3 without_star.py {D} {DATE} > {D}/without_star.log 2>&1', shell=True)   # 12/16: teammates' splits when a star is out
subprocess.run(f'python3 main_out.py {D} {DATE} > {D}/main_out.log 2>&1', shell=True)   # 12/16: every main starter's with/without splits + big movers; from 12/17 feeds the star tier below
subprocess.run(f'python3 backup_out.py {D} {DATE} > {D}/backup_out.log 2>&1', shell=True)   # 1/2/27 Deon: 12-24 min rotation player out -> same-role teammates' Overs (tracking only, never changes the card)
subprocess.run(f'python3 soft_plus.py {D} {DATE} > {D}/soft_plus.log 2>&1', shell=True)   # 12/16: soft matchup + plus money + model agrees (tracking only, never changes the card)
subprocess.run(f'python3 upset_watch.py {D} > {D}/upset_watch.log 2>&1', shell=True)   # 12/29 Deon: upset watch, dogs the model likes by 6+ (tracking only, no units)
# ---- card rules (from graded history)
B=pd.read_csv(f'{D}/board_all.csv'); B['flags']=B['flags'].fillna('')
B['adj']=0.5+0.6*(B.model-0.5)                       # calibration shrink (k=0.6)
ok=(B['gap'].abs()<=4)&~B['flags'].str.contains('small|unclear')   # 12/18: traded / 'new team' players allowed (Deon: play them light; review sizes 'traded:' 0.5u)
ok&=~((B.side=='Less')&(B['gap']>2))&~((B.side=='More')&(B['gap']<-2))
# role change (card_slate flag, added 11/10): no Unders when this season's last 8 run 25%+ above the model, no Overs when 25%+ below
ok&=~((B.side=='Less')&B['flags'].str.contains('role up'))&~((B.side=='More')&B['flags'].str.contains('role down'))
# returning starter (rot_blend/card_slate, 11/10): teammates whose recent bump came while he was out get no Overs
ok&=~((B.side=='More')&B['flags'].str.contains('teammate back'))
# 3PT volume (11/14, research/threes_volume.py, 734 props 10/31-11/13): vol3 = max(sim 3PA, last-10 3PA).
# Model 3PM Unders at 1.5 hit 45% when vol3>=4.5 (64% below); at 2.5 hit 46% when vol3>=6.5 (58% below).
if 'vol3' not in B: B['vol3']=float('nan')
ok&=~((B.stat=='3PM')&(B.side=='Less')&(((B.line==1.5)&(B.vol3>=4.5))|((B.line==2.5)&(B.vol3>=6.5))))
# 12/16 star out (without_star.py): no Under on a stat where his per-minute rate in games WITHOUT the missing star is up 15%+
#  (model Unders there: 300-287, -40.4u at flat 1u on 11/01-12/15 boards; research/without_star.md). Note shown on the card.
B['star_note']=''; B['lift']=np.nan
try:
    import without_star as _ws
    _W=_ws.lookup(pd.read_csv(f'{D}/without_star.csv')) if os.path.exists(f'{D}/without_star.csv') else {}
    _h=[_W.get((r.team,_ws.norm(str(r.player)))) for r in B.itertuples()]
    B['star_note']=[_ws.note(h,st) if h else '' for h,st in zip(_h,B.stat)]
    _lf=np.array([float(h.get(f'lift_{st}',np.nan)) if h else np.nan for h,st in zip(_h,B.stat)])
    B['lift']=_lf; ok&=~((B.side=='Less')&(_lf>=_ws.LIFT))
except Exception as e: print('star-out check skipped:',e)
# 12/17 STARTER-OUT OVERS (Deon 12/16: starter out -> his usage goes to a teammate -> play that teammate's Over): same 15%+ rate test for
#  EVERY main starter who is out (main_out.csv: 24+ min, starts half his games), but only with STARTER_G+ games without him.
VALUE=DATE>='2026-12-17'; STARTER_G,BLOCK_U=10,False; B['lift2']=np.nan
try:
    if VALUE and os.path.exists(f'{D}/main_out.csv'):
        from slate_names import norm as _nm
        _M=pd.read_csv(f'{D}/main_out.csv'); _M=_M[(_M.status=='out')&(_M.g_wo>=STARTER_G)]; _M['k']=[_nm(str(x)) for x in _M.player]
        _M={k:x for k,x in _M.groupby(['team','k'])}; _l2,_n2=[],[]
        for r in B.itertuples():
            x=_M.get((r.team,_nm(str(r.player)))); c=f'lift_{r.stat}'
            x=x[x[c].notna()] if x is not None and c in x else None
            if x is None or not len(x): _l2.append(np.nan); _n2.append(''); continue
            x=x.loc[x[c].idxmax()]; _l2.append(x[c]); _n2.append(f"{r.stat} rate {x[c]:+.0%} without {x['out']} ({int(x.g_wo)} gp; min {x.min_with:.0f}->{x.min_wo:.0f}, usage {x.usg_with:.0f}->{x.usg_wo:.0f}%)")
        B['lift2']=_l2; B['star_note']=[a or b for a,b in zip(B.star_note,_n2)]
        if BLOCK_U: ok&=~((B.side=='Less')&(B.lift2>=0.15))
except Exception as e: print('starter-out check skipped:',e)
std=B[ok&B.type.isin(['PP standard','book line'])&~B.stat.isin(['STL','BLK','STL+BLK','Stl+Blk'])].copy()
# 11/15 side-specific calibration + market-agreement ranking (from 11/12 branch card-calibration-market):
#  Unders: calibrated fine up to adj .62, but .62-.66 hit 52.6% and .66+ 40.5% -> fold anything above .62 back down.
#  Overs:  overconfident at every level -> shrink with k=.25 instead of .6.
#  Pick needs the market on our side (no-vig >= .50) and a price no worse than -150; rank by q = .5*cal + .5*market.
#  research/replay_card_rules.py (saved boards vs ESPN box, flat 1u at the price paid):
#   design window 11/04-11/11: old 38-31 (+1.2u) -> new 40-22 (+11.7u); OUT-OF-SAMPLE 11/12-11/13: old 7-13 (-7.1u) -> new 13-7 (+4.0u).
std['cal']=np.where(std.side=='Less',np.where(std.adj>0.62,0.62-(std.adj-0.62),std.adj),0.5+0.25*(std.model-0.5))
std['px']=np.where((std.o==-119)&(std.u==-119),-119,np.where(std.side=='More',std.o,std.u))
std['q']=0.5*std.cal+0.5*std.market
std=std[(std.o.abs()>=100)&(std.u.abs()>=100)]                   # junk feed odds (e.g. -1) give a fake market chance
# 12/16 EVEN-MONEY picks (Deon: stop paying -135 to -175, play near-even prices): model's side pays +100 to +125, same
#  injury/minutes/role filters (ok), best 5 by model chance, one per player. Replay of 37 saved boards 11/03-12/15 vs ESPN
#  box (in-play pulls removed), flat 1u at the median book price: 94-79, +21.3u, +12.3% ROI (95% range -5% to +27%; both
#  halves up). All qualifying picks without the top-5 cut were 221-255, -18.8u: never widen past the best 5.
#  Only worth it at the plus price (Kalshi / Novig / book), NOT at PrizePicks/Underdog's flat -119.
EVEN_LO,EVEN_HI,EVEN_N,MAX_JUICE=100,125,5,-134
# 12/18 OVERS FIRST (Deon: stop a card of mostly Unders). Overs need the model 6+ points over the price's break-even; Unders only
#  10-16 points (16+ usually means the minutes are wrong), Overs fill the card first, max U_MAX Unders on even + regular picks.
#  Replay 40 saved boards 11/04-12/17 (every prop -119..+125, no injury filter): 185-170 +9.2u, ~9 a night, + in both halves,
#  vs 193-205 -13.6u for the old rule on the same test. Rule picked after looking: never call it proven.
OVERS_FIRST=DATE>='2026-12-18'; U_LO,U_HI,U_MAX=0.10,0.16,3
std['need']=np.where(std.px>0,100/(std.px+100),std.px.abs()/(std.px.abs()+100)); std['edge_be']=(std.model-std.need).round(4)
_side_ok=lambda x:((x.side=='More')&(x.edge_be>=0.06))|((x.side=='Less')&(x.edge_be>=U_LO)&(x.edge_be<U_HI))
if OVERS_FIRST:
    even=std[_side_ok(std)&(std.px>=EVEN_LO)&(std.px<=EVEN_HI)].assign(_u=lambda x:x.side=='Less').sort_values(['_u','model'],ascending=[True,False]).drop_duplicates('player')
    even=pd.concat([even[~even._u],even[even._u].head(U_MAX)]).head(EVEN_N).drop(columns='_u')
else: even=std[(std.px>=EVEN_LO)&(std.px<=EVEN_HI)].sort_values('model',ascending=False).drop_duplicates('player').head(EVEN_N)
even=even.assign(tier='even',p=even.q.round(4),where='Kalshi / Novig / books')
# 12/16 STAR-OUT OVERS (Deon: the card was ~85% Unders): star ruled out, model on the Over, his per-minute rate on that stat up
#  15%+ without the star, price -134 to +125. Best STAR_N by model chance, players not already on the card; added ON TOP (12 picks max).
#  Replay 37 boards: best 2 a night 16-10, +3.4u (all that pass the filters, any price: 50-43, -3.5u -> keep it to the best 2).
STAR_N=2
STAR_LO=MAX_JUICE     # -134 (Deon tried -145 on 12/16, switched back the same night)
star=std[(std.side=='More')&((std.lift>=0.15)|(std.lift2>=0.15))&(std.px>=STAR_LO)&(std.px<=EVEN_HI)].sort_values('model',ascending=False).drop_duplicates('player')
star=star.assign(tier='star',p=star.q.round(4))
# 12/17 FAIR-PRICE regular picks (Deon 12/16: same chance for a better payout; Unders stay, but only at a fair price): price -119 to
#  +125 and the model's chance at least VAL_EDGE above that price's break-even, SAME bar for Overs and Unders, ranked by that edge.
#  Replaces the fixed bar (cal >= .56), which needed a raw 60% on Unders but 74% on Overs: 3 Overs passed in 38 slates.
#  Replay 38 saved boards: one per player, no cap 196-167 +26.6u; even 5 + fair-price 5 = 166-146 +20.4u vs old card 169-150 +10.6u
#  (95% ROI range -3% to +16%; the 6-point edge was chosen after looking). -120 to -150 with the same edge lost, so stop at -119.
VAL_LO,VAL_CHEAP,VAL_EDGE=-119,-119,0.06     # 12/17: regular picks stop at -119 (Deon); Unders at -120 to -134 with the same edge went 163-170, -38.6u
std['need']=np.where(std.px>0,100/(std.px+100),std.px.abs()/(std.px.abs()+100)); std['edge_be']=(std.model-std.need).round(4)
if VALUE: std=std[(std.px>=VAL_LO)&(std.px<=EVEN_HI)&(std.edge_be>=VAL_EDGE)]
if OVERS_FIRST: std=std[_side_ok(std)]
else: std=std[(std.cal>=0.56)&(std.market>=0.50)&(std.px>=MAX_JUICE)]   # 12/16: was -150; with the even picks, replay +0.9u at -150 vs +12.2u at -134
gob=B[ok&(B.type=='goblin')&(B.model>=0.84)]
# volume Overs (11/14): 3PM Over 1.5 when vol3>=5.5 and the market prices the Over at 60% or less.
# Backtest: 63% hit vs 54% market (68 props, 11 slates). In-sample, so p is set to 0.60 and max 2 a night.
_imp=lambda o:(-o)/(-o+100) if o<0 else 100/(o+100)
_v=B[(B.stat=='3PM')&(B.line==1.5)&(B.vol3>=5.5)&B.type.isin(['PP standard','book line'])&B['o'].notna()&~B['flags'].str.contains('role down|teammate back|new team|small|unclear')].copy() if 'o' in B else B.iloc[:0].copy()
if len(_v):
    _v['mkt_over']=[_imp(int(o))/(_imp(int(o))+_imp(int(u))) for o,u in zip(_v.o,_v.u)]
    _v=_v[_v.mkt_over<=0.60].sort_values('vol3',ascending=False).head(2).assign(side='More',tier='standard',p=0.60)
card=pd.concat([std.assign(tier='value' if VALUE else 'standard',p=std.q.round(4)),gob.assign(tier='goblin',p=gob.model),_v.drop(columns=['mkt_over'],errors='ignore')])
# 11/23: one prop per player (keep the highest-p one). Two props on one player are correlated,
# so they tend to split (cash one, lose the other); the open spots fill from the next-best players.
card['rank_']=np.where(card.tier=='value',0.5+card.edge_be-np.where(card.px<VAL_CHEAP,1,0),card.p)          # fair-price picks rank by edge over break-even, the rest by p
card=card.sort_values('rank_',ascending=False).drop_duplicates('player')
card=pd.concat([even,star[~star.player.isin(even.player)&~star.player.isin(card.player)],card[~card.player.isin(even.player)]])   # 12/16: a player in an even-money pick keeps only that one
# ---- price + EV for each play (book odds of that side, from the props pull) ----
_AB={'Points':'PTS','Rebounds':'REB','Assists':'AST','Points + Assists':'PA','Points + Rebounds':'PR','Rebounds + Assists':'RA','Pts + Reb + Ast':'PRA','Three Pointers':'3PM','Steals':'STL','Blocks':'BLK','Steals + Blocks':'Stl+Blk'}
_px={}
if os.path.exists(f'{D}/pp_compact.json'):
    for r in json.load(open(f'{D}/pp_compact.json')):
        try: _px[(r[0],r[1],_AB.get(r[2],r[2]),float(r[3]))]=(int(r[4]),int(r[5]))
        except Exception: pass
def _price(r):
    o=_px.get((r.game,r.player,r.stat,float(r.line)))
    if not o: return None
    v=o[0] if r.side=='More' else o[1]
    return v if abs(v)>=100 and not (o[0]==-119 and o[1]==-119) else None
def _ev(p,a): return None if a is None or pd.isna(a) else round(p*((a/100+1) if a>0 else (100/-a+1))-1,3)
card['price']=[_price(r) for r in card.itertuples()]
card['ev']=[_ev(p,a) if t in ('standard','value','even','star') else None for p,a,t in zip(card.p,card.price,card.tier)]
# rank: EV when a price exists, otherwise edge over a ~54.5% break-even (DFS); keep the 10 best
card['score']=card['rank_'].where(card['rank_'].notna(),card.p)   # standard p = q (side-calibrated chance blended 50/50 with the market, 11/15); goblins = model
_jc=(card.tier=='standard')&card.price.notna()&(pd.to_numeric(card.price,errors='coerce')<(VAL_LO if VALUE else MAX_JUICE))   # also catches the 3PM volume Overs
card=card[~_jc]
_reg=card[~card.tier.isin(['even','star'])].sort_values('score',ascending=False)
if OVERS_FIRST:                                                                                     # 12/18: regular picks take Overs first, Unders only up to U_MAX on the whole card
    _nu=int(((card.tier=='even')&(card.side=='Less')).sum())
    _reg=pd.concat([_reg[_reg.side!='Less'],_reg[_reg.side=='Less'].head(max(U_MAX-_nu,0))])
card=pd.concat([card[card.tier=='even'].sort_values('model',ascending=False),                          # 12/16: even-money picks lead the card (starred)
                card[card.tier=='star'].sort_values('model',ascending=False).head(STAR_N),          # then up to 2 star-out Overs
                _reg.head(10-EVEN_N)])         # then up to 5 regular picks (fair price from 12/17)
card['top']=[i<5 for i in range(len(card))]
# EV+ props (any side the model likes at a price that pays more than its real chance), incl. plus-money sides like 1+ threes
_r=[]
for r in B[ok&B.type.isin(['PP standard','book line'])&B.p_over.notna()].itertuples():
    if r.o==-119 and r.u==-119: continue                          # DFS-only line, no real price
    for sd,q,pr in (('More',r.p_over,r.o),('Less',1-r.p_over,r.u)):
        if abs(pr)<100: continue
        c=0.5+0.6*(q-0.5) if q>=0.5 else q*0.95                   # favourites: usual shrink; long shots: haircut, never inflated
        e=_ev(c,pr)
        if e is not None and e>=(0.08 if pr>0 else 0.05) and c>=0.25: _r.append(dict(game=r.game,team=r.team,player=r.player,stat=r.stat,line=r.line,side=sd,adj=round(c,3),price=pr,ev=e,mean=r.mean,where='Kalshi / Novig / books' if pr>0 else r.where))
EVP=pd.DataFrame(_r,columns=['game','team','player','stat','line','side','adj','price','ev','mean','where']).sort_values('ev',ascending=False).drop_duplicates(['player','stat']).head(8)
EVP=EVP.rename(columns={'adj':'p'})
import ev_sticky; ev_sticky.merge(D,EVP,B)   # 12/19 Deon: STICKY EV+ - once tagged it stays all day with first price + move (toward/flat/against); TRACKING ONLY, graded by ev_sticky.py
import datetime as _dt
_started=set()
try:
    for _g in json.load(open(f'{D}/lines.json'))['games']:
        if _dt.datetime.fromisoformat(_g['commence'].replace('Z','+00:00'))<_dt.datetime.now(_dt.timezone.utc): _started.add(f"{_g['away']}@{_g['home']}")
except Exception: pass
# 12/26 fix: a finished game drops out of the odds feed (lines.json), so it was never marked started and its
# posted picks fell off card.csv (Will Riley PTS O8.5, POR@WSH, vanished at 16:46 and was not graded).
# Any game on the posted card that is no longer in the feed counts as started, so its rows are kept.
try:
    _live={f"{_g['away']}@{_g['home']}" for _g in json.load(open(f'{D}/lines.json'))['games']}
    if os.path.exists(f'{D}/card.csv'): _started|=set(pd.read_csv(f'{D}/card.csv').game)-_live
except Exception: pass
# 12/11 shadow tag: 'pass' / 'skip' = would the shadow rule (market + k*(model-market)) still take this pick. Tracking only.
try:
    from shadow import tag as _stag; card['shadow']=_stag(card).values
except Exception as e: print('shadow tag skipped:',e); card['shadow']=''
_cols=['game','team','player','stat','tier','line','side','p','price','ev','top','shadow','mean','lo','hi','min','gap','where','vol3','star_note','model','need','edge_be','flags','streak']   # 12/18: flags on the card so the review sees 'traded' / 'rotation settling'
# 12/30 Deon: once a pick is posted (8:30 AM / 4:55 PM review, AGREE in review_log.csv) it stays on the card; only news about him,
#  the starter_out Under block or the model no longer clearing at HIS line take it off. New picks are added on top. See posted_card.py.
try:
    import posted_card; card=posted_card.apply(D,DATE,card,B,_started,_cols)
except Exception as e: print('posted_card skipped:',e)
card=card[~card.game.isin(_started)][[c for c in _cols if c in card]]
if _started and os.path.exists(f'{D}/card.csv'):          # games already tipped keep the card that was posted before tip
    _old=pd.read_csv(f'{D}/card.csv'); card=pd.concat([_old[_old.game.isin(_started)][[c for c in _cols if c in _old]],card])
card.to_csv(f'{D}/card.csv',index=False)
subprocess.run(f'python3 ledger.py stamp {D}', shell=True)
subprocess.run(f'python3 shadow.py card {D}', shell=True)   # 12/11 shadow card (Under-shrink test): own file, never changes card.csv   # first-seen time + posted price per pick, for bet_ledger.csv (11/15)
if not os.path.exists(f'{D}/card_early.csv'):            # first build of the day = early card (12/21 Deon: bar 60% -> 50%; the price-based tiers have p ~.50-.57, so 60% left it empty)
    card[(card.p>=0.50)|(card.tier=='goblin')].to_csv(f'{D}/card_early.csv',index=False)
G=pd.read_csv(f'{D}/games.csv')
# 12/19 (Deon: yes): full-game leans use the team-strength number from fullgame_shadow.py, not the sim.
# Replay 316 games 10/28-12/18: sim spread 44.6% ATS (corr -0.10), sim total 43.4% O/U; team strength 51.9% ATS,
# its total 48.1%. Neither beats the market: leans stay 0 units. Old sim numbers kept as old_model_*.
try:
    from scipy.stats import norm as _N
    import fullgame_shadow as _FG
    _S=_FG.run_slate(D); _S.to_csv(f'{D}/fullgame_shadow.csv',index=False)
    _S=_S.set_index('game')
    if 'old_model_spread_home' not in G:
        G['old_model_spread_home']=G.model_spread_home; G['old_model_total']=G.model_total
    for i,r in G.iterrows():
        if r.game not in _S.index: continue
        s=_S.loc[r.game]; sp,tt=float(s.base_spread_home),float(s.shadow_total)
        G.loc[i,'model_spread_home']=sp; G.loc[i,'model_total']=tt
        G.loc[i,'p_home_cover']=round(float(_N.cdf((-sp+r.mkt_spread_home)/12.0)),3)   # margin sd ~12
        G.loc[i,'p_home_win']=round(float(_N.cdf(-sp/12.0)),3)
        G.loc[i,'p_over']=round(float(_N.cdf((tt-r.mkt_total)/18.0)),3)                 # total sd ~18
except Exception as e: print('fullgame_shadow skipped, sim numbers kept:',e)
G['full_game_note']=['skip: model >6 off market' if abs(r.model_total-r.mkt_total)>6 or abs(r.model_spread_home-r.mkt_spread_home)>6 else '' for r in G.itertuples()]
# 11/10 (NO@GS 11/09: model NO +11.5 / NO ML EV+ while the spread went GS -9.5 -> -11.5 and GS won by 51):
# when the spread moved 1+ pt or the moneyline 3+ pts of win% since the morning line AGAINST the model's side,
# follow the market: the side lean and any ML tag are dropped (the move is usually injury/lineup news).
_fm={}
try:
    _o={f"{g['away']}@{g['home']}":g for g in json.load(open(f'{D}/lines.json.open'))['games']}
    _n={f"{g['away']}@{g['home']}":g for g in json.load(open(f'{D}/lines.json'))['games']}
    _imp=lambda x:(-x/(-x+100)) if x<0 else 100/(x+100)
    for r in G.itertuples():
        o,n=_o.get(r.game),_n.get(r.game)
        if not o or not n: continue
        ds=n['home_spread']-o['home_spread']; home=r.p_home_cover>0.5
        ph0=_imp(o['ml_home'])/(_imp(o['ml_home'])+_imp(o['ml_away'])); ph1=_imp(n['ml_home'])/(_imp(n['ml_home'])+_imp(n['ml_away']))
        if (abs(ds)>=1 and (ds>0)==home) or (abs(ph1-ph0)>=0.03 and (ph1>ph0)!=(r.p_home_win>0.5)):
            _fm[r.game]=f"follow market: spread {o['home_spread']:+g} -> {n['home_spread']:+g} vs model"
except Exception as e: print('market-move check skipped:',e)
G['full_game_note']=[r.full_game_note or _fm.get(r.game,'') for r in G.itertuples()]
def _ev(r):   # moneyline EV+ tag: calibrated model win% beats market by 3+ pts; favorites also need 65%+
    if r.full_game_note: return ''
    a,h=r.game.split('@'); out=[]
    for team,p,m in ((h,r.p_home_win,r.mkt_home_win),(a,1-r.p_home_win,1-r.mkt_home_win)):
        c=m+0.5*(p-m)          # meet the market halfway (model alone over-rates dogs)
        # 11/10: favorites only. Dog tags went 3-7 (and 5-17 with the newer model in replay) 10/28-11/09: the model over-rates dogs
        if c-m>=0.03 and m>=0.5 and c>=0.65: out.append(f"EV+ {team} ML ({'fav' if m>=0.5 else 'dog'}) {round(c*100)}% vs mkt {round(m*100)}%")
    return '; '.join(out)
G['ev_tag']=[_ev(r) for r in G.itertuples()]
# 12/27: started games keep their last pregame row (never re-priced against live lines); finished games that left the feed stay listed
if _G_pre is not None and len(_G_pre):
    _fz=_G_pre[_G_pre.game.isin(_started)|~_G_pre.game.isin(G.game)].copy()
    if len(_fz):
        _fz['locked']=_fz['locked'].fillna('') if 'locked' in _fz else ''
        _fz.loc[_fz.locked=='','locked']='pregame line, locked at tip'
        _order=list(G.game)+[g for g in _fz.game if g not in set(G.game)]
        G=pd.concat([G[~G.game.isin(_fz.game)],_fz],ignore_index=True)
        G=G.set_index('game').loc[_order].reset_index()
        print('full-game rows locked at tip:',list(_fz.game))
G.to_csv(f'{D}/games.csv',index=False)
print(card.head(30).to_string(index=False))
# ---- by-team list: up to 4 a team at the card's price and edge rules (team_card.py); card picks shown as 'card'
ok_bt=ok|((B['gap'].abs()<=4)&(B['flags']=='new team'))   # traded players still count here (graded lean at most)
pool=B[ok_bt&B.type.isin(['PP standard','book line'])&~B.stat.isin(['STL','BLK','STL+BLK','Stl+Blk'])&(B.edge>=0.02)].copy()
pool=pool[~((pool['min']>=35)&(pool.side=='Less')&(pool.adj<0.62))].sort_values('adj',ascending=False).drop_duplicates(['player','stat'])
# 12/23 (Deon: "same fix so it is consistent in all areas"): the by-team list now uses the main card's rules (team_card.py):
#  price no worse than -134, Overs need +6 over break-even, Unders +10 to +16, max 2 Unders a team, Overs first, one prop a player.
#  Replay 45 slates 11/04-12/22 (research/team_card_replay.md), flat 1u at book price: old 868-701 -53.3u (-3.4%), Unders
#  -39.0u -> new 136-103 +25.9u (+10.8%), both halves up, but ~5 picks a night: many teams show none. Rules chosen after looking.
import team_card as _tc
BT=_tc.select(pool).assign(grade='lean')
_cp=card[~card.game.isin(_started)].drop_duplicates('player').assign(grade='card')
# 12/23 (Deon: wants a pick from every team for nights he can only play late games): teams with no rule pick and no card pick
#  get their best price-capped prop graded 'thin' (replay: coin flips, -4.0%; play small or skip).
BT=pd.concat([BT,_tc.fill(pool,pd.concat([BT,_cp[['team','player']]])).assign(grade='thin')])
if len(BT) or len(_cp):
    BT['p']=BT.adj.round(3) if 'adj' in BT else np.nan
    _keep=['game','team','player','stat','line','side','p','price','mean','min','grade','where']+(['streak'] if 'streak' in BT else [])
    BT=BT[[c for c in _keep if c in BT]]
    # 12/23 (Deon: Jenkins was a card AST Over while the team card had his PA Under): a player on card.csv shows on the
    #  team card with his card pick only (best one if he has two), so the two lists never disagree on the same player.
    if len(_cp):
        _cp=_cp[[c for c in BT.columns if c in _cp]]
        BT=pd.concat([BT[~BT.player.isin(_cp.player)],_cp]).sort_values(['game','team','grade','p'],ascending=[True,True,True,False])
    BT=BT[~BT.game.isin(_started)]
    if _started and os.path.exists(f'{D}/by_team.csv'):
        _o=pd.read_csv(f'{D}/by_team.csv'); BT=pd.concat([_o[_o.game.isin(_started)],BT])
    BT.to_csv(f'{D}/by_team.csv',index=False)
