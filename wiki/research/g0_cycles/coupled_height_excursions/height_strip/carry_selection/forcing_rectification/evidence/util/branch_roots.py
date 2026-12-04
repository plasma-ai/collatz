"""All-phase branch-root repair: endpoints are generated from source probes."""
from collections import deque
from fractions import Fraction as F
from util.branch_shooting import OWNER,profile,probe,envelope,require,shooting


def root_graph(p,d,limit=10000):
 t=p['t']; alpha=p['alpha'][:t];caps=envelope(p,d)
 P,Q=d*p['P'][0],d*p['Q'][0]
 require(P.denominator==Q.denominator==1,'ordinary source nodes')
 initial={int(P),int(Q),(int(P)+int(Q))//2}
 for mode in ['bisection','secant']:
    r=shooting(p,d,mode)
    initial.update(z[2] for z in r['trajectory'])
 queue=deque(sorted(initial));seen={};roots={};edges={}
 while queue and len(seen)<limit:
    z=queue.popleft()
    if z in seen:continue
    r=probe(alpha,d,z,caps);seen[z]=r
    if r.get('legal'):
        R=[F(v) for v in r['R']]
        E=[R[i%t]-d*p['P'][i] for i in range(t+1)]
        require(E[-1]-E[0]==d*p['U'][0],'actual antiperiodic source seam')
        full_charge=sum(p['c'][i]*(d*(1<<r['q'][i])-d*(1<<p['ell'][i]))
                        for i in range(t))-(1<<p['a'])*d*p['U'][0]
        require(p['D']*E[0]==full_charge,'complete signed charge and seam term')
        if r.get('ordinary'):
            require(full_charge!=0,'accepted correction has nonzero source charge')
        r['source_charge']=str(full_charge)
    if r.get('ordinary'):roots.setdefault(tuple(r['v']),r)
    if not r.get('legal'):edges[z]=[];continue
    R=F(r['R'][0]);n=R.numerator//R.denominator
    ceil_R=-((-R.numerator)//R.denominator)
    dest=sorted({v for v in [n,ceil_R] if 1<=v<=caps[0]})
    edges[z]=dest
    queue.extend(v for v in dest if v not in seen)
 return dict(complete=not queue,nodes=len(seen),initial=sorted(initial),
             accepted=list(roots.values()),edges=edges,states=seen)
