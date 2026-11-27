"""Construct full identities missed by a bounded tail census; exact first tests."""
from .literal import N,D,F,require,smooth,rank

def order_mod_return(q):
    # T_13 is a permutation modulo q. Its orbit of 1 necessarily returns.
    inv16=pow(16,-1,q) if q>1 else 0
    x=1%q; m=0
    while True:
        x=((9*x+5)*inv16)%q; m+=1
        if x==1%q: return m

def verify():
    out=[]
    for r in range(1,9):
        q=3**r-2**r; m=order_mod_return(q); d=2*m
        # Place the neutral modular return before the one-run, to obtain positive slope.
        v=(1,3)*m+(1,)*r
        lam=F(N(v)-D(v),2*q*3**d); mu=1-lam
        require(smooth(lam) and smooth(mu),('smooth',r,m))
        require(lam>0,('positive slope',r,m))
        for n in (d,d+1,d+3):
            w=(1,)*r+(2,)*n; t=v+(2,)*(n-d)
            require((len(t),sum(t))==(len(w),sum(w)),('cell',r,n))
            require(F(N(t))==lam*N(w)+mu*D(w),('identity',r,n))
            require(rank(t)<rank(w),('rank',r,n))
        # Two distinct run lengths and a repeated presentation test whole-source transport.
        w=(1,)*r+(2,)*d+(1,)*r+(2,)*(d+1)
        t=v+v+(2,)
        require(F(N(t))==lam*N(w)+mu*D(w),('mixed',r))
        for h in (2,3):
            require(F(N(t*h))==lam*N(w*h)+mu*D(w*h),('repeat',r,h))
        out.append(dict(r=r,q=q,m=m,threshold=d,lambda_=str(lam),mu=str(mu),prefix=list(v) if r<=4 else None))
    z=(1,5,1,1)
    require(N(z)-D(z)==190, 'short r=3 modular core')
    for n in range(4,41):
        w=(1,1,1)+(2,)*n; t=z+(1,1,1)+(2,)*(n-4)
        require(81*N(t)==391*N(w)-310*D(w), 'short long-one full identity')
    return out
