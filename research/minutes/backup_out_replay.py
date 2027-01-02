"""Replay (1/2/27, Deon): when a rotation player (12+ min) is out, where do his minutes go?
Proportional (current rot_blend rule) vs giving a share to teammates with the same role (big / wing / guard).
Box scores 2026 + 2027 seasons, regular season. Baseline = each player's last 8 games played (minutes avg), before the game.
Usage: python3 research/minutes/backup_out_replay.py"""
import numpy as np, pandas as pd
q=pd.concat([pd.read_parquet(f'repo/nba/player_box/parquet/player_box_{y}.parquet') for y in (2026,2027)])
q=q[q.season_type==2].copy()
q['min']=pd.to_numeric(q.minutes,errors='coerce').fillna(0); q['d']=pd.to_datetime(q.game_date)
q=q.sort_values('d'); q['k']=q.athlete_id
q['reb']=pd.to_numeric(q.rebounds,errors='coerce').fillna(0); q['ast']=pd.to_numeric(q.assists,errors='coerce').fillna(0)
pl=q[q['min']>0]
def role(pos,r36,a36):
    if pos=='C' or r36>=8.5: return 'big'
    if pos=='G' and a36>=3.5 or a36>=5.5: return 'guard'
    return 'wing'
rows=[]
for (season,tm),t in q.groupby(['season','team_abbreviation']):
    games=t[['game_id','d']].drop_duplicates().sort_values('d')
    hist={}  # k -> list of (min,reb,ast,pos)
    for gid,d in games.itertuples(index=False):
        g=t[t.game_id==gid]
        base={}
        for k,h in hist.items():
            h=h[-8:]
            if len(h)>=3:
                m=np.mean([x[0] for x in h]); tm_=sum(x[0] for x in h)
                r36=36*sum(x[1] for x in h)/max(tm_,1); a36=36*sum(x[2] for x in h)/max(tm_,1)
                base[k]=(m,role(h[-1][3],r36,a36),r36)
        played={k:m for k,m in zip(g.k,g['min']) if m>0}
        out=[k for k,(m,_,_) in base.items() if m>=12 and k not in played and hist[k][-1][4]>=len(games)-999]
        # only count as 'out' if he played in one of the team's last 3 games (a current rotation player)
        recent=set(t[(t.d<d)&(t.d>=d-pd.Timedelta(days=9))&(t['min']>0)].k)
        out=[k for k in out if k in recent]
        act={k:base[k] for k in played if k in base}
        if out and len(act)>=7:
            rows.append(dict(season=season,tm=tm,gid=gid,d=d,out=out,act=act,outb={k:base[k] for k in out},actual=played))
        for x in g[g['min']>0].itertuples():
            hist.setdefault(x.k,[]).append((x.min,x.reb,x.ast,x.athlete_position_abbreviation,0))
def proj(r,alpha):
    act=dict(sorted(r['act'].items(),key=lambda kv:-kv[1][0])[:10])
    m=pd.Series({k:v[0] for k,v in act.items()})
    extra=pd.Series(0.0,index=m.index)
    if alpha>0:
        for k,(om,orole,_) in r['outb'].items():
            same=[j for j in m.index if act[j][1]==orole]
            if same:
                w=m[same]/m[same].sum(); extra[same]+=alpha*om*w
    df=m+extra
    for _ in range(30):
        df=np.minimum(df*240/df.sum(),38.0)
        if abs(df.sum()-240)<0.5: break
    return df
print('team-games with a 12+ min rotation player out:',len(rows))
for alpha in (0,0.3,0.5,0.7,0.9):
    e_all=[];e_same=[];b_same=[]
    for r in rows:
        p=proj(r,alpha); roles={o[1] for o in r['outb'].values()}
        for k,v in p.items():
            a=r['actual'].get(k)
            if a is None: continue
            e_all.append(abs(v-a))
            if r['act'][k][1] in roles: e_same.append(abs(v-a)); b_same.append(v-a)
    print(f'alpha {alpha}: MAE all {np.mean(e_all):.2f} | same-role teammates MAE {np.mean(e_same):.2f} bias {np.mean(b_same):+.2f} (n={len(e_same)})')
# bigs only (the Diabate case)
for alpha in (0,0.5,0.7,0.9):
    e=[];b=[]
    for r in rows:
        if not any(o[1]=='big' for o in r['outb'].values()): continue
        p=proj(r,alpha)
        for k,v in p.items():
            if r['act'][k][1]=='big' and k in r['actual']: e.append(abs(v-r['actual'][k])); b.append(v-r['actual'][k])
    print(f'big out -> other bigs, alpha {alpha}: MAE {np.mean(e):.2f} bias {np.mean(b):+.2f} n={len(e)}')
print('\nalpha 0 bias by case (projection - actual; negative = model too low):')
import collections
B=collections.defaultdict(list)
for r in rows:
    p=proj(r,0)
    for k,v in p.items():
        if k not in r['actual']: continue
        for o in r['outb'].values():
            if o[1]!=r['act'][k][1]: continue
            ob='out backup 12-24' if o[0]<24 else 'out starter 24+'
            tb='teammate 24+' if r['act'][k][0]>=24 else 'teammate <24'
            B[(o[1],ob,tb)].append(v-r['actual'][k])
for key in sorted(B): print(key, f'bias {np.mean(B[key]):+.2f}  n={len(B[key])}')
