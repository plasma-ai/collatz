"""Exact checks of the corrected window reduction, including boundary cases.

The infinite equivalence is proved in L10303; these are finite algebra
tests.  All guards raise exceptions and remain active under python -O.
"""
from fractions import Fraction as Q
from itertools import product


def need(ok,label):
    if not ok:
        raise ValueError(label)


def collect():
    records=[]
    for p,q in ((9,8),(243,128),(3,2),(5,4),(7,4)):
        length=8
        count=0
        for es in product((0,1), repeat=length+1):
            aa=[es[j+1]-es[j] for j in range(length)]
            mod=q**length
            B=sum(aa[j]*p**(length-1-j)*q**j for j in range(length))
            m0=(-B*pow(p,-length,mod))%mod
            if m0==0: m0=mod
            ms=[m0]
            for a in aa:
                num=p*ms[-1]+a
                need(num%q==0,'same integer source through finite word')
                ms.append(num//q)
            hs=[q*m-e for m,e in zip(ms,es)]
            need(all(h>0 for h in hs),'positive states')
            for j in range(length):
                need(q*hs[j+1]==p*hs[j]+(p-q)*es[j], 'guarded recurrence')
                need(hs[j+1]==-(-p*hs[j]//q), 'ceiling recurrence')
                r=sum((Q(aa[k])*Q(q,p)**(k-j)/p for k in range(j,length)),Q(0))
                r_alt=(-Q(es[j])+(1-Q(q,p))*sum(
                    (Q(es[k])*Q(q,p)**(k-j-1) for k in range(j+1,length+1)),Q(0))
                    +Q(es[-1])*Q(q,p)**(length-j))/p
                # Finite summation by parts has the explicit terminal term.
                need(r==r_alt,'finite summation by parts retains endpoint')
                need(abs(r)<=Q(1,p),'finite real window')
            count+=1
        records.append(dict(p=p,q=q,finite_codes=count))
    # Correct one-sided sign for q g'=p g+e: xi lambda^n=g_n+rho_n.
    # The periodic all-one *formal* tail already distinguishes the sign;
    # its constant error is positive 1/(p-q), not negative.
    p,q=2187,2048
    error=Q(1,p-q)
    need(p*error-q*error==1,'positive one-sided residual')
    # Local two-point counterexample to deriving digits {0,1} from that window.
    g0=442
    xi=Q(g0)+Q(2,p)
    g1=(p*g0+2)//q
    need(xi*Q(p,q)==g1,'two-point window endpoint')
    need(Q(0)<xi-g0<error,'within proposed one-sided window')
    need(q*g1-p*g0==2,'window permits a forbidden digit locally')
    out=dict(finite_guard_codes=records,eleven_step_positive_error=str(error),
             local_window_digit_two=dict(g0=g0,g1=g1,xi=str(xi)))
    return out
