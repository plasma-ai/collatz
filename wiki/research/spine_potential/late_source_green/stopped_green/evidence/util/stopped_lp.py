"""Finite column generation for positive Green covers with stopped comparators.

Each column uses the same beta_J originals at clocks tau(x)<H. It has
boundary E[lambda_tau^q delta_T^tau(x)] and price Gamma-E[H_tau(x)].
No original/reference future is killed. The solver and dual search are only
diagnostics; a separately rounded witness and integer root checker are needed.
"""
import os
os.environ['OMP_NUM_THREADS']='1'
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
import sys,json,warnings
from pathlib import Path
import numpy as np
from scipy.optimize import linprog

K=int(sys.argv[1]);H=int(sys.argv[2]);Jmax=int(sys.argv[3]);Gamma=float(sys.argv[4])
out=Path(sys.argv[5]);maxround=int(sys.argv[6]) if len(sys.argv)>6 else 100
source_kind=sys.argv[7] if len(sys.argv)>7 else 'full'
if source_kind not in ('full','bad'):raise ValueError('source kind')
q=.25
def advance(x,w):
    odd=x&1
    if np.max(x)>np.iinfo(np.int64).max//3-2:raise ArithmeticError('overflow')
    return np.where(odd,(3*x+1)//2,x//2),w*np.where(odd,1.5**q,.5**q)
xs=np.arange(1<<K,1<<(K+1),dtype=np.int64)
if source_kind=='bad':
    def bad(x):
        if x%2==0:return False
        n=0;y=int(x)+1
        while y%2==0:n+=1;y//=2
        return ((3 if n%2 else 1)*y)%4==3
    xs=xs[np.array([bad(x) for x in xs])]
ws=np.full(xs.size,1/(1<<K));original_pre=0.
for h in range(H):
    original_pre+=ws.sum();xs,ws=advance(xs,ws)
ys,inv=np.unique(xs,return_inverse=True);mass=np.bincount(inv,weights=ws);n=len(ys)
paths=[];cols=[];prices=[];labels=[];seen=set()
for J in range(Jmax+1):
    x=np.arange(1<<J,1<<(J+1),dtype=np.int64);w=np.ones(x.size);pre=np.zeros(x.size)
    W=np.empty((H,x.size));P=np.empty_like(W);I=np.empty((H,x.size),dtype=np.int32)
    for c in range(H):
        idx=np.searchsorted(ys,x);valid=idx<n;loc=np.flatnonzero(valid)
        valid[loc]=ys[idx[loc]]==x[loc];idx[~valid]=n
        W[c]=w;P[c]=pre;I[c]=idx
        col=np.bincount(idx,weights=w,minlength=n+1)[:n]/x.size
        if np.any(col):
            cols.append(col);prices.append(Gamma-float(pre.mean()));labels.append({'J':J,'c':c})
        pre+=w;x,w=advance(x,w)
    if np.max(P[-1])<0 or float(P[-1].mean())>=Gamma:raise ArithmeticError('reference prefix')
    paths.append((W,P,I))
history=[];final=None
for iteration in range(maxround):
    M=np.array(cols).T/mass[:,None]
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        r=linprog(np.array(prices),A_ub=-M,b_ub=-np.ones(n),bounds=(0,None),
                  method='highs',options={'threads':1,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    if not r.success:raise ArithmeticError(r.message)
    eta=np.r_[-r.ineqlin.marginals/mass,0.]
    new=[];reduced=[]
    for J,(W,P,I) in enumerate(paths):
        rewards=P+W*eta[I]
        tau=np.argmax(rewards,axis=0)
        ids=np.arange(W.shape[1]);ix=I[tau,ids];ww=W[tau,ids]
        col=np.bincount(ix,weights=ww,minlength=n+1)[:n]/len(ids)
        pref=float(P[tau,ids].mean());price=Gamma-pref
        red=price-float(col@eta[:-1]);reduced.append(red)
        if red < -1e-7:
            key=(J,tau.tobytes())
            if key not in seen:
                seen.add(key);new.append((col,price,{'J':J,'tau':tau.tolist()}))
    row={'iteration':iteration,'columns':len(cols),'cost':float(original_pre+r.fun),
         'objective':float(r.fun),'new_columns':len(new),'min_reduced_cost':float(min(reduced)),
         'selected_columns':int(np.sum(r.x>1e-11))}
    history.append(row)
    if iteration<4 or iteration%10==0 or not new:
        print(json.dumps({'K':K,'H':H,**row}),flush=True)
    final=r
    if not new:break
    if iteration+1<maxround:
        for col,price,label in new:cols.append(col);prices.append(price);labels.append(label)

rec={'K':K,'H':H,'Jmax':Jmax,'Gamma':Gamma,'source_kind':source_kind,'original_prefix':float(original_pre),
     'original_boundary_states':n,'cost':float(original_pre+final.fun),
     'coefficient_sum':float(final.x.sum()),'history':history,
     'min_boundary_cover':float(np.min(M@final.x)),
     'weights':[{'a':float(a),'prefix':float(Gamma-prices[i]),**labels[i]}
                for i,a in enumerate(final.x)if a>1e-11]}
out.write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps({k:v for k,v in rec.items()if k not in ('weights','history')}),flush=True)
