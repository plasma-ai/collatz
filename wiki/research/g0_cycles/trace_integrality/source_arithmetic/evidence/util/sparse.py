"""Complete fixed-331 first test with at most three high rows."""
from fractions import Fraction
from math import gcd
from .common import carry, need, canon, comps


def run():
    H=30;Q=331;J=(2**H-1)//Q
    need(2**83<3**53,'finite low-run sum bound')
    rows=[]
    for n in range(1,4):
        stat=dict(high_rows=n,cells=[],run_necklaces=0,integer_anchors=0)
        # The exact determinant inequality removes the loose finite upper bound.
        for s in range(29*n+1,52*n):
            K=n+s;A=31*n+s;D=2**A-3**K
            if D<=0 or gcd(K,A)>1 or K%11:continue
            stat['cells'].append([K,A])
            for c in comps(s+n,n):
                a=tuple(v-1 for v in c)
                if canon(a)!=a:continue
                C=0;S=0
                for v in a:
                    C=3**(v+1)*C+Q*3**v*2**S
                    S+=31+v
                z=Fraction(C,D)
                # Use the original literal positive word, not just the sparse rows.
                e=tuple(v for length in a for v in (31,)+(1,)*length)
                x=2*J*z-1
                need(x==Fraction(carry(e,3),D),'ordinary fixed-point equivalence')
                need(x>0,'positive ordinary rational candidate')
                stat['run_necklaces']+=1
                if z.denominator!=1:continue
                stat['integer_anchors']+=1
                start=z
                for v in a:
                    z=3**v*(3*z+Q)/2**(31+v)
                    need(z.denominator==1 and z.numerator%2,'literal sparse odd state')
                need(z==start,'literal return')
        rows.append(stat)
        print(stat,flush=True)
    return rows
