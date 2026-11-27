"""Exact first repair test: two depth states, variable affine slopes and clocks.

State is current depth 2 or 3; integrality is required on both full
two-return cylinders. Output clock may vary on each state transition.
Self-loop slopes force the original clocks; the two-edge cycle forces
cross lengths to sum to 7 and weights to sum to 5, making the search finite.
"""
from fractions import Fraction as F
from itertools import combinations, product
from .future_context import source_residue, carry, CS, PIN



def carries(k,a):
    result={}
    for ones in combinations(range(k),a):
        word=tuple(int(i in ones) for i in range(k))
        c,_=carry(word)
        result[c]=''.join(map(str,word))
    return result


def states(d):
    # Every current+next cylinder: the shortest has d+4 steps.
    Q=1 << (d+4)
    out=[]
    for t in range(1,Q):
        lam=F(t,Q)
        for c in CS[d]:
            beta=(lam*PIN[d]-c)/(3**d-(1 << (d+1)))
            if all((lam*source_residue((d,e))+beta).denominator==1
                   and (lam*(1 << (d+e+2))).denominator==1 for e in (2,3)):
                out.append((lam,beta,c))
    return out


def run():
    ss={d:states(d) for d in (2,3)}
    cross=[]
    for k in range(1,7):
        for a in range(k+1):
            if 0<=5-a<=7-k:
                cross.append((k,a,carries(k,a),carries(7-k,5-a)))
    records=[]
    for u,v in product(ss[2],ss[3]):
        l2,b2,c2=u
        l3,b3,c3=v
        for k,a,ws,vs in cross:
            if l3/l2*F(9,8)!=F(3**a,1 << k):
                continue
            # y3 = l3*(9*x2+5)/8+b3, y2=l2*x2+b2.
            C=(1 << k)*(l3*F(5,8)+b3)-3**a*b2
            D=(1 << (7-k))*(l2*F(19,16)+b2)-3**(5-a)*b3
            if C in ws and D in vs:
                records.append(dict(slopes=[str(l2),str(l3)],betas=[str(b2),str(b3)],
                                    words={'22':carries(3,2)[c2],'23':ws[C],
                                           '32':vs[D],'33':carries(4,3)[c3]},
                                    below_B=l2<F(17,32) and l3<F(17,32)))
    return dict(state_candidates={str(d):len(ss[d]) for d in ss},records=records)
