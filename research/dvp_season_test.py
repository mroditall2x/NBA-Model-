"""Does last season still help the defense-vs-position ranking? (12/16/26, Deon)
For each game date this season: build each version from games BEFORE it, then compare with what that defense allowed THAT night to the position,
relative to what those same players normally do (their per-minute rate in their other games this season, not counting that night's)."""
import pandas as pd, numpy as np
def pos(p): return 'G' if p in ('PG','SG','G') else ('C' if p=='C' else 'F')
fr=[]
for yr in (2026,2027):
    b=pd.read_parquet(f'repo/nba/player_box/parquet/player_box_{yr}.parquet'); b['m']=pd.to_numeric(b.minutes,errors='coerce')
    b=b[(b.m>=10)&(b.season_type==2)].copy(); b['yr']=yr; b['pos']=b.athlete_position_abbreviation.map(pos); b['date']=pd.to_datetime(b.game_date).dt.strftime('%Y-%m-%d')
    b=b.rename(columns={[c for c in b.columns if 'three_point_field_goals_made' in c][0]:'tpm','opponent_team_abbreviation':'opp','athlete_id':'pid'})
    S=['points','rebounds','assists','tpm','steals','blocks']
    for c in S: b[c]=pd.to_numeric(b[c],errors='coerce').fillna(0)
    fr.append(b[['yr','date','game_id','pid','opp','pos','m']+S])
b=pd.concat(fr); ok=b[b.yr==2026].opp.value_counts(); ok=set(ok[ok>300].index); b=b[b.opp.isin(ok)]
L,C=b[b.yr==2026],b[b.yr==2027]; dates=sorted(C.date.unique()); print('games per team so far',C.groupby('opp').game_id.nunique().mean())
def idx(x,s):
    g=x.groupby(['opp','pos']).agg(s=(s,'sum'),m=('m','sum'),gm=('game_id','nunique')); lg=x.groupby('pos')[s].sum()/x.groupby('pos').m.sum(); g['i']=(g.s/g.m).values/lg.reindex(g.index.get_level_values(1)).values.astype(float); return g
V=['blend (live: 10-game prior)','last season only','this season only','this season only, shrunk to average (10)','this season only, shrunk to average (25)','blend (5-game prior)','blend (20-game prior)']
out=[]
for s in S:
    a=idx(L,s).i; tot=C.groupby('pid')[[s,'m']].sum(); rows=[]
    for d in dates:
        pre=C[C.date<d]
        if pre.groupby('opp').game_id.nunique().median()<6: continue
        c=idx(pre,s); n=c.gm; cur=c.i; J=pd.DataFrame({'a':a,'c':cur,'n':n}).fillna({'a':1,'c':1,'n':0})
        J[V[0]]=(J.a*10+J.c*J.n)/(J.n+10); J[V[1]]=J.a; J[V[2]]=J.c; J[V[3]]=(10+J.c*J.n)/(J.n+10); J[V[4]]=(25+J.c*J.n)/(J.n+25); J[V[5]]=(J.a*5+J.c*J.n)/(J.n+5); J[V[6]]=(J.a*20+J.c*J.n)/(J.n+20)
        t=C[C.date==d].copy(); r=tot.loc[t.pid]; om=r.m.values-t.m.values; t['e']=np.where(om>=100,(r[s].values-t[s].values)/np.maximum(om,1)*t.m.values,np.nan); t=t.dropna(subset=['e'])
        g=t.groupby(['opp','pos']).agg(act=(s,'sum'),e=('e','sum')).join(J[V]); g['d']=d; g['n']=pre.groupby('opp').game_id.nunique().mean(); rows.append(g.reset_index())
    R=pd.concat(rows); R['s']=s; out.append(R)
R=pd.concat(out); R=R[R.e>0]
def table(R,t):
    print(f'\n== {t}: {len(R)//6} defense-position nights per stat'); res=[]
    for s,x in R.groupby('s',sort=False):
        y=x.act/x.e; w=x.e; row={'stat':s}
        for v in V:
            z=x[v]; mz,my=np.average(z,weights=w),np.average(y,weights=w); row[v]=np.average((z-mz)*(y-my),weights=w)/np.sqrt(np.average((z-mz)**2,weights=w)*np.average((y-my)**2,weights=w))
        res.append(row)
    T=pd.DataFrame(res).set_index('stat'); T.loc['AVERAGE']=T.mean(); print('correlation with what happened (higher = better)'); print(T.T.round(3).to_string())
    res=[]
    for s,x in R.groupby('s',sort=False):
        row={'stat':s}
        for v in V:
            k=x.groupby(['d','pos'])[v].rank(pct=True); nrank=x[v]; so=x[k>=2/3]; to=x[k<=1/3]; row[v]=so.act.sum()/so.e.sum()-to.act.sum()/to.e.sum()
        res.append(row)
    T=pd.DataFrame(res).set_index('stat'); T.loc['AVERAGE']=T.mean(); print('soft third minus tough third, actual vs normal'); print((100*T.T).round(1).to_string())
table(R,'all dates from game 6'); table(R[R.n>=15],'since teams had 15+ games'); table(R[R.n>=20],'since 20+ games')
