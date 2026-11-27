"""Paid ternary congruences in the full actual-prefix digit carry lattice.

The initial source multiplier is fixed at a_T, so multiplying a certificate
by powers of three is not mistaken for a content gain. All carry generators
are retained. Capped affine enumerations are explicitly incomplete.
"""
from pathlib import Path
from evidence_paths import output_path
from fractions import Fraction
from math import gcd, isqrt
from functools import reduce
from itertools import product
import json
from sympy import Matrix
import digit_roots as dg
al, ad, ker, ar = dg.al, dg.ad, dg.ker, dg.ar


def bezout(vals):
    g=0; coeff=[]
    for v in vals:
        a,b=g,v; u0,u1,v0,v1=1,0,0,1
        while b:
            q=a//b; a,b=b,a-q*b
            u0,u1=u1,u0-q*u1;v0,v1=v1,v0-q*v1
        if a<0:
            a,u0,v0=-a,-u0,-v0
        coeff=[u0*c for c in coeff]+[v0];g=a
    al.need(sum(v*c for v,c in zip(vals,coeff))==g,'complete Bezout identity')
    return g,coeff


def affine_search(root,K,RR,z,budget=None,cap=20000):
    """Exact enclosing Euclidean-ball enumeration for an affine l1 problem."""
    if not K:
        if budget is not None and sum(map(abs,root))>budget:
            return dict(verdict='complete',nodes=0)
        return dict(verdict='complete',price=sum(map(abs,root)),weights=root,
                    Q=ar.Qfrac(ker.mix(root,RR),z),nodes=0)
    K=ad.reduce_basis(K,[1]*len(root));L,D=ad.gram_ldl(K,[1]*len(root));n=len(K)
    G=Matrix([[ad.dot(a,b) for b in K] for a in K])
    v=Matrix([ad.dot(a,root) for a in K])
    alpha=[Fraction(t) for t in G.inv()*v]
    residual=Fraction(ad.dot(root,root))-sum(a*b for a,b in zip(alpha,v))
    al.need(residual>=0,'exact perpendicular distance')
    x=[0]*n
    for i in range(n-1,-1,-1):
        center=-alpha[i]-sum(L[j][i]*(x[j]+alpha[j]) for j in range(i+1,n))
        x[i]=(2*center.numerator+center.denominator)//(2*center.denominator)
    def rec(x):
        w=tuple(root[k]+sum(c*row[k] for c,row in zip(x,K)) for k in range(len(root)))
        F=ker.mix(w,RR)
        return sum(map(abs,w)),-ar.Qfrac(F,z),w,F
    best=rec(x);nodes=0;leaves=0
    if budget is not None and best[0]>budget:
        best=None
    class Capped(Exception):
        pass
    def go(i,used):
        nonlocal best,nodes,leaves
        nodes+=1
        if nodes>cap:
            raise Capped
        B=budget if budget is not None else best[0]
        left=Fraction(B*B)-residual-used
        if left<0:
            return
        if i<0:
            leaves+=1;r=rec(x)
            if r[0]>B:
                return
            if best is None or ((r[1],r[0])<(best[1],best[0]) if budget is not None else r<best):
                best=r
            return
        center=-alpha[i]-sum(L[j][i]*(x[j]+alpha[j]) for j in range(i+1,n))
        rr=left/D[i];den=center.denominator;num=center.numerator
        rad=isqrt(rr.numerator*den*den//rr.denominator)
        lo=-((-(num-rad))//den);hi=(num+rad)//den;pivot=num//den
        for h in range(max(pivot-lo,hi-pivot)+1):
            for q in ([pivot] if h==0 else [pivot-h,pivot+h]):
                if lo<=q<=hi:
                    x[i]=q;go(i-1,used+D[i]*(Fraction(q)-center)**2)
    verdict='complete'
    try:
        go(n-1,Fraction(0))
    except Capped:
        verdict='capped'
    out=dict(verdict=verdict,nodes=nodes,leaves=leaves,rank=n,budget=budget)
    if best is not None:
        out.update(price=best[0],Q=-best[1],weights=best[2],row=best[3])
    return out


def congruence(z,H,T,m):
    data=dg.construct(z,H,T);root=data['root'];K=data['K'][1:]
    RR=[tuple(r[1:3]) for r in H[T+1:T+data['h']+2]]
    precision=T+data['e'];mod=3**m
    r=ker.val(ker.mix(root,RR),z)//2**precision
    ev=[ker.val(ker.mix(k,RR),z)//2**precision for k in K]
    g,c=bezout(ev+[-mod])
    if r%g:
        return dict(z=z,T=T,m=m,verdict='empty_fixed_multiplier_class',obstruction_gcd=g)
    coords=[-r//g*a for a in c[:-1]]
    offset=tuple(root[j]+sum(a*k[j] for a,k in zip(coords,K)) for j in range(len(root)))
    lifted=ad.saturated([ev+[-mod]],len(K)+1)
    newK=[tuple(sum(a*k[j] for a,k in zip(v[:-1],K)) for j in range(len(root))) for v in lifted]
    al.need(len(newK)==len(K),'complete projected congruence kernel')
    out=dict(z=z,T=T,y=data['y'],e=data['e'],h=data['h'],m=m,
             root_price=sum(map(abs,root)),minimum=affine_search(offset,newK,RR,z))
    out['quality']=affine_search(offset,newK,RR,z,budget=out['root_price'])
    for which in ('minimum','quality'):
        ans=out[which]
        if 'weights' not in ans:
            continue
        w=ans['weights'];F=ker.mix(w,RR);ev1=ker.val(F,z)
        al.need(sum(w)==1,'fixed genuine source multiplier, no global scaling')
        P0=[tuple(r[1:3]) for r in H[T:T+data['h']+1]]
        al.need(ker.mix(w,P0)==(H[T][1],-z*H[T][1]),'exact original source root')
        al.need(ar.v2(ev1)==precision,'forced first failure unchanged')
        al.need((ev1//2**precision)%mod==0,'actual ternary congruence')
        ans['content']=gcd(*F);ans['primitive']=tuple(t//gcd(*F) for t in F)
        kk=abs(ev1//2**precision);v3=0
        while kk%3==0:
            kk//=3;v3+=1
        ans['v3_odd_evaluation']=v3
        ans['primitive_precision']=precision
    return out


def self_test():
    root=(3,-2,1);K=[(1,2,0),(0,1,-2)];RR=[(1,1),(3,0),(1,-2)];z=7
    for B in (4,7,11):
        want=[]
        for x,y in product(range(-20,21),repeat=2):
            w=tuple(r+x*u+y*v for r,u,v in zip(root,*K))
            if sum(map(abs,w))<=B and ker.val(ker.mix(w,RR),z):
                want.append((-ar.Qfrac(ker.mix(w,RR),z),sum(map(abs,w))))
        got=affine_search(root,K,RR,z,budget=B)
        al.need(got['verdict']=='complete','small affine self-test completed')
        al.need(((-got['Q'],got['price'])==min(want)) if want else ('Q' not in got),
                'independent coefficient-box affine check')


def main():
    self_test();out=[]
    for z,T in ((28,5),(28,14),(28,23),(28,42),(28,52),(704,3),(77032,41)):
        H=ker.generalized_history(z,900,3,1,False)
        for m in range(7):
            row=congruence(z,H,T,m);out.append(row)
            print(json.dumps({k:v for k,v in row.items() if k not in ('minimum','quality')} |
                             {name:{k:row[name].get(k) for k in ('verdict','price','Q','v3_odd_evaluation','nodes')}
                              for name in ('minimum','quality') if name in row},default=str),flush=True)
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(out,indent=2,default=str)+'\n')


if __name__=='__main__':
    main()
