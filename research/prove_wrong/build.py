import pandas as pd, glob, os, numpy as np
R='slate'
rows=[]
for d in sorted(glob.glob(R+'/*/')):
    b,e=d+'board_all.csv',d+'espn_box.csv'
    if not(os.path.exists(b) and os.path.exists(e)): continue
    B=pd.read_csv(b); E=pd.read_csv(e)
    E=E.rename(columns=str.strip)
    for c in ['PTS','REB','AST','3PM','STL','BLK','minutes']: E[c]=pd.to_numeric(E[c],errors='coerce')
    E['PR']=E.PTS+E.REB; E['PA']=E.PTS+E.AST; E['RA']=E.REB+E.AST; E['PRA']=E.PTS+E.REB+E.AST; E['SB']=E.STL+E.BLK
    long=E.melt(id_vars=['player','minutes'],value_vars=['PTS','REB','AST','3PM','STL','BLK','PR','PA','RA','PRA','SB'],var_name='stat',value_name='actual')
    long=long.drop_duplicates(['player','stat'])
    m=B.merge(long,on=['player','stat'],how='left')
    m['date']=os.path.basename(d.rstrip('/'))
    rows.append(m)
D=pd.concat(rows,ignore_index=True)
D['mkt_over']=np.where(D.side=='More',D.market,1-D.market)
D.to_csv('research/prove_wrong/all.csv',index=False)
print(len(D), D.actual.isna().mean(), (D.minutes==0).mean())
print(D[['p_over','mkt_over','model','market','o','u']].describe())
print(D.groupby('type')[['o','u']].apply(lambda x:x.notna().mean()))
