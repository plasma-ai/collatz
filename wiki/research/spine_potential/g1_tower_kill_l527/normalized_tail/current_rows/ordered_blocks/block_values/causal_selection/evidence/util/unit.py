"""Complete odd-slope unit-value minimization on every triple."""
from itertools import combinations
from math import gcd
from optimizer import Q, triple_map
from common import check

def unit_minimum(rows,n,Y,only=None):
    E=rows[n]['t']+rows[n]['d']
    M=2**E
    candidates=[]
    for J in only if only is not None else combinations(range(n+1),3):
        lift=triple_map(rows,J)
        if lift is None:
            continue
        aa,bb=lift
        root=[a-Y*b for a,b in zip(aa,bb)]
        slopes=set()
        for r,b in zip(root,bb):
            if r:
                kink=-M*b/r
                q=(kink-1)/2
                j=int(q.numerator)//int(q.denominator)
                slopes.update((2*j+1,2*j+3))
        for u in slopes:
            v=M-Y*u
            z=[r*u+b*M for r,b in zip(root,bb)]
            D=sum(abs(x) for x in z)
            candidates.append((D,J,(u,v)))
    if not candidates:
        return None
    D,J,w=min(candidates)
    check(gcd(*w)==1 and Y*w[0]+w[1]==M,'primitive unit-value optimum')
    return dict(r=Q(M)/((Y+rows[n]['S'])*D),D=D,E=E,idx=J,image=w)
