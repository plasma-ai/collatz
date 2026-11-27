"""Couple a solved entry shadow to the actual second stabilized state."""

from flint import nmod_poly

from .arithmetic import A, geom, evaluate, lifted_log


def run(t, seeds=None):
    n,m,p,q = 17,27,3,5**t
    i,j = 1,15
    modulus = 5**(t+1)
    eps0 = A.balanced(n,m);T=A.ALGEBRA.prefixes(eps0)
    a,b=pow(-3,n,modulus),pow(2,m,modulus)
    r=b*pow(a,-1,modulus)%modulus;unit=(-r)%modulus
    gp=geom(a,b,p,modulus)
    P0=sum(pow(2,T[k],modulus)*pow(-3,n-1-k,modulus) for k in range(n))%modulus
    ci=pow(2,T[i],modulus)*pow(-3,n-1-i,modulus)%modulus
    cj=pow(2,T[j],modulus)*pow(-3,n-1-j,modulus)%modulus
    eta=(-2*(P0*gp+ci*pow(b,p-1,modulus))*pow(cj*gp*(1-r),-1,modulus))%modulus
    A.require(eta%5==0,'entry shadow has opposite-parity two-mark solutions')
    eps=eps0*(p*q);K=len(eps);E=sum(eps)
    F0=nmod_poly([(-pow(2,E,5))%5]+[0]*(K-1)+[1],5)
    Fp=nmod_poly([(-3*pow(2,E,5))%5]+[0]*K+[1],5)
    rows=[]
    for left in range(0,q,2):
        if seeds is not None and left % (q//5) not in seeds:
            continue
        right=lifted_log(unit,(pow(unit,left,modulus)-eta)%modulus,t)
        if right%2==0:
            continue
        powers=[0]*K
        for block in range(p*q):
            powers[n*block+i]=int(block%p==p-1)
            powers[n*block+j]=int(block%q in (left,right))
        f=[2**v for v in powers]
        A.require(evaluate(f,eps,-3,modulus)==0 and evaluate(f,eps,3,5)!=0,
                  'entry shadow and no true five-content')
        h,_=A.stabilize([2*v for v in f],eps)
        residue=evaluate(h,eps,-3,modulus)
        s=0;coeff=[]
        for v,e in zip(h,eps):
            coeff.append(v*pow(2,s,5)%5);s+=e
        Ph=nmod_poly(coeff[::-1],5)
        nullity=Ph.gcd(F0).degree()
        common_plus=Ph.gcd(Fp)
        plus_lower=common_plus.degree()
        linear=[]
        for alpha in range(1,5):
            if common_plus(alpha)!=0:
                continue
            beta=alpha
            for digit in range(1,t+1):
                mod=5**(digit+1)
                lifts=[beta+c*5**digit for c in range(5)
                       if (pow(beta+c*5**digit,K+1,mod)-3*pow(2,E,mod))%mod==0]
                A.require(len(lifts)==1,'simple anchor root lift')
                beta=lifts[0]
            value=evaluate(h,eps,beta,modulus)
            order=t+1 if value==0 else A.ALGEBRA.valuation(value,5)
            plus_lower+=order-1
            linear.append(dict(alpha=alpha,beta=beta,order_lower=order))
        rec=dict(left=left,right=right,residue=residue,neutral_nullity=nullity,
                 plus_nullity=common_plus.degree(),plus_order_lower=plus_lower,linear=linear,
                 same_root_certified=residue==0 and nullity>=t+1,
                 certified=plus_lower>=t+1 and nullity>=t+1)
        rows.append(rec)
    good=[row for row in rows if row['certified']]
    return dict(t=t,n=n,m=m,p=p,q=q,i=i,j=j,K=K,E=E,modulus=modulus,seeds=seeds,
                tested=rows,good=good,entry_shadow=True)
