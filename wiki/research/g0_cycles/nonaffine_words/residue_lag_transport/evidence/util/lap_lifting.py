"""Exact principal-unit carry lifts and signed literal transport."""
from fractions import Fraction as Q
from math import gcd
from lag_smoothing import native, orbit, primitive, require
from checks import Cone, prefixes, corrections, numerator

def val(n,p):
    v=0
    while n%p==0:
        n//=p; v+=1
    return v


def factors(n):
    out=[]; p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
        p+=1 if p==2 else 2
    if n>1:
        out.append(n)
    return out


def modq(x,n):
    return x.numerator*pow(x.denominator,-1,n)%n


def crt(a,n,b,m):
    require(gcd(n,m)==1,'coprime lap moduli')
    return (a+n*((b-a)*pow(n,-1,m)%m))%(n*m), n*m


def lift(cone,f,cs,beta0):
    K,A,H=cone.K,sum(f),prefixes(f)
    # beta0 is an explicit image witness modulo gcd(inverse_scale,D).
    N=gcd(cone.scale,cone.D)
    b0=[sum(a*x for a,x in zip(row,beta0)) for row in cone.matrix]
    rhs0=[Q(3)**c*Q(2)**H(j-c) for j,c in enumerate(cs)]
    require(all(modq(x-y,N)==0 for x,y in zip(b0,rhs0)),'baseline modular image')
    laps=[0]*K; moduli=[1]*K; local=[]
    for p in factors(cone.D):
        v,s=val(cone.scale,p),val(cone.D,p)
        if v<=s:
            continue
        modulus=p**v
        lam=pow(3,K,modulus)*pow(2,-A,modulus)%modulus
        exponents=[]
        for j in range(K):
            ratio=modq(b0[j]/rhs0[j],modulus)
            require((ratio-1)%p**s==0,'principal-unit ratio')
            ell=0
            for level in range(s+1,v+1):
                mod=p**level; power=p**(level-s-1)
                base=pow(lam,power,mod)
                delta=ratio*pow(pow(lam,ell,mod),-1,mod)%mod
                aa=((base-1)//p**(level-1))%p
                bb=((delta-1)//p**(level-1))%p
                digit=bb*pow(aa,-1,p)%p
                ell+=digit*power
                require(pow(lam,ell,mod)==ratio%mod,'Hensel lap digit')
            exponents.append(ell)
            laps[j],moduli[j]=crt(laps[j],moduli[j],ell,p**(v-s))
        local.append(dict(prime=p,inverse_valuation=v,conductor_valuation=s,exponents=exponents))
    laps=[a-n if 2*a>n else a for a,n in zip(laps,moduli)]
    new=tuple(c+K*n for c,n in zip(cs,laps))
    shift=-(min(new)//K)*K
    new=tuple(c+shift for c in new)
    beta=cone.solve(f,new)
    require(all(gcd(b.denominator,cone.D)==1 for b in beta),'full inverse powers cancelled')
    return new,beta,dict(modulus=N,local=local,laps=laps)


def signed_check(w,f,cs,beta):
    cone=Cone(w); K=len(w); S,H=prefixes(w),prefixes(f)
    require(len(set((j-c)%K for j,c in enumerate(cs)))==K,'permuting labels')
    require(all(gcd(b.denominator,cone.D)==1 for b in beta),'full D-unit coefficients')
    for j,c in enumerate(cs):
        require(sum(b*Q(2)**S(j-t) for t,b in enumerate(beta))==Q(3)**c*Q(2)**H(j-c),
                'literal forward and decorated prefix inverse rows')
    lam=sum(modq(b,cone.D)*pow(3,-t,cone.D) for t,b in enumerate(beta))%cone.D
    require((numerator(f)-lam*numerator(w))%cone.D==0,'full-conductor transport')
    d,X=native(w)
    Y=orbit(f,3,d)
    require(all(y.denominator==1 and y.numerator%2 for y in Y),'whole odd integer target')
    E=corrections(f,cs)
    for j,c in enumerate(cs):
        row=[b*Q(2)**S(j-t) for t,b in enumerate(beta)]
        average=sum(a*X[(j-t)%K] for t,a in enumerate(row))/sum(row)
        require(Y[(j-c)%K]==average+d*E[j],'signed finite crossing identity')
        require(3*Y[j]+d==2**f[j]*Y[(j+1)%K],'literal target edge')
    require(min(Y)>1 and len(primitive(f))<K,'nontrivial positive target, original period drop')
    return dict(word=w,target=f,carries=cs,beta=[str(b) for b in beta],
                coefficient_signs=[(b>0)-(b<0) for b in beta],multiplier=lam,
                d=d,source_min=str(min(X)),target_min=str(min(Y)),
                source_max=str(max(X)),target_max=str(max(Y)),
                source_period=K,target_period=len(primitive(f)),
                source_denominator=d,target_denominator=orbit(f)[0].denominator)
