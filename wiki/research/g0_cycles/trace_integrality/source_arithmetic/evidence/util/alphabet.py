"""Full residual orders and the source-state formula for two letters."""
from fractions import Fraction
from math import gcd
from sympy import divisors, n_order
from .common import carry, literal, need, rank, canon, comps, primitive

def test(e,b):
    K=len(e);D=2**sum(e)-3**K;E=abs(D)//gcd(abs(D),abs(b))
    xs=literal(e,3,b);H=max(e)-1;B=2**H-1
    if len(set(e))!=2 or min(e)!=1 or H<2:return None
    # One-place rotation: normalized profile is H on the letter-one phases.
    W=sum(2**sum(e[:i])*3**(K-1-i) for i in range(K) if e[i]==1)
    Q=E//gcd(E,W)
    need(B%Q==0 and gcd(Q,3)==1,'complete scalar support')
    need(Q==B//gcd(B,xs[0]+b),'state formula')
    need(all(B//gcd(B,x+b)==Q for x in xs),'phase-invariant residual')
    need(Fraction(b*W,D)==Fraction((2**(H+1)-3)*xs[0]-b,2*B),'exact weight identity')
    o2=int(n_order(2,Q)) if Q>1 else 1
    oratio=int(n_order(2*pow(3,-1,Q)%Q,Q)) if Q>1 else 1
    need(K%oratio==0,'source period condition')
    J=B//Q
    need(all((x+b)%(2*J)==0 for x in xs),'integer shifted quotient')
    z=[(x+b)//(2*J) for x in xs]
    for i in range(K):
        zn=z[(i+1)%K]
        if e[i]==1:
            need(z[i]%2==0 and 2*zn==3*z[i],'exact low row')
        else:
            need(z[i]%2==1 and 2**(H+1)*zn==3*z[i]+b*Q,'exact high row')
    hits=[]
    for h in range(1,H):
        r=[h if x==1 else 0 for x in e]
        v=tuple(e[i]+r[i]-r[(i+1)%K] for i in range(K))
        ys=literal(v,3,b)
        need((ys is not None)==(h%o2==0),'full-power iff')
        if ys:
            need(rank(v,ys)<rank(e,xs),'original rank')
            hits.append(h)
    return dict(e=e,b=b,E=E,H=H,Q=Q,J=J,ord2=o2,ord_ratio=oratio,hits=hits,
                normalized_min=min(z),normalized_max=max(z))




def run():
    tables=[]
    for H in range(2,31):
        qs=[int(q) for q in divisors(2**H-1)
            if q>1 and gcd(int(q),3)==1 and n_order(2,q)==H]
        rows=[dict(Q=q,ord_ratio=int(n_order(2*pow(3,-1,q)%q,q))) for q in qs]
        coprime=[r for r in rows if gcd(H,r['ord_ratio'])==1]
        tables.append(dict(H=H,residuals=rows,coprime_compatible=coprime))
        print('H',H,'residuals',len(qs),'coprime',coprime,flush=True)
    tests=[]
    for K in range(2,10):
        for A in range(K+1,2*K):
            D=2**A-3**K
            if D<=0:continue
            for e in comps(A,K):
                if len(set(e))!=2 or min(e)!=1 or max(e)<=2:continue
                if not primitive(e) or canon(e)!=e:continue
                b=D//gcd(D,carry(e,3))
                tests.append(test(e,b))
    # This source is the exact inherited coprime obstruction, not an ordinary source.
    e=(31,31)+(1,)*75;D=2**sum(e)-3**len(e);b=D//gcd(D,carry(e,3))
    control=test(e,b)
    need(control['Q']==331 and control['ord2']==30 and control['ord_ratio']==11,'coprime residual control')
    e=(1,)*17+(13,);D=2**sum(e)-3**len(e);b=D//gcd(D,carry(e,3))
    composite=test(e,b)
    need(composite['Q']==35 and composite['ord2']==12 and not composite['hits'],'composite residual control')
    need(all(not r['coprime_compatible'] for r in tables if r['H']<30),'finite gap exclusion')
    return dict(tables=tables, census=tests, control=control, composite_control=composite)
