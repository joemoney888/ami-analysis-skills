import numpy as np, json
from calib import gen, boot_idx, wilson
from scipy import stats
out={}
for scn,seed in zip("ABCD",(101,102,103,104)):
    ss=np.random.SeedSequence(seed); rg,rb=[np.random.default_rng(s) for s in ss.spawn(2)]
    z=[];tt=[]
    for c in range(0,10000,200):
        x=gen(scn,rg,200,21); m=x.mean(1); idx=boot_idx(rb,200,1000,21,5,"circ"); ms=x[np.arange(200)[:,None,None],idx].mean(2)
        z.append(np.abs(m)/ms.std(1,ddof=1)); tt.append(np.abs(m)/(x.std(1,ddof=1)/np.sqrt(21)))
    z=np.concatenate(z); tt=np.concatenate(tt)
    for thr in (2.54,):
        k=int((z>=thr).sum()); out[scn]={"P(|Z|>=2.54)":[k/10000]+wilson(k,10000),"normal_nominal":2*stats.norm.sf(2.54),"P(|t_ord|>=2.54)":[(tt>=2.54).mean()],"t20_nominal":2*stats.t.sf(2.54,20),"z_quantiles_95_99":np.quantile(z,[.95,.99]).round(2).tolist()}
    print(scn,out[scn])
