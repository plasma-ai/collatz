"""A uniform two-state shadow constructor using the exact 17-period carry.

q=13*5**t, p=3; two marks are solved by two independent 5-adic root
conditions and CRT modulo four. The output proves finite instances of the
uniform algebraic construction described in the accompanying mathematical pages, not a strict bound.
"""
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from lane_carries import A,L,evolve,require


def iroot(modulus):
    z,m=2,5
    while m<modulus:
        hits=[z+d*m for d in range(5) if ((z+d*m)**2+1)%(5*m)==0]
        require(len(hits)==1,'unique square root of minus one')
        z,m=hits[0],5*m
    return z


def poly(values,eps,x,mod):
    return L.evaluate(values,eps,x,mod)


def constants(x,q,mod,hb,eps):
    z=pow(x,17,mod)
    B=pow(2,27,mod)
    T=A.ALGEBRA.prefixes(eps)
    pb=poly([1]*17,eps,x,mod)
    hh=poly(hb,eps,x,mod)
    ci=pow(2,T[1],mod)*pow(x,15,mod)%mod
    cj=pow(2,T[15],mod)*x%mod
    g3=(z*z+z*B+B*B)%mod
    gq=(pow(z,q,mod)-pow(B,q,mod))*pow(z-B,-1,mod)%mod
    zq=pow(z,q-1,mod)
    target0=-(pb*g3+ci*B*B)*gq*pow(cj*g3*zq,-1,mod)%mod
    target1=-(hh*g3+2*ci*B*B)*gq*pow(2*cj*g3*zq,-1,mod)%mod
    return target0,target1


def construct(t,eps,ustar,hb):
    mod=5**(t+1)
    length=5**t
    q=13*length
    unit=pow(2,27,mod)*pow(pow(3,17,mod),-1,mod)%mod
    zeta=iroot(mod)
    eta0=constants(-3,q,mod,hb,eps)[0]
    eta1=constants(3*zeta,q,mod,hb,eps)[1]
    candidates=[]
    for ar in (0,2):
        for br in (1,3):
            ka,kb=pow(zeta,-ar,mod),pow(zeta,-br,mod)
            U=(eta1+kb*eta0)*pow(ka+kb,-1,mod)%mod
            V=(U-eta0)%mod
            if U%5==V%5==1:
                candidates.append((ar,br,U,V))
    require(len(candidates)==1,'one pair of fourth-root classes')
    ar,br,U,V=candidates[0]
    aa=L.lifted_log(unit,U,t)
    bb=L.lifted_log(unit,V,t)
    # 5**t is one modulo four, so this is the least CRT representative.
    a=aa+length*((ar-aa)%4)
    b=bb+length*((br-bb)%4)
    require(0<=a<4*length<q and 0<=b<4*length and a!=b,'mark range')
    require((pow(-unit,a,mod)+pow(-unit,b,mod)-eta0)%mod==0,'entry shadow equation')
    ratio=unit*pow(zeta,-1,mod)%mod
    require((pow(ratio,a,mod)+pow(ratio,b,mod)-eta1)%mod==0,'stable shadow equation')
    first=[0,0,1]
    second=[int(j in (a,b)) for j in range(q)]
    word,ee,f=L.lane(17,27,1,15,first,second)
    h,u=A.stabilize([2*v for v in f],ee)
    require(u==ustar*(3*q),'literal least carry')
    h_expected=hb*(3*q)
    for block in range(3*q):
        if block%3==2:
            h_expected[17*block+1]+=2
        if block%q in (a,b):
            h_expected[17*block+15]+=2
    require(h==h_expected,'exact second-state expression')
    k,total=len(word),sum(word)
    dmod=(pow(2,total,mod)-pow(3,k,mod))%mod
    require(dmod==0,'whole denominator prime power')
    require(poly(f,ee,3,5)!=0,'five is absent from true content')
    entry=poly(f,ee,-3,mod)
    stable=poly(h,ee,3*zeta,mod)
    stable_old=poly(h,ee,-3,mod)
    require(entry==stable==0,'two actual full-polynomial shadow evaluations')
    require(stable_old%5==0 and stable_old%25!=0,'old root retains only one five')
    for x in (-3,3*zeta):
        require((pow(x,k+1,mod)-3*pow(2,total,mod))%mod==0,'upper anchor root')
        require((k+1)*pow(x,k,5)%5!=0,'upper anchor simple root')
    require((3*pow(-3,k-1,mod)-pow(2,total,mod))%mod==0,'lower anchor entry root')
    # Recheck the polynomial expressions directly for the smallest instance.
    identity_checked=False
    if t==1:
        from flint import fmpz_poly
        X=fmpz_poly([0,1]);Z=X**17;B=2**27
        G3=Z**2+B*Z+B**2
        Gq=sum((B**j*Z**(q-1-j) for j in range(q)),fmpz_poly())
        T=A.ALGEBRA.prefixes(eps)
        Pb=A.polynomial([1]*17,eps)
        Hb=A.polynomial(hb,eps)
        ci=2**T[1]*X**15;cj=2**T[15]*X
        Vq=B**a*Z**(q-1-a)+B**b*Z**(q-1-b)
        H,rem=divmod((Z**(3*q)-B**(3*q))*(Z-B),
                     (Z**3-B**3)*(Z**q-B**q))
        require(rem==0,'cyclic factor')
        R0=(Pb*G3+ci*B**2)*Gq+cj*Vq*G3
        R1=(Hb*G3+2*ci*B**2)*Gq+2*cj*Vq*G3
        require(H*R0==A.polynomial(f,ee) and H*R1==A.polynomial(h,ee),
                'full residual polynomial identities')
        require((Z**(3*q)-B**(3*q)).gcd(H*R0).degree()==H.degree(),
                'maximal common cyclic factor')
        identity_checked=True
    return dict(t=t,q=q,K=k,E=total,modulus=mod,marks=[a,b],classes=[ar,br],
                zeta=zeta,eta0=eta0,eta1=eta1,entry_residue=entry,stable_new_root=stable,
                stable_old_root=stable_old,true_mod5=poly(f,ee,3,5),
                exact_polynomial_identity_checked=identity_checked)


