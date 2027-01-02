"""Part 2 of backup_out_replay.py: does the starting big's REB / PTS / PRA rise when a backup big (12-24 min) is out?
Actual minus his last-8 average, vs team-games where nobody is out (control)."""
import numpy as np, pandas as pd
q=pd.concat([pd.read_parquet(f'repo/nba/player_box/parquet/player_box_{y}.parquet') for y in (2026,2027)])
q=q[q.season_type==2].copy(); q['min']=pd.to_numeric(q.minutes,errors='coerce').fillna(0); q['d']=pd.to_datetime(q.game_date)
for c,s in (('reb','rebounds'),('pts','points'),('ast','assists')): q[c]=pd.to_numeric(q[s],errors='coerce').fillna(0)
q=q.sort_values('d')
def role(pos,r36,a36):
    if pos=='C' or r36>=8.5: return 'big'
    if pos=='G' and a36>=3.5 or a36>=5.5: return 'guard'
    return 'wing'
out=[]
for (season,tm),t in q.groupby(['season','team_abbreviation']):
    hist={}
    for gid,d in t[['game_id','d']].drop_duplicates().sort_values('d').itertuples(index=False):
        g=t[t.game_id==gid]; base={}
        for k,h in hist.items():
            h=h[-8:]
            if len(h)>=3:
                a=np.array([x[:4] for x in h],float); tm_=a[:,0].sum()
                base[k]=dict(m=a[:,0].mean(),reb=a[:,1].mean(),pts=a[:,2].mean(),ast=a[:,3].mean(),last=h[-1][5],
                             role=role(h[-1][4],36*a[:,1].sum()/max(tm_,1),36*a[:,2].sum()/max(tm_,1) if False else 36*a[:,3].sum()/max(tm_,1)))
        played={x.athlete_id:x for x in g[g['min']>0].itertuples()}
        recent=lambda k: (d-base[k]['last']).days<=9
        outs=[k for k in base if k not in played and base[k]['m']>=12 and recent(k)]
        case='none' if not outs else ('backup big out' if any(base[k]['role']=='big' and base[k]['m']<24 for k in outs) and not any(base[k]['m']>=24 for k in outs) else 'other')
        for k,x in played.items():
            b=base.get(k)
            if b and b['role']=='big' and b['m']>=24 and case!='other':
                out.append(dict(case=case,dm=x.min-b['m'],dreb=x.reb-b['reb'],dpts=x.pts-b['pts'],dpra=x.pts+x.reb+x.ast-b['pts']-b['reb']-b['ast'],
                                over_reb=x.reb>b['reb']))
        for x in g[g['min']>0].itertuples(): hist.setdefault(x.athlete_id,[]).append((x.min,x.reb,x.pts,x.ast,x.athlete_position_abbreviation,d))
o=pd.DataFrame(out)
print(o.groupby('case').agg(n=('dm','size'),min_diff=('dm','mean'),reb_diff=('dreb','mean'),pts_diff=('dpts','mean'),pra_diff=('dpra','mean'),reb_beat_avg=('over_reb','mean')).round(2))
