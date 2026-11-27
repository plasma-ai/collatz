"""Adversarial prime construction against the fixed-correction/period bound.

Search is over small primes; the final compact word is checked through its
proved residual formulas, not by constructing a gigantic dense resultant.
"""
from pathlib import Path
import sys
import json
from math import gcd

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from uniform_shadows import A,L,evolve,constants,require


def prime(p):
    return p>=2 and all(p%d for d in range(2,int(p**0.5)+1))


def main():
    eps=A.balanced(17,27)
    _,_,hb=evolve(161,[2]*17,eps,True)
    C=A.polynomial([2-v for v in hb],eps)
    constant=abs(int(C(3))*int(C(-3)))
    found=None
    tested=0
    for p in range(5,10001,4):
        if not prime(p) or constant%p==0 or p in (7,13):
            continue
        unit=pow(2,27,p)*pow(pow(3,17,p),-1,p)%p
        logs={1:0};x=unit;s=1
        while x!=1:
            logs[x]=s
            x=x*unit%p;s+=1
        if s%2==0 or s%3==0 or s==1:
            continue
        zeta=next(z for z in range(1,p) if (z*z+1)%p==0)
        period=s*p
        mult=13 if period%4==1 else 7
        ell=mult*period
        eta0=constants(-3,ell,p,hb,eps)[0]
        eta1=constants(3*zeta,ell,p,hb,eps)[1]
        tested+=1
        for ar in (0,2):
            for br in (1,3):
                ka,kb=pow(zeta,-ar,p),pow(zeta,-br,p)
                U=(eta1+kb*eta0)*pow(ka+kb,-1,p)%p
                V=(U-eta0)%p
                if U not in logs or V not in logs:
                    continue
                mod=p*p
                up=pow(2,27,mod)*pow(pow(3,17,mod),-1,mod)%mod
                liftunit=pow(up,s,mod)
                if liftunit==1:
                    continue
                zi=(zeta+p*(-((zeta*zeta+1)//p)*pow(2*zeta,-1,p)%p))%mod
                require((zi*zi+1)%mod==0,'lifted fourth root')
                eta0=constants(-3,ell,mod,hb,eps)[0]
                eta1=constants(3*zi,ell,mod,hb,eps)[1]
                ka,kb=pow(zi,-ar,mod),pow(zi,-br,mod)
                UU=(eta1+kb*eta0)*pow(ka+kb,-1,mod)%mod
                VV=(UU-eta0)%mod
                aa=[]
                for target,a0,rr in ((UU,logs[U],ar),(VV,logs[V],br)):
                    ratio=target*pow(pow(up,a0,mod),-1,mod)%mod
                    require(ratio%p==1,'logarithm principal-unit coset')
                    digit=((ratio-1)//p)*pow((liftunit-1)//p,-1,p)%p
                    a=a0+s*digit
                    a+=period*(((rr-a)*pow(period,-1,4))%4)
                    require(0<=a<4*period<ell and pow(up,a,mod)==target,'lifted mark and CRT')
                    aa.append(a)
                a,b=aa
                require((pow(-up,a,mod)+pow(-up,b,mod)-eta0)%mod==0,'entry root condition')
                r=up*pow(zi,-1,mod)%mod
                require((pow(r,a,mod)+pow(r,b,mod)-eta1)%mod==0,'second root condition')
                k=51*ell;E=81*ell
                require((pow(2,E,mod)-pow(3,k,mod))%mod==0,'denominator p-square')
                require((pow(2,E,p**3)-pow(3,k,p**3))%(p**3)!=0,'denominator exact p-square')
                require((U+V)%p!=0,'true numerator is a p-unit')
                require((ell*constant)%p==0 and (ell*constant)%mod!=0,'proposed bound misses a p')
                for xx in (-3,3*zi):
                    require((pow(xx,k+1,mod)-3*pow(2,E,mod))%mod==0,'upper anchor root')
                # The residue-level construction is much smaller and is
                # checked on the actual full lane word and least carry.
                small_mult=13 if s%4==1 else 7
                ell0=small_mult*s
                marks0=[]
                for a0,rr in ((logs[U],ar),(logs[V],br)):
                    marks0.append(a0+s*(((rr-a0)*pow(s,-1,4))%4))
                second=[int(j in marks0) for j in range(ell0)]
                ww,ee,ff=L.lane(17,27,1,15,[0,0,1],second)
                hh,uu=A.stabilize([2*v for v in ff],ee)
                _,ustar,_=evolve(161,[2]*17,eps,True)
                require(uu==ustar[:-1]*(3*ell0),'small witness actual least carry')
                require(L.evaluate(ff,ee,-3,p)==0 and L.evaluate(hh,ee,3*zeta,p)==0,
                        'small witness full-polynomial shadow values')
                require(L.evaluate(ff,ee,3,p)!=0,'small witness true numerator is a unit')
                require((pow(2,sum(ww),p)-pow(3,len(ww),p))%p==0,'small denominator contains p')
                require((pow(2,sum(ww),p*p)-pow(3,len(ww),p*p))%(p*p)!=0,
                        'small denominator has exactly one p')
                for xx in (-3,3*zeta):
                    require((pow(xx,len(ww)+1,p)-3*pow(2,sum(ww),p))%p==0,
                            'small witness upper anchor root')
                require((3*pow(-3,len(ww)-1,p)-pow(2,sum(ww),p))%p==0,
                        'small witness lower anchor root')
                require((ell0*constant)%p!=0,'small witness refutes even prime support')
                small=dict(ell=ell0,K=len(ww),E=sum(ww),marks=marks0,zeta=zeta,
                           modulus=p,true_numerator_residue=L.evaluate(ff,ee,3,p),
                           full_word_and_stabilization_checked=True)
                found=dict(p=p,order=s,ell=ell,K=k,E=E,marks=aa,classes=[ar,br],
                           zeta=zi,modulus=mod,eta0=eta0,eta1=eta1,
                           principal_unit_generator=up,base_targets=[U,V],
                           numerator_unit_witness=(U+V)%p,
                           constant=constant,missing_factor=p,small_witness=small,
                           reason='p^2 divides both D-parts, p does not divide g or C(3)C(-3), v_p(ell)=1')
                break
            if found:break
        if found:break
    result=dict(eligible_primes_tested=tested,refutation=found)
    (OUT/'distinct_root_search.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)

    return result


if __name__=='__main__':
    main()