def main():
    eps=A.balanced(17,27)
    _,us,hb=evolve(161,[2]*17,eps,True)
    require(us[-1]==us[0],'period-17 candidate carry')
    ustar=us[:-1]
    # The broader coprime-period carry statement survives and has the
    # monotone promotion proof recorded in the accompanying mathematical pages.
    broad=[]
    for p,q in ((5,7),(7,5),(7,11),(11,13)):
        first=[int(j==p-1) for j in range(p)]
        second=[int(j==0) for j in range(q)]
        _,ee,f=L.lane(17,27,1,15,first,second)
        _,u=A.stabilize([2*v for v in f],ee)
        broad.append(dict(p=p,q=q,u0=u[0],constant_161=u==ustar*(p*q)))
    f00=[2]*17
    f10=f00.copy();f10[1]=4
    f01=f00.copy();f01[15]=4
    base=lambda x:evolve(x,f00,eps)
    up=lambda x:evolve(x,f10,eps)
    vp=lambda x:evolve(x,f01,eps)
    require(all(base(x)!=x for x in range(116)) and base(116)==116,
            'least background carry')
    ladder=[]
    for x,fun in ((116,up),(121,up),(127,up),(131,vp),(137,up),(143,up),
                  (148,lambda x:up(vp(x))),(155,up)):
        chain=[x,fun(x)]
        while base(chain[-1])!=chain[-1]:
            chain.append(base(chain[-1]))
        ladder.append(chain)
    require([x[-1] for x in ladder]==[121,127,131,137,143,148,155,161],
            'monotone promotion ladder')
    _,_,xbase=A.ALGEBRA.forced_source([1]*17,eps)
    require(min(xbase)>6,'literal source height guard')
    cpoly=A.polynomial([2-v for v in hb],eps)
    oldroot=int(cpoly(-3))
    require(oldroot%5==0 and oldroot%25!=0,'fixed correction has one five at old root')
    results=[construct(t,eps,ustar,hb) for t in (1,2,3)]
    output=dict(ustar=ustar,hbase=hb,broad_carry_test=broad,promotion_ladder=ladder,
                minimum_base=str(min(xbase)),C_minus3=oldroot,
                uniform_shadow_instances=results)
    (OUT/'uniform_shadows.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2),flush=True)

    return output


if __name__=='__main__':
    main()
