"""First test of replacing a negative-center run by a smaller unit source.

Both literal orbits must close; a finite timeout is an error. These tests
do not decide a conditional statement on divergent orbits.
"""
from fractions import Fraction as F
import json
from util.center_math import check, clock, literal


def close(n):
    xs=[n]; words=[]; As=[F(1)]; seen={n}
    while n!=1:
        bit=n%2
        words.append(str(bit))
        As.append(As[-1]*F(3 if bit else 1,2))
        n=(3*n+1)//2 if bit else n//2
        check(n not in seen and len(words)<100000,'must close, no truncated rejection')
        seen.add(n);xs.append(n)
    return xs,''.join(words),As


def test(j,a=53):
    n=a*8**j-5
    m=a*4**j-1
    check(n%3 and m%3 and 0<m<n,'unit seed construction')
    xs,w,As=close(n)
    ys,v,Bs=close(m)
    check(w.startswith('110'*j),'original center run')
    check(v.startswith('1'*(2*j)),'donor all-ones run')
    check(ys[2*j]==xs[3*j]+4,'four-unit endpoint discrepancy')
    check(Bs[2*j]/As[3*j]==2**j,'available clock credit')
    lookup={z:h for h,z in enumerate(ys)}
    t=next(h for h,z in enumerate(xs) if z in lookup)
    M=lookup[xs[t]]
    gamma=Bs[M]/As[t]
    S=next(h for h,A in enumerate(As) if A<1)
    # First common state has no positive-cycle repetitions hidden in it.
    return {'a':a,'j':j,'n':n,'m':m,'first_meeting_t':t,'donor_M':M,
            'original_S':S,'gain':str(gamma),
            'pays_before_descent':t<S and gamma>1,
            'first_meeting_endpoint':xs[t],
            'original_odd':w[:t].count('1'),'donor_odd':v[:M].count('1')}


if __name__=='__main__':
    rows=[test(j) for j in range(1,42,2)]
    print(json.dumps(rows,indent=2))
