"""A complete unit countertest for source-free all-phase root convergence."""
from collections import deque
from fractions import Fraction as F

from util.branch_shooting import probe,envelope,require
from util.branch_phases import odd_neighbors,odd_part


def kernel(alpha,initial,orbit):
    t=len(alpha);caps=envelope(dict(t=t,a=sum(alpha),alpha=alpha),1)
    queue=deque(initial);seen={};edges={}
    while queue:
        phase,z=queue.popleft();state=(phase,z)
        if state in seen:continue
        aa=alpha[phase:]+alpha[:phase];cc=caps[phase:]+caps[:phase]
        r=probe(aa,1,z,cc);seen[state]=r;dest=set()
        for k in [-2,1,3]:
            scaled=F(z)*(F(2)**k);rr=probe(aa,1,scaled,cc)
            require(rr['q']==r['q'] and rr['v']==r['v'] and rr.get('R')==r.get('R'),
                    'canonical branch invariant under every tested dyadic scale')
        if orbit:
            n=odd_part(3*z+1);j=(phase+1)%t
            if n<=caps[j]:dest.add((j,n))
        if r['legal']:
            require(not r['ordinary'],'no ordinary target in this complete generated unit graph')
            for k in range(t):
                j=(phase+k)%t;y=F(r['R'][k])/(1 << r['q'][k])
                for n in odd_neighbors(y):
                    if n>0 and (n << r['q'][k])<=caps[j]:dest.add((j,n))
        edges[state]=sorted(dest);queue.extend(s for s in dest if s not in seen)
    require(all(s in seen for v in edges.values() for s in v),'complete finite graph closure')
    return dict(alpha=alpha,caps=caps,initial=initial,orbit=orbit,nodes=len(seen),
                legal=sum(r['legal'] for r in seen.values()),
                states=[dict(state=s,probe=r,edges=edges[s]) for s,r in seen.items()])
