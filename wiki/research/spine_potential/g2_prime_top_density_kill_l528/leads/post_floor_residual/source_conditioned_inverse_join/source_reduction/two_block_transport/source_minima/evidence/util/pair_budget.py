"""First tests of a genuine finite donor pool with unequal clocks.

The two donors are (n-15)/4 and (11*n-57)/16. The other two old shadows
are successive actual iterates of the first. No matching counts or exact
completion ratios are assumed.  Tests alone do not prove the pool supplier.
"""
from itertools import product
from arithmetic import require,source,T
from arithmetic import basepoint,rational_to_integer


def finite_prefixes(H=18):
    worst=[None]*(H+1); first_single_failure=None; first_pair_failure=None
    max_ratio=(0,None); words=0
    for bits in product('01',repeat=H-1):
        W='000'+''.join(bits) # H+2 input blocks
        n=source(W); donors=[(n-15)//4,(11*n-57)//16]
        require(4*donors[0]==n-15 and 16*donors[1]==11*n-57,'fixed integer donors')
        require(all(0<m<n for m in donors),'positive smaller pool')
        xs=donors[:];P=[0,0];p3=[1,1]
        for h in range(1,H+1):
            for j in range(2):
                for t in range(3):
                    if xs[j]%2: P[j]+=1;p3[j]*=3
                    xs[j]=T(xs[j])
            loss=2*h-P[1]
            row=dict(h=h,n=n,word=W,donors=donors,endpoints=xs[:],counts=P[:],loss=loss)
            if worst[h] is None or loss>worst[h]['loss']:worst[h]=row
            fail=[xs[j]*2**(3*h)>(n+5)*p3[j] for j in range(2)]
            if fail[1] and first_single_failure is None:first_single_failure=row
            if all(fail) and first_pair_failure is None:first_pair_failure=row
            ratio=xs[1]*2**(3*h)/((n+5)*p3[1])
            if ratio>max_ratio[0]:max_ratio=(ratio,row)
        words+=1
    return dict(H=H,words=words,third_worst=worst[1:],
                third_budget_failure=first_single_failure,
                pair_budget_failure=first_pair_failure,third_max_ratio=max_ratio,
                scope='exact finite comparisons; ratio only ranks examples')


def periodic_diagnostics():
    summary={};first_zero=[]
    for tail in (-7,-5):
        counts={};extremes={};total=0
        for h in range(3,13):
            for bits in product('01',repeat=h-3):
                W='000'+''.join(bits);z,_,_,_=basepoint(W,tail)
                v=rational_to_integer((11*z-57)/16)
                kind='negative' if v['endpoint']<0 else ('zero' if v['endpoint']==0 else 'positive')
                counts[kind]=counts.get(kind,0)+1
                extremes.setdefault(kind,dict(W=W,basepoint=str(z),head=v))
                total+=1
        summary[str(tail)]=dict(total=total,counts=counts,examples=extremes)
    return summary
