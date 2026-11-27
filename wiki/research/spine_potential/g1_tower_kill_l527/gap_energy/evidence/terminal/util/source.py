"""Exact two-rank choice from direct birth and terminal-common-bit supports."""
from fractions import Fraction as F
import numpy as np
from . import witness as w
c=w.c


def oracle(records,B,s):
    width=max((K for a,l,K in records),default=0)+2
    f=np.zeros(width+1,dtype=np.int32)
    pa=np.zeros(width+1,dtype=np.int32)
    pl=np.zeros(width+1,dtype=np.int32)
    pos=np.arange(width+1,dtype=np.int32)
    best100=0;chosen=[]
    for a,l,K in records:
        if K-l<=s:continue
        ell=K-l-s
        x=l+int(np.argmax(2*f[l:K-s+1]-pos[l:K-s+1]))
        value2,at,start=max([(2*ell,None,l),(2*ell+int(f[l]),l,l),
                            (K-s+2*int(f[x])-x,x,x)],key=lambda item:item[0])
        if 50*value2-a>best100:
            q=[]
            if at is not None and f[at]>0:
                q.append((int(pa[at]),int(pl[at]),int(pl[at]+s+f[at])))
            if K-start>s:q.append((a,start,K))
            c.valid(B,q)
            c.check(c.score(q,s)==F(50*value2-a,100),'source-aware witness')
            chosen=q;best100=50*value2-a
        if f[K]<ell:
            values=np.minimum(pos[l+s:],K)-l-s
            mask=values>f[l+s:]
            f[l+s:][mask]=values[mask];pa[l+s:][mask]=a;pl[l+s:][mask]=l
    return F(best100,100),chosen


def records_for(rows,s,cap):
    B=rows[0]['B'];N=O=0;records=[]
    def source_runs(a,L,U):
        z=3**a*B-1
        return [(a,L+l,L+K) for l,K in c.runs((z>>L)&((1<<(U-L))-1)) if K-l>s]
    for r in rows:
        records.extend(source_runs(O+r['o'],N+1,N+r['k']))
        N+=r['k'];O+=r['o']+r['d']
    T=3**rows[-1]['d']*rows[-1]['m']
    target=T;source=3**O*B
    for a in range(cap+1):
        z=(target-1)&((source-1)>>N)
        for l,K in c.runs(z):
            if K-l>s:records.append((O+a,N+l,N+K))
        target*=3;source*=3
    return records,O,N


def source_aware(rows,s,cap):
    records,O,N=records_for(rows,s,cap)
    result,q=oracle(records,rows[0]['B'],s)
    return dict(value=str(result),selected=q,candidates=len(records),phase_shift=O,bit_shift=N)


def full_births_two_terminal(rows,s,cap):
    records,O,N=records_for(rows,s,cap)
    births=[r for r in records if r[0]<O]
    terminal=[r for r in records if r[0]>=O]
    return choose_two(rows[0]['B'],births,terminal,s)


def choose_two(B,births,terminal,s):
    allbase=sorted([K-l-s for a,l,K in births],reverse=True)
    power=len(allbase)+1
    den=1<<power
    best100den=0;chosen=[]
    def priced_value(lengths,a):
        return 100*sum(v<<(power-i) for i,v in enumerate(sorted(lengths,reverse=True)))-a*den
    for a in sorted(set(a for a,l,K in births)):
        q=[r for r in births if r[0]<=a]
        value=priced_value([K-l-s for b,l,K in q],a)
        if value>best100den:best100den=value;chosen=q
    for i,(a,l,K) in enumerate(terminal):
        value=priced_value(allbase+[K-l-s],a)
        if value>best100den:best100den=value;chosen=births+[(a,l,K)]
        for b,u,V in terminal[i+1:]:
            if K<=u:
                options=[(K,u)]
            else:
                lo=max(l,u);hi=min(K,V)
                if lo>hi:continue
                options=[(lo,lo),(hi,hi)]
            for end,start in options:
                if end-l<=s or V-start<=s:continue
                value=priced_value(allbase+[end-l-s,V-start-s],b)
                if value>best100den:
                    best100den=value;chosen=births+[(a,l,end),(b,start,V)]
    c.valid(B,chosen)
    value=F(best100den,100*den)
    c.check(c.score(chosen,s)==value,'full geometric births and two terminal intervals')
    return dict(value=str(value),selected=chosen,terminal_candidates=len(terminal),births=len(births))



def terminal_upper(rows,s,cap,unrestricted=False):
    records,O,N=records_for(rows,s,cap)
    births=[r for r in records if r[0]<O]
    base=sorted((K-l-s for a,l,K in births),reverse=True)
    bestbirth=max([F(0)]+[c.score([r for r in births if r[0]<=a],s) for a,l,K in births])
    maxE=0;upper=None;at=None
    z=3**O*rows[0]['B']
    for a in range(cap+1):
        available=([K-l-s for l,K in c.runs(z-1)] if unrestricted
                   else [K-l-s for b,l,K in records if b==O+a])
        maxE=max([maxE]+available)
        large=[v for v in base if v>maxE]
        V=sum((F(v,2**i) for i,v in enumerate(large)),F(0))+F(2*maxE,2**len(large))
        U=V-F(O+a,100)
        if upper is None or U>upper:upper=U;at=a
        z*=3
    return dict(birth_value=str(bestbirth),all_terminal_upper=str(upper),at=at,
                max_terminal_excess=maxE,base=base,cutoff=cap,
                certified_no_gain=upper<=bestbirth)
