import pandas as pd,numpy as np
D=pd.read_csv('research/prove_wrong/clean.csv').dropna(subset=['actual','p_over']); D=D[D.actual!=D.line].copy(); D['y']=(D.actual>D.line).astype(int)
D['date']=D.date.astype(int); dates=sorted(D.date.unique())
pay=lambda a: np.where(a>0,a/100,100/-a)
ks=np.linspace(0,1,21)
def fitk(tr):
    res={}
    for sd,mask in [('U',tr.p_over<tr.mkt_over),('O',tr.p_over>=tr.mkt_over)]:
        t=tr[mask]; b=[(((t.mkt_over+k*(t.p_over-t.mkt_over))-t.y)**2).mean() for k in ks]; res[sd]=ks[int(np.argmin(b))]
    return res
out=[];K=[]
for i,d in enumerate(dates):
    if i<10: continue
    tr=D[D.date<d]; te=D[D.date==d].copy(); k=fitk(tr); K.append((d,k['U'],k['O']))
    kk=np.where(te.p_over<te.mkt_over,k['U'],k['O'])
    te['p_side']=te.mkt_over+kk*(te.p_over-te.mkt_over)
    out.append(te)
T=pd.concat(out); T['blend']=.5*T.p_over+.5*T.mkt_over; T['b25']=.25*T.p_over+.75*T.mkt_over
print('k (under, over) fitted walk-forward, first/last:',K[0],K[-1])
br=lambda p:((p-T.y)**2).mean()
for c in ['p_over','mkt_over','blend','b25','p_side']: print(c,'Brier %.4f'%br(T[c]),'avg over %.3f'%T[c].mean())
print('actual over',T.y.mean().round(3))
def sim(col,thr=.02,top=10,minp=-150):
    p=T[col]; evo=p*(1+pay(T.o))-1; evu=(1-p)*(1+pay(T.u))-1
    side=np.where(evo>=evu,'More','Less'); ev=np.maximum(evo,evu); pr=np.where(side=='More',T.o,T.u); win=np.where(side=='More',T.y==1,T.y==0)
    X=pd.DataFrame({'date':T.date,'player':T.player,'side':side,'ev':ev,'pr':pr,'win':win})
    X=X[(X.ev>=thr)&(X.pr>=minp)].sort_values('ev',ascending=False).drop_duplicates(['date','player'])
    if top: X=X.groupby('date').head(top)
    X['u']=np.where(X.win,pay(X.pr),-1)
    g=X.groupby('side').agg(n=('u','size'),win=('win','mean'),units=('u','sum'))
    return len(X),(X.side=='Less').mean(),X.win.mean(),X.u.sum(),X.u.sum()/max(len(X),1),g.round(2).to_dict('index')
for top in [10,None]:
  print('\nTOP',top)
  for c in ['p_over','blend','b25','p_side']:
    n,u,w,un,roi,g=sim(c,top=top); print(f'{c:9s} bets {n:5d} unders {u:.0%} win {w:.1%} units {un:+.1f} ROI {roi:+.1%}  {g}')
T.to_csv('research/prove_wrong/test2.csv',index=False)
