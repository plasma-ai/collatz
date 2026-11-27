"""Attempt a new-prime alias in the actual shared-root pencil.

Find a root of the fixed carry correction, enforce its upper-anchor order,
and solve the actual two-mark entry equation in the same residue field.
"""
from pathlib import Path
import sys
import json
from math import gcd, lcm
from flint import nmod_poly, fmpz

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from lane_carries import A, L, evolve, require
from uniform_shadows import constants


def order(x,p):
    out=p-1
    for q,e in fmpz(out).factor():
        for _ in range(e):
            if pow(x,out//int(q),p)==1:out//=int(q)
            else:break
    return out


def residue_at_three(p,ell,marks,eps):
    aa,bb=pow(3,17,p),pow(2,27,p)
    g3=(aa*aa+aa*bb+bb*bb)%p
    gell=(ell*pow(aa,ell-1,p) if aa==bb else
          (pow(aa,ell,p)-pow(bb,ell,p))*pow(aa-bb,-1,p))%p
    pb=int(A.polynomial([1]*17,eps)(3))%p
    T=A.ALGEBRA.prefixes(eps)
    ci=pow(2,T[1],p)*pow(3,15,p)%p
    cj=pow(2,T[15],p)*3%p
    vv=sum(pow(bb,m,p)*pow(aa,ell-1-m,p) for m in marks)%p
    return ((pb*g3+ci*bb*bb)*gell+cj*vv*g3)%p


def main(limit):
    eps=A.balanced(17,27)
    _,us,hb=evolve(161,[2]*17,eps,True)
    correction=A.polynomial([2-v for v in hb],eps)
    checked=0
    roots=0
    found=None
    for prime in range(7,limit+1,2):
        if not fmpz(prime).is_prime() or prime in (17,51):continue
        unit=pow(2,27,prime)*pow(pow(3,17,prime),-1,prime)%prime
        order_u=order(unit,prime)
        s=order_u//gcd(order_u,3)
        if s%2==0 or s%3==0:continue
        checked+=1
        cc=nmod_poly([int(v) for v in correction],prime)
        for factor,_ in cc.factor()[1]:
            if factor.degree()!=1:continue
            x=-int(factor[0])*pow(int(factor[1]),-1,prime)%prime
            if not x:continue
            zeta=x*pow(3,-1,prime)%prime
            d=order(zeta,prime)
            if d<=2 or gcd(d,51*s)!=1:continue
            roots+=1
            # ell=0 mod s, and 51*ell+1=0 mod d.
            ell=s*((-pow(51,-1,d))*pow(s,-1,d)%d)
            period=lcm(s,d)
            while ell%2==0 or ell%3==0:ell+=period
            period=lcm(period,6)
            ratio=unit*pow(zeta,-17,prime)%prime
            rorder=order(ratio,prime)
            while ell<=2*rorder or ell%prime==0:ell+=period
            try:target=constants(x,ell,prime,hb,eps)[0]
            except ValueError:continue
            logs={};v=1
            for j in range(rorder):logs[v]=j;v=v*ratio%prime
            require(v==1 and len(logs)==rorder,'cyclic logarithm table')
            for first,a in logs.items():
                second=(target-first)%prime
                if second not in logs:continue
                b=logs[second]
                if b==a:b+=rorder
                marks=(a,b)
                true=residue_at_three(prime,ell,marks,eps)
                if true==0:continue
                require(pow(unit,3*ell,prime)==1,'denominator prime')
                require(pow(zeta,51*ell+1,prime)==1,'upper anchor root')
                require(int(correction(x))%prime==0,'same-root carry correction')
                require((pow(ratio,a,prime)+pow(ratio,b,prime)-target)%prime==0,
                        'actual entry equation at the shared root')
                eta1=constants(x,ell,prime,hb,eps)[1]
                require(eta1==target,'actual second state has the same equation')
                # When the construction is small enough, replay the entire
                # literal word and its legal least carry, not just formulas.
                full=False
                num=None
                if 51*ell<=1000000:
                    second_lane=[int(j in marks) for j in range(ell)]
                    word,ee,ff=L.lane(17,27,1,15,[0,0,1],second_lane)
                    hh,uu=A.stabilize([2*v for v in ff],ee)
                    require(uu==us[:-1]*(3*ell),'actual least carry')
                    require(L.evaluate(ff,ee,x,prime)==0 and
                            L.evaluate(hh,ee,x,prime)==0,'same root of both full states')
                    num=L.evaluate(ff,ee,3,prime)
                    require(num!=0,'prime absent from the actual numerator')
                    full=True
                found=dict(prime=prime,order_u=order_u,root=x,zeta=zeta,order_zeta=d,
                           ell=ell,K=51*ell,E=81*ell,marks=marks,root_equation=target,
                           root_ratio=ratio,ratio_order=rorder,
                           true_residual_residue=true,true_full_residue=num,
                           full_word_and_legal_carry_replayed=full)
                break
            if found:break
        if found:break
    result=dict(prime_limit=limit,eligible_primes=checked,eligible_roots=roots,shared_shadow=found)
    (OUT/'shared_root_search.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)

    return result


if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 20000)
