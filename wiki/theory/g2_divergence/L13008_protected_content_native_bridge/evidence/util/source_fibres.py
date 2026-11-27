"""First test beyond canonical fibres: actual difference fibres and pure-native edges.

Reuses the freshly regenerated enclosing bank, not retained success.
No claim of cofinality or of an orbit exit. All support tests use this one
source's actual pair differences, and both complete local prices and the
next-cut body are independently reconstructed.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path
import json
import sys
import time

HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
import fibre_bank as fb
sb=fb.sb
need=fb.need


def val(z,p):
    a=0
    while z%p==0:
        z//=p
        a+=1
    return a


def main():
    start=time.monotonic()
    bank=json.loads((OUT/'fibre_bank.json').read_text())
    n=sb.N0
    xx,ss=[n],[0]
    for t in range(150):
        x=xx[-1]
        xx.append((3*x+1)//2 if x%2 else x//2)
        ss.append(ss[-1]+x%2)
    pp=[F(3**s,2**t) for t,s in enumerate(ss)]
    A,B=sb.INIT
    q0=F(A*n+B,A)
    qA=q0*F(8388603,8388608)
    qB=qA*F(1487503360,1487503359)
    D=int(bank['protected'])
    U0=sb.unit(q0.numerator)
    need(D>1 and U0%D==0 and gcd(D,11)==1,'nontrivial protected divisor')
    bycore={}
    differences=[]
    for j in range(1,149):
        for i in range(j):
            delta=abs(xx[j]-xx[i])
            if not delta:
                continue
            u=sb.unit(delta)
            differences.append((j,i,delta))
            bycore.setdefault(u,dict(first=j,i=i,core=str(u),difference=str(delta)))
    protected_differences=[dict(j=j,i=i,core=str(sb.unit(z)),quotient=str(sb.unit(z)//D))
                           for j,i,z in differences if sb.unit(z)%D==0]
    need(len(protected_differences)==18 and
         {int(row['core']) for row in protected_differences}=={U0,43*U0,1417*U0},
         'exact protected actual-difference fibres')

    @lru_cache(None)
    def supported_from(z, initial_denom=False):
        z=sb.unit(z)
        if initial_denom:
            z=fb.strip(z,11)
        z=fb.strip(z,U0)
        if z==1:
            return 0
        for j,i,delta in differences:
            z=fb.strip(z,delta)
            if z==1:
                return j
        return 149

    def body(q,t):
        y=q*pp[t]
        return y>0 and y<=2*xx[t] and y.denominator**2<=xx[t]**3

    def edge(q,r,t):
        y,yp=q*pp[t],r*pp[t]
        R,S=(r/q).as_integer_ratio()
        need(R!=S,'nontrivial edge')
        CS=sb.unit(R)*sb.unit(S)*sb.unit(R-S)
        J=y*CS/S
        # Independent primitive local triple: no native endpoint loss.
        N,a=y.as_integer_ratio()
        M,c=yp.as_integer_ratio()
        G=gcd(c*N,a*M)
        J2=F(G,a*c)*sb.unit(c*N//G)*sb.unit(a*M//G)*sb.unit((a*M-c*N)//G)
        need(J==J2,'two complete prices')
        paid=(body(q,t) and body(r,t) and body(r,t+1)
              and 2*max(y,yp)>=xx[t] and 4*J<xx[t] and J**16<=xx[t]**15
              and sb.unit(q.numerator)%sb.unit(S)==0)
        lam=2*(1-F(R,S))
        need(r==q+lam*(q/2-q),'adaptive affine identity')
        support_at=max(supported_from(r.numerator),supported_from(lam.numerator),
                       supported_from(lam.denominator,True))
        return dict(t=t,terminal=t+1,q_in=str(q),q_out=str(r),ratio=str(F(R,S)),
                    Jstar=str(J),leadings=[a,c],terminal_leading=(r*pp[t+1]).denominator,
                    paid=paid,supported=(support_at<=t),support_from=support_at,
                    auxiliary_paid=body(q/2,t),pure=(sb.unit(R)==sb.unit(S)==1),
                    native_changes=[val(R,2)-val(S,2),val(R,3)-val(S,3)],
                    ratio_minus_one_core=str(sb.unit(R-S)),
                    U=str(sb.unit(r.numerator)),V=str(sb.unit(r.denominator)))

    reports=[]
    for source,q,first in [('qA',qA,72),('qB',qB,105)]:
        data=next(v for v in bank['incoming_slices'] if v['incoming']==source)
        paid,supported,pure,fibres={},{},{},{}
        occurrences=dict(paid=0,supported=0,pure_supported=0,fibre_supported=0)
        for qr in data['outputs']:
            r=F(qr)
            u=sb.unit(r.numerator)
            birth=bycore.get(u)
            for t in range(first,149):
                e=edge(q,r,t)
                if not e['paid']:
                    continue
                occurrences['paid']+=1
                paid.setdefault(qr,e)
                if not e['supported'] or not e['auxiliary_paid']:
                    continue
                occurrences['supported']+=1
                supported.setdefault(qr,e)
                if e['pure']:
                    occurrences['pure_supported']+=1
                    pure.setdefault(qr,e)
                if birth is not None and birth['first']<=t:
                    e={**e,'fibre_witness':birth}
                    occurrences['fibre_supported']+=1
                    fibres.setdefault(qr,e)
        summary=dict(incoming=source,bank_outputs=len(data['outputs']),
                     distinct_paid=len(paid),distinct_supported=len(supported),
                     distinct_pure_supported=len(pure),distinct_fibre_supported=len(fibres),
                     occurrences=occurrences)
        expected=(358,27,4,1) if source=='qA' else (391,30,4,0)
        need((len(paid),len(supported),len(pure),len(fibres))==expected,
             'complete finite slice counts')
        print(summary,flush=True)
        reports.append(dict(summary=summary,pure=list(pure.values()),fibres=list(fibres.values()),
                            supported=list(supported.values())))
    result=dict(source=str(n),unchanged_initial=[A,B],first_payment=71,protected=str(D),
                pair_differences=len(differences),distinct_difference_cores=len(bycore),
                protected_differences=protected_differences,
                reports=reports,elapsed=time.monotonic()-start)
    (OUT/'source_fibres.json').write_text(json.dumps(result,indent=2)+'\n')
    print('protected differences',len(protected_differences),'cores',len({x['core'] for x in protected_differences}),
          'elapsed',result['elapsed'],flush=True)


if __name__=='__main__':
    main()
