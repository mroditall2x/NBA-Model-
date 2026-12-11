import pandas as pd, numpy as np
D=pd.read_csv('research/prove_wrong/clean.csv')
D=D.dropna(subset=['actual','p_over'])
D=D[D.actual!=D.line].copy()
D['y']=(D.actual>D.line).astype(int)
def br(p,y): return ((p-y)**2).mean()
def ll(p,y): p=np.clip(p,1e-3,1-1e-3); return -(y*np.log(p)+(1-y)*np.log(1-p)).mean()
print('n',len(D),'dates',D.date.nunique())
print('actual over rate %.3f | model %.3f | market %.3f'%(D.y.mean(),D.p_over.mean(),D.mkt_over.mean()))
print('Brier model %.4f market %.4f'%(br(D.p_over,D.y),br(D.mkt_over,D.y)))
print('LogL  model %.4f market %.4f'%(ll(D.p_over,D.y),ll(D.mkt_over,D.y)))
for w in [0.25,0.5,0.75]:
    p=w*D.p_over+(1-w)*D.mkt_over; print(' blend w_model=%.2f Brier %.4f'%(w,br(p,D.y)))
print('\nby stat'); print(D.groupby('stat').apply(lambda g: pd.Series({'n':len(g),'act':g.y.mean(),'model':g.p_over.mean(),'mkt':g.mkt_over.mean(),'B_mod':br(g.p_over,g.y),'B_mkt':br(g.mkt_over,g.y),'proj_minus_act':(g['mean']-g.actual).mean()})).round(3))
print('\nby type'); print(D.groupby('type').apply(lambda g: pd.Series({'n':len(g),'act':g.y.mean(),'model':g.p_over.mean(),'mkt':g.mkt_over.mean(),'B_mod':br(g.p_over,g.y),'B_mkt':br(g.mkt_over,g.y)})).round(3))
D['mon']=D.date.astype(str).str.zfill(4).str[:2]
print('\nby month'); print(D.groupby('mon').apply(lambda g: pd.Series({'n':len(g),'act':g.y.mean(),'model':g.p_over.mean(),'mkt':g.mkt_over.mean(),'B_mod':br(g.p_over,g.y),'B_mkt':br(g.mkt_over,g.y)})).round(4))
# where model disagrees with market
D['diff']=D.p_over-D.mkt_over
D['bucket']=pd.cut(D['diff'],[-1,-.15,-.10,-.06,-.03,.03,.06,.10,.15,1])
print('\nmodel minus market buckets'); print(D.groupby('bucket').apply(lambda g: pd.Series({'n':len(g),'model':g.p_over.mean(),'mkt':g.mkt_over.mean(),'actual_over':g.y.mean()})).round(3))
# minutes
print('\nminutes: model min - actual min, mean %.2f, MAE %.2f'%((D['min']-D.minutes).mean(),(D['min']-D.minutes).abs().mean()))
