import pandas as pd,numpy as np,sys
m=pd.read_csv(sys.argv[1] if len(sys.argv)>1 else 'research/fullgame/replay.csv')
m['cover']=m.home_score-m.away_score+m.home_spread         # >0 home covered (closing-ish line)
m=m[m.cover!=0]
m['e_new']=m.home_spread-m.shadow_spread_home
m['e_base']=m.home_spread-m.base_spread_home
m['e_old']=m.model_edge
m['half']=np.where(m.date<'2026-11-25','1st','2nd')
def rep(col,lab):
    x=m.dropna(subset=[col]); x=x[x[col]!=0]
    w=np.sign(x[col])==np.sign(x.cover)
    s=f"{lab:26s} n={len(x):3d} ATS {w.mean():.3f}  corr {np.corrcoef(x[col],x.cover)[0,1]:+.3f}"
    for h in ['1st','2nd']:
        y=x[x.half==h]; s+=f" | {h} {(np.sign(y[col])==np.sign(y.cover)).mean():.3f}"
    for lo in [2,4]:
        y=x[x[col].abs()>=lo]; s+=f" | {lo}+: {(np.sign(y[col])==np.sign(y.cover)).sum()}-{(np.sign(y[col])!=np.sign(y.cover)).sum()}"
    print(s)
rep('e_old','current model'); rep('e_base','team strength only'); rep('e_new','strength + roster'); rep('roster_adj','roster term alone (sign)')
# roster term: does it predict cover beyond market? roster_adj>0 means home helped -> edge favors home
t=m.dropna(subset=['final_total']); t=t[t.final_total!=t.total]
for c,l in [('shadow_total','shadow total')]:
    e=t[c]-t.total; w=np.sign(e)==np.sign(t.final_total-t.total)
    print(f"{l:26s} n={len(t)} O/U {w.mean():.3f} corr {np.corrcoef(e,t.final_total-t.total)[0,1]:+.3f}  3+: {w[e.abs()>=3].sum()}-{(~w)[e.abs()>=3].sum()}")
