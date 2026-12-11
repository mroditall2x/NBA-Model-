# drop broken feed odds (|price| < 100 or hold outside 0-12%) -> clean.csv. Run after build.py.
import pandas as pd, numpy as np
D=pd.read_csv('research/prove_wrong/all.csv')
imp=lambda a: np.where(a>0,100/(a+100),-a/(-a+100))
bad=(D.o.abs()<100)|(D.u.abs()<100); D['vig']=imp(D.o)+imp(D.u); bad|=(D.vig<1)|(D.vig>1.12)
print('broken odds rows',int(bad.sum()),f'({bad.mean():.0%})'); D[~bad & D.o.notna()].to_csv('research/prove_wrong/clean.csv',index=False)
