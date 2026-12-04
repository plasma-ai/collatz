"""Exact balanced-unit, literal compilation, and source-dependent dual costs."""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import itertools
import json
import math
import sys
from functools import reduce
from pathlib import Path

from source import source, norm_num

sys.set_int_max_str_digits(0)
ROOT = OUTPUT


def add(*terms):
    out={}
    for m,v in terms:
        for i,c in v.items():
            out[i]=out.get(i,0)+m*c
    return {i:c for i,c in out.items() if c}


def dot(v,ns):
    return sum(c*ns[i] for i,c in v.items())


def cost(v):
    return dict(mass=sum(map(abs,v.values())), height=max(map(abs,v.values()),default=0),
                support=len(v), coefficient_sum=sum(v.values()))


def unit(w,labels):
    h=w.index(1)
    u=add((1,{h:-3}),(1,{(h+1)%len(w):2}))
    j=next(i for i,e in enumerate(w) if e>=2)
    e=w[j]
    uh=add((1,{j:-3}),(1,{(j+1)%len(w):1<<e}))
    s=next(i for i in range(len(w)) if w[i-1]>1)
    k=1
    while w[(s+k-1)%len(w)]==1: k+=1
    qi=labels.index(f'q{s}')
    r={qi:1<<k,s:-1}
    P=add((1,r),((1<<k)-1,u))
    Q=add((1,uh),((1<<e)-3,u))
    if k==1: alpha,beta=1,0
    else:
        A,B=1<<(k-1),(1<<(e-1))-1
        beta=pow(B,-1,A)
        if beta>A//2: beta-=A
        alpha=(1-beta*B)//A
    z=add((alpha,P),(beta,Q))
    require((sum(z.values())==0), 'balanced: 52')
    return u,z,dict(k=k,e=e,alpha=alpha,beta=beta,
                   mass_bound=abs(alpha)*(6*(1<<k)-4)+abs(beta)*(6*(1<<e)-12))


def dual(w,D):
    K=len(w); bs=[]; b=1; invD=pow(D,-1,3)
    for a in range(K):
        bs.append(b)
        n=b<<w[a-1]
        n+=((-n*invD)%3)*D
        b=(n//3)%D
    require((b==1%D), 'balanced: 64')
    C=[b if b<=D//2 else b-D for b in bs]
    S=sum(C); N=S%D
    if N&1: N-=D
    j=next(a for a in range(K) if w[a-1]==min(w))
    C[j]+=((N-S)//D)*D
    v={}
    for a in range(K):
        z,r=divmod((C[a]<<w[a-1])-3*C[(a+1)%K],D)
        require((r==0), 'balanced: 73')
        if z: v[a]=z
    require((sum(v.values())%2==0), 'balanced: 75')
    return v,N


def difference_check(w,p=3,c=1):
    D,ns,labels=source(w,p,c)
    h=reduce(math.gcd,(abs(N-ns[0]) for N in ns),0)
    g=math.gcd(D,ns[0])
    require((h==2*g), (w,p,c,h,g))
    if p==3:
        u,z,bound=unit(w,labels)
        require((dot(u,ns)==c*D and dot(z,ns)==2*c*D), 'balanced: 86')
        require((cost(z)['mass']<=bound['mass_bound']), 'balanced: 87')
    return dict(K=len(w),p=p,c=c,g=g,h=h)


if __name__=='__main__':
    w=json.loads((ASSETS/'near_critical_word.json').read_text())
    D,ns,labels=source(w)
    u,z,bound=unit(w,labels)
    require((dot(u,ns)==D and dot(z,ns)==2*D), 'balanced: 95')
    c={labels.index(l):m for m,l in [(1,'x161'),(1,'q181'),(-1,'x159'),(-1,'x167')]}
    N=dot(c,ns)
    s=norm_num(N,even=True); M=N//s
    require((N>0 and M==2*3**7 and 0<s<D), 'balanced: 99')
    m=pow(M,-1,D)
    if m>D//2: m-=D
    k=(m*M-1)//D
    require(((1+k*s)%2==0), 'balanced: 103')
    literal=add(((1+k*s)//2,z),(-m,c))
    require((dot(literal,ns)==D-s and sum(literal.values())==0), 'balanced: 105')
    litcost=cost(literal)
    require(litcost['mass'] < 8750*D+4, 'balanced literal mass bound')
    require(litcost['height'] <= 3281*D+1, 'balanced literal height bound')
    require((litcost['mass']<=4*abs(m)+abs(1+k*s)*cost(z)['mass']//2), 'balanced: 107')
    dv,dn=dual(w,D)
    require((dot(dv,ns)==dn and 0<abs(dn)<D), 'balanced: 109')
    relation=add((1,z),(-2,u))
    require((dot(relation,ns)==0 and sum(relation.values())==2), 'balanced: 111')
    balanced=add((1,dv),(-sum(dv.values())//2,relation))
    require((dot(balanced,ns)==dn and sum(balanced.values())==0), 'balanced: 113')
    tests=[]
    for K in range(2,15):
        for e in range(2,14):
            ww=[1]*(K-1)+[e]
            if 2**sum(ww)>3**K:
                tests.append(difference_check(ww))
    for ww,p,c0 in [([1,2,2],3,1),([1,1,3],3,1),
                    ([1,2],3,-1),([1,1,1,2,1,1,4],3,-1),
                    ([1,1,5],5,1),([1,3,3],5,1)]:
        tests.append(difference_check(ww,p,c0))
    for n,t in [(6,2),(10,3),(20,4)]:
        ww=[1,2]*n; ww[-1]+=t
        tests.append(difference_check(ww))
    tests.append(difference_check(w))
    full=dict(word='near_critical_word.json',K=len(w),A=sum(w),
              unit2=[(c,labels[i]) for i,c in z.items()],unit2_cost=cost(z),
              unit2_bound=bound,quad=[(m,labels[i]) for i,m in c.items()],
              quad_norm_num=str(s),D=str(D),quad_divisor=M,
              compiler=dict(m=str(m),k=k, literal_terms=[(str(c),labels[i]) for i,c in literal.items()],
                            cost={key:str(value) for key,value in litcost.items()}),
              dual=dict(raw_cost=cost(dv), balanced_cost=cost(balanced),
                        numerator=str(dn), terms=[(c,labels[i]) for i,c in balanced.items()]),
              difference_tests=len(tests))
    (ROOT/'near_critical.constructions.json').write_text(json.dumps(full,indent=1))
    print(json.dumps(dict(unit2=full['unit2'],unit2_cost=cost(z),
                          literal_mass_bits=litcost['mass'].bit_length(),
                          literal_support=litcost['support'],literal_image=(D-s)/D,
                          dual_raw=cost(dv),dual_balanced=cost(balanced),
                          dual_image=dn/D,difference_tests=len(tests))))
