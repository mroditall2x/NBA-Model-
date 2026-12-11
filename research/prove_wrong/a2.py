import pandas as pd, glob, os, numpy as np
R='slate'
C=[]
for f in sorted(glob.glob(R+'/*/card_graded.csv')):
    c=pd.read_csv(f); c['date']=f.split('/')[-2]; C.append(c)
C=pd.concat(C,ignore_index=True)
print(C.columns.tolist()); print(C.result.value_counts())
C=C[C.result.isin(['Win','Loss'])].copy(); C['w']=(C.result=='Win').astype(int)
def pay(pr): return np.where(pr>0,pr/100,100/np.abs(pr))
C['u']=np.where(C.w==1,pay(C.price.fillna(-110)),-1)
C['period']=np.where(C.date.astype(int)>=1115,'after 11/15 rule','before')
print(C.groupby(['period','tier','side']).agg(n=('w','size'),win=('w','mean'),p=('p','mean'),units=('u','sum')).round(3))
t=C[C.top==True]
print('\nTOP picks'); print(t.groupby(['period','side']).agg(n=('w','size'),win=('w','mean'),p=('p','mean'),units=('u','sum')).round(3))
print('\nstandard by stat side since 11/15'); s=C[(C.tier=='standard')&(C.period!='before')]
print(s.groupby(['stat','side']).agg(n=('w','size'),win=('w','mean'),units=('u','sum')).round(2))
s['mo']=s.date.astype(str).str[:2]
print(s.groupby(['mo','side']).agg(n=('w','size'),win=('w','mean'),p=('p','mean'),units=('u','sum')).round(3))
