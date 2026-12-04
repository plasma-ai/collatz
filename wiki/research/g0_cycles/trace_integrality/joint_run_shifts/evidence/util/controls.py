"""Literal controls and a simultaneously legal move excluded by separate legality."""
import itertools
import json
from math import gcd, lcm
import sympy as sp
from common import F, Y, HERE, states, polynomial, prefixes, period
from checks import require


def words(k,a):
    for cuts in itertools.combinations(range(1,a),k-1):
        z=(0,)+cuts+(a,)
        yield tuple(z[i+1]-z[i] for i in range(k))


def main():
    rows=[]
    for name,e,b,m in [('minus5',(1,2),-1,3),('minus17',(1,1,1,2,1,1,4),-1,3),
                       ('negative5',(1,2),1,3),('negative17',(1,1,1,2,1,1,4),1,3),
                       ('five13',(1,1,5),1,5),('five17',(1,3,3),1,5)]:
        xs=states(e,b,m);D=2**sum(e)-m**len(e)
        require(all(x.denominator==1 and int(x)%2 for x in xs),name+' integer odd source')
        require(all(m*xs[i]+b==2**e[i]*xs[(i+1)%len(e)] for i in range(len(e))),name+' literal rows')
        admitted=[v for v in words(len(e),sum(e)) if all(y.denominator==1 for y in states(v,b,m))]
        rows.append(dict(name=name,word=e,b=b,m=m,D=D,states=list(map(str,xs)),
                         admitted=len(admitted),nonrotations=sum(not any(
                             tuple(e[i:]+e[:i])==v for i in range(len(e))) for v in admitted)))
    require([r['admitted'] for r in rows]==[2,7,2,7,6,6], 'complete control cell counts')
    require([r['nonrotations'] for r in rows]==[0,0,0,0,3,3], 'complete control rotations')
    e=(1,1,5);v=(1,3,3);G=sp.Poly(Y**3-128,Y,domain=sp.QQ)
    q=sp.rem(polynomial(v)*sp.invert(polynomial(e),G),G)
    require(q==sp.Poly((Y+8)/10,Y,domain=sp.QQ) and gcd(10,3)==1,'five-map full coefficient filter')
    X,Z=states(e,1,5),states(v,1,5)
    W=[F(2**s) for s in prefixes(e)];C=[w*x for w,x in zip(W,X)]
    V=[(a+8*b)/10 for a,b in zip(W[1:]+[128*W[0]],W)]
    H=[(a+8*b)/10 for a,b in zip(C[1:]+[128*C[0]],C)]
    require(V==[2**s for s in prefixes(v)] and H==[a*z for a,z in zip(V,Z)],'five-map complete forcing and cofactor')
    require(max(Z)<max(X) and period(v)==period(e)==3,'five-map original rank')
    e=(1,2,1,1,1,4);v=(1,1,1,2,1,4);K=len(e);D=2**sum(e)-3**K
    S,T=prefixes(e),prefixes(v)
    h=[t-s for s,t in zip(S,T)]
    require(h==[0,0,-1,-1,0,0],'two adjacent lowered prefixes')
    require(all(e[i]+h[(i+1)%K]-h[i]>=1 for i in range(K)),'simultaneously legal')
    one=[0,0,0,-1,0,0]
    require(min(e[i]+one[(i+1)%K]-one[i] for i in range(K))==0,'second move illegal separately')
    Re,Rv=polynomial(e),polynomial(v);G=sp.Poly(Y**K-2**sum(e),Y,domain=sp.QQ)
    q=sp.rem(Rv*sp.invert(Re,G),G);den=lcm(*(int(c.q) for c in q.all_coeffs()))
    xs,ys=states(e,59),states(v,59)
    require(all(x.denominator==1 and x>0 and int(x)%2 for x in xs+ys),'joint move actual integer source and target')
    require(max(xs)==967 and max(ys)==775 and period(v)==K,'joint move original rank')
    require(den==800 and gcd(den,D)==5,'scalar admission fails coefficient certificate')
    require(sp.expand((Rv-Re).as_expr()+4*Y**2*(Y+2))==0,'joint move polynomial factor')
    out=dict(controls=rows,five_filter='(Y+8)/10',joint_legality_counterexample=dict(
        source=e,target=v,b=59,D=D,source_states=list(map(str,xs)),target_states=list(map(str,ys)),
        quotient=str(q.as_expr()),coefficient_denominator=den))
    (HERE/'controls.json').write_text(json.dumps(out,indent=2)+'\n')
