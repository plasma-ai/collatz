"""First tests of the full binary/ternary circle lattice and volume price."""

from fractions import Fraction as F
from functools import reduce
from math import gcd,lcm,log2
import json
from .resonant_source import OWNER,load

checks=0


def require(ok,label):
    global checks
    checks+=1
    if not ok:
        raise RuntimeError(label)


def root11(h):
    modulus=1
    root=0
    for _ in range(h):
        root=next(root+j*modulus for j in range(3) if ((root+j*modulus)**2+11)%(3*modulus)==0)
        modulus*=3
    return root


def reduce_basis(basis,weights):
    def dot(x,y):
        return sum(w*a*b for w,a,b in zip(weights,x,y))
    u,v=basis
    while True:
        if dot(v,v)<dot(u,u):
            u,v=v,u
        n=dot(u,u)
        shift=(2*dot(u,v)+n)//(2*n)
        if not shift:
            return u,v,dot(u,u)
        v=tuple(b-shift*a for a,b in zip(u,v))


def compute():
    global checks
    checks = 0
    source=load('geometry_source',OWNER/'main.py')
    rows=[]
    for x0,index in [(7,1),(27,3),(48,0),(27,0),(27,2),(62,2),(2**16-1,3)]:
        C=x0+1
        blocks=source.orbit_blocks(x0,200)
        a,tail=source.window_data(blocks,index,index)
        b=sum(tail.values(),F(0))
        D=lcm(a.denominator,b.denominator)
        h=source.vp(D,3)
        A,B=int(D*a),int(D*b)
        s,t=A+B,A-B
        T=source.vp(b)
        K=source.vp(C+a+b)-T
        rho=root11(h)
        binary=2**(K-1)
        det=binary*D
        if D==1 or gcd(s,D)==1:
            slope=0 if D==1 else rho*t*pow(s,-1,D)%D
            basis=((D,0),(slope*binary%D,binary))
        else:
            require(gcd(t,D)==1,'at least one primitive ternary coefficient')
            slope=s*pow(rho*t*binary,-1,D)%D
            basis=((1,binary*slope),(0,binary*D))
        require(abs(basis[0][0]*basis[1][1]-basis[0][1]*basis[1][0])==det,
                'entire intersection-lattice determinant')
        U,V=D+abs(s),D+abs(t)
        first,second,Q=reduce_basis(basis,(U*U,11*V*V))
        require(Q*Q<=44*U*U*V*V*det*det,'exact rectangle-volume price')
        p,q=first
        require(q%binary==0 and (s*p-rho*t*q)%D==0,'both complete congruences')
        raw=[p*p*s*s+11*q*q*t*t,2*D*(p*p*s+11*q*q*t),D*D*(p*p+11*q*q)]
        content=reduce(gcd,raw)
        require(content%D==0,'full ternary content is retained')
        value=source.evaluate(raw,C)
        require(value>0 and source.vp(value)>=2*T+2*K,'unchanged nonzero original value')
        require(sum(map(abs,raw))<=Q,'complete coefficient norm fits the weighted quadratic')
        J=[v//content for v in raw]
        ratio=F(2**source.vp(source.evaluate(J,C)),sum(map(abs,J)))
        require(ratio*ratio*11*U*U*V*V>=2**(4*T+2*K),'full primitive volume guarantee')
        lower=T+K/2-(log2(11)/2+log2(U*V))/2
        rows.append(dict(C=C,block=index,p=p,q=q,axis=not p or not q,
                         primitive=J,ratio=str(ratio),gain=log2(ratio)/2,
                         guaranteed_gain=lower))
    return dict(checks=checks,rows=rows)
