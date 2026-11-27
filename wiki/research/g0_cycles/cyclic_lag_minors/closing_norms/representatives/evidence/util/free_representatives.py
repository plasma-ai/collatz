"""Construct free representatives and check exact local and matched criteria."""
from math import gcd,lcm
import json
import sympy as sp
from arithmetic import ASSETS,OUTPUT,read,require,val
from depth_audit import depths,poly,S,z
from matched_components import hom_cyclo


def representative(P,R,gamma,closing,primes):
    n=int(sp.degree(P,z));q=[0]*n;modulus=1
    for p in primes:
        pm=sp.Poly(P,z,modulus=p);lin=sp.Poly(z-closing[p],z,modulus=p)
        while pm.eval(closing[p])%p==0:pm=pm.exquo(lin)
        if pm.degree():
            qp=sp.rem((R-1)*sp.invert(gamma,pm.as_expr(),z,domain=sp.GF(p)),
                      pm.as_expr(),z,domain=sp.GF(p))
            qp=sp.Poly(qp,z)
        else:qp=sp.Poly(0,z)
        for i in range(n):q[i]+=modulus*((int(qp.nth(i))-q[i])*pow(modulus,-1,p)%p)
        modulus*=p
    Q=sum(x*z**i for i,x in enumerate(q))
    for t in range(n+1):
        F=sp.rem(R-gamma*(Q+t*modulus),P,z)
        N=int(sp.resultant(P,F,z))
        if N:return N
    raise AssertionError('nonzero degree-n norm polynomial has at most n roots')


def matched(row):
    w,mu,c=row['word'],row['mu'],row['c']
    K,A=len(w),sum(w);g=gcd(K,A);k,a=K//g,A//g
    R2=Rm=0;b=0
    for j,e in enumerate(w):
        R2+=c*2**b*z**(K-1-j);Rm+=c*mu**(K-1-j)*z**b;b+=e
    s=c*S(w,mu);D=abs(2**A-mu**K);blocks=[]
    for d in sp.divisors(g):
        P2=hom_cyclo(d,z**k,2**a);Pm=hom_cyclo(d,z**a,mu**k)
        Dd=abs(int(P2.subs(z,mu)));factors={int(p):int(e) for p,e in sp.factorint(Dd).items()}
        norms=[]
        for P,R,v in ((P2,R2,mu),(Pm,Rm,2)):
            N=representative(P,R,z-v,{p:v%p for p in factors},list(factors))
            for p,e in factors.items():
                t=val(s,p);vN=val(N,p)
                if t<e and int(sp.diff(P,z).subs(z,v))%p:
                    require(vN==t,'simple closing place exact deficient valuation')
                if t==0:require(vN==0,'unit value also handles ramified closing factor')
                if t>=e:require(vN>=e,'integral closing quotient norm divisor')
            norms.append(N)
        require((gcd(*norms)%Dd!=0)==(s%Dd!=0),'free matched component criterion')
        blocks.append(dict(d=int(d),D=Dd,norms=norms))
    L=lcm(*(r['D'] for r in blocks))
    return dict(word=w,mu=mu,c=c,D=D,S=s,L=L,blocks=blocks)


def bezout(a,b):
    if b==0:return 1,0
    x,y=bezout(b,a%b);return y,x-(a//b)*y


def pure_pair(w,mu=3,c=1):
    w,es=depths(tuple(w));K,A=len(w),sum(w);D=abs(2**A-mu**K);s=c*S(w,mu)
    require(gcd(K,A)==1,'coprime pure-field scope')
    factors={int(p):int(e) for p,e in sp.factorint(D).items()};norms=[]
    for n,b,m,v in ((K,2,A,mu),(A,mu,K,2)):
        P=z**n-b;R=c*poly(es,n,b);gam=z**m-v
        primes=[p for p in factors if n%p]
        u,t=bezout(n,m)
        closing={p:(pow(b,u,p)*pow(v,t,p))%p for p in primes}
        N=representative(P,R,gam,closing,primes)
        for p in primes:
            if val(s,p)<factors[p]:require(val(N,p)==val(s,p),'pure-field local deficiency')
            else:require(val(N,p)>=factors[p],'pure-field closing divisibility')
        norms.append(N)
    require((gcd(*norms)%D!=0)==(s%D!=0),'existential coprime paired criterion')
    return dict(word=w,D=D,S=s,norms=norms)


def main():
    rows=[matched(r) for r in read(ASSETS/'matched_words.json')]
    require(len(rows)==42,'complete matched first-test domain')
    repeat=next(r for r in rows if r['word']==[3]*5)
    require((repeat['D'],repeat['S'],repeat['L'])==(32525,6505,6505),
            'lcm is insufficient to recover product closure without an extra hypothesis')
    w,es=depths((2,3,3,2,1,2,1,1))
    raw=[abs(int(sp.resultant(z**n-b,poly(es,n,b),z))) for n,b in ((len(w),2),(sum(w),3))]
    require(raw==[82271,5473837840] and S(w)%73 and all(N%73==0 for N in raw),
            'every-Q whole-norm valuation overstatement is false')
    pure=[pure_pair(w),pure_pair((1,1,1,1,7)),pure_pair((1,1,3))]
    pure.extend(pure_pair(r['word'],r['mu'],r['c'])
                for r in read(ASSETS/'matched_words.json')[11:]
                if gcd(len(r['word']),sum(r['word']))==1)
    (OUTPUT/'free_representatives.json').write_text(json.dumps(
        dict(matched=rows,pure=pure,raw_norms=raw),indent=2)+'\n')
    print('42 matched cases and',len(pure),'pure paired cases; ramification and overlap checked')


if __name__=='__main__':main()
