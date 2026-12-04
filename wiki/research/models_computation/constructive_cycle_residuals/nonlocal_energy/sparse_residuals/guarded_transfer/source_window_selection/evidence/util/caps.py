"""Odd upper caps and exact bidirectional consistency."""
from pathlib import Path
import json
import time
import gmpy2
from gmpy2 import mpz, mpq
from util.source import need, source_seed, stream
from util.records import records


def floorodd_ratio(a,b):
    q=a//b
    return q if q%2 else q-1


def ceilodd_ratio(a,b):
    q=-((-a)//b)
    return q if q%2 else q+1


def forward_round(w,n,p=3,c=1):
    path=[n]
    for e in w:
        n=floorodd_ratio(p*n+c,mpz(1)<<e);path.append(n)
    return path


def cap_counterexample():
    w=[1,1,1,1,4];D,N=source_seed(w)
    n=mpz(63);starts=[]
    for _ in range(100):
        path=forward_round(w,n);starts.append(int(n))
        if path[-1]==n:break
        need(path[-1]<n,'one-sided monotone decrease');n=path[-1]
    else:raise ArithmeticError('bounded one-sided first test exceeded')
    need(path==[7,11,17,25,37,7],'rounded counterexample changed')
    defects=[int((mpz(1)<<e)*path[i+1]-3*path[i]-1) for i,e in enumerate(w)]
    need(defects==[0,0,-2,-2,0],'rounding defects')
    return dict(word=w,D=str(D),N=str(N),minimum=float(mpq(N,D)),
                initial_upper=63,iterated_starts=starts,positive_fixed_path=path,
                signed_equation_defects=defects)


def two_way(w,p=3,c=1):
    D,N=source_seed(w,p,c)
    if D<0:D,N=-D,-N
    ns=[z for i,z in stream(w,D,N,p,c)]
    upper=[ceilodd_ratio(z,D)+2 for z in ns]
    initial=list(upper);updates=0;rounds=0
    # Only small controls/counterexample are run through the iterative form.
    # Large sources use the algebraic fixed-point criterion, not a slow loop.
    for rounds in range(1,10001):
        changed=False
        for i,e in enumerate(w):
            j=(i+1)%len(w)
            z=floorodd_ratio(p*upper[i]+c,mpz(1)<<e)
            if z<upper[j]: upper[j]=z;updates+=1;changed=True
            if upper[j]<1:break
        if min(upper)<1:break
        for i in reversed(range(len(w))):
            j=(i+1)%len(w);e=w[i]
            z=floorodd_ratio((mpz(1)<<e)*upper[j]-c,p)
            if z<upper[i]: upper[i]=z;updates+=1;changed=True
            if upper[i]<1:break
        if min(upper)<1 or not changed:break
    else:raise ArithmeticError('bounded two-way first test exceeded')
    ordinary=all(z%D==0 for z in ns)
    if min(upper)>0:
        need(all((mpz(1)<<e)*upper[(i+1)%len(w)]==p*upper[i]+c for i,e in enumerate(w)),
             'stable positive caps do not close')
        need(ordinary and all(upper[i]*D==ns[i] for i in range(len(w))), 'wrong zero fibre')
    else:need(not ordinary,'ordinary source was wrongly removed')
    return dict(p=p,c=c,K=len(w),ordinary=ordinary,rounds=rounds,updates=updates,
                final_upper=list(map(int,upper)),empty=min(upper)<1,
                initial_upper=list(map(int,initial)))


def transport(w,n):
    D,N=source_seed(w);ns=[z for i,z in stream(w,D,N)]
    K=len(w);A=sum(w);need(records(w)==[0] and N==min(ns),'unique minimum record')
    U=mpq(K*(mpz(1)<<A),3*D)
    need(N<=n*D and n<U,'candidate not in upper height interval')
    # Real itinerary transport: candidates need not be integral after the
    # first wrong letter. Check every proper forward/backward height cap.
    y=mpq(n);cap=U; forward=[]
    for i,e in enumerate(w[:-1]):
        y=(3*y+1)/(mpz(1)<<e);cap=(3*cap+1)/(mpz(1)<<e)
        need(n<y<=cap,'proper forward height exclusion')
        forward.append(y)
    y=mpq(n);cap=U
    for e in reversed(w[1:]):
        y=((mpz(1)<<e)*y-1)/3;cap=((mpz(1)<<e)*cap-1)/3
        need(n<=y<=cap,'proper backward height exclusion')
    x=mpz(n);first=None
    for i,e in enumerate(w):
        z=3*x+1;actual=int((z&-z).bit_length()-1)
        if actual!=e:
            first=dict(edge=i,start=str(x),expected=e,actual=actual);break
        x=z>>e
    if first is None:need(x==n or N!=n*D,'ordinary closure check')
    return dict(K=K,A=A,candidate=n,source_minimum=float(mpq(N,D)),
                passes_all_proper_forward_and_backward_height_caps=True,
                first_itinerary_defect=first,
                full_real_return=float((mpz(3)**K*n+N)/(mpz(1)<<A)))
