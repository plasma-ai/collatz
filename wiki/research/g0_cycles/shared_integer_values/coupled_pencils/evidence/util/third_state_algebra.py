"""Exact next carry and fixed elimination of the second binary lane."""
from pathlib import Path
import sys
import json
from itertools import product
from math import gcd, isqrt, prod
from flint import fmpz_poly, fmpz, nmod_poly

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(HERE))
from lane_carries import A,L,evolve,require


def prime_certificate(n, records):
    if n in records:return
    if n<10000:
        require(n>=2 and all(n%d for d in range(2,isqrt(n)+1)), 'trial prime')
        records[n]=dict(method='trial division')
        return
    factors=[(int(p),int(v)) for p,v in fmpz(n-1).factor()]
    require(prod(p**v for p,v in factors)==n-1,'Lucas factorization')
    for p,_ in factors:prime_certificate(p,records)
    base=next(a for a in range(2,1000) if pow(a,n-1,n)==1 and
              all(gcd(pow(a,(n-1)//p,n)-1,n)==1 for p,_ in factors))
    records[n]=dict(method='Lucas',base=base,factors=factors)


def main():
    eps=A.balanced(17,27)
    _,_,hb=evolve(161,[2]*17,eps,True)
    maps={}
    forcings={}
    for a,b in product((0,1),repeat=2):
        ff=[2*v for v in hb];ff[1]+=4*a;ff[15]+=4*b
        forcings[a,b]=ff
        maps[a,b]=lambda u,ff=ff:evolve(u,ff,eps)
    base=maps[0,0]
    require(all(base(u)!=u for u in range(235)) and base(235)==235,
            'least background carry at the third state')
    choices=[('U',maps[1,0]),('V',maps[0,1]),
             ('VU',lambda u:maps[1,0](maps[0,1](u)))]
    state=235
    ladder=[]
    while state<298:
        moves=[]
        for name,fun in choices:
            chain=[state,fun(state)]
            for _ in range(1000):
                if base(chain[-1])==chain[-1]:break
                chain.append(base(chain[-1]))
            require(base(chain[-1])==chain[-1],'background relaxation terminates')
            if chain[-1]>state:moves.append((chain[-1],name,chain))
        require(bool(moves),'promotion past every persistent background state')
        target,name,chain=max(moves)
        require(target<=298,'candidate carry bounds the promotion')
        ladder.append(dict(event=name,chain=chain))
        state=target
    traces={}
    for a,b,c in product((0,1),repeat=3):
        end,uu,hh=evolve(298+c,forcings[a,b],eps,True)
        require(end==298+b,'two-state boundary update')
        traces[a,b,c]=hh
    b2=traces[0,0,0]
    du=[a-b for a,b in zip(traces[1,0,0],b2)]
    dv=[a-b for a,b in zip(traces[0,1,0],b2)]
    prev=[a-b for a,b in zip(traces[0,0,1],b2)]
    for (a,b,c),hh in traces.items():
        require(hh==[v+a*u+b*w+c*z for v,u,w,z in zip(b2,du,dv,prev)],
                'all Boolean mixed coefficients vanish exactly')
    require(dv==[0]*16+[1] and prev==[3]+[0]*16,'two local second-lane responses')
    X=fmpz_poly([0,1]);Z=X**17;B=2**27
    T=A.ALGEBRA.prefixes(eps)
    P=A.polynomial([1]*17,eps)
    P2=A.polynomial(b2,eps)
    U2=A.polynomial(du,eps)
    ci=2**T[1]*X**15
    cj0=2**T[15]
    c16=2**T[16]
    G3=Z**2+B*Z+B*B
    C=A.polynomial([2-v for v in hb],eps)
    E=(cj0*X*X*P2-(c16*X+3*B)*P)*G3
    E+=(cj0*X*X*U2-(c16*X+3*B)*ci)*B*B
    common=C.gcd(E)
    variants=[]
    certificates={}
    from shared_root_search import order
    for last_mark in (0,1):
        ee=E+3*cj0*X*(Z-B)*G3*last_mark
        resultant=int(C.resultant(ee))
        core=A.core(resultant)
        require(core>0,'nonzero fixed elimination resultant')
        factors=[(int(p),int(v)) for p,v in fmpz(core).factor()]
        require(prod(p**v for p,v in factors)==core,'complete exceptional-prime factorization')
        finite=[]
        for p,exp in factors:
            prime_certificate(p,certificates)
            unit=pow(2,27,p)*pow(pow(3,17,p),-1,p)%p
            oo=order(unit,p)
            reduced=oo//gcd(oo,3)
            possible=reduced%2==1 and reduced%3!=0
            row=dict(prime=p,valuation=exp,order_u=oo,
                     possible_odd_coprime_three_period=possible)
            if possible:
                cp=nmod_poly([int(v) for v in C],p)
                ep=nmod_poly([int(v) for v in ee],p)
                common_mod=cp.gcd(ep)
                require(common_mod.degree()==1,'only one exceptional correction root')
                root=-int(common_mod[0])*pow(int(common_mod[1]),-1,p)%p
                zeta=root*pow(3,-1,p)%p
                zorder=order(zeta,p)
                require(zorder==1 or gcd(zorder,51*reduced)>1,
                        'only true root or order-incompatible root survives')
                row.update(common=[int(v) for v in common_mod],root=root,
                           order_root_over_three=zorder,
                           obstruction=('true root only' if zorder==1 else
                                        'order shares a factor with 51*reduced base order'))
            finite.append(row)
        variants.append(dict(last_mark=last_mark,E_degree=ee.degree(),
                             resultant_core=core,resultant_factors=finite))
    full=[]
    for ell,marks in [(5,(0,3)),(5,(0,4)),(17,(6,13)),(17,(2,16)),(65,(16,19))]:
        vv=[int(j in marks) for j in range(ell)]
        word,ee,ff=L.lane(17,27,1,15,[0,0,1],vv)
        h1,_=A.stabilize([2*v for v in ff],ee)
        h2,odometer=A.stabilize([2*v for v in h1],ee)
        require([odometer[17*j] for j in range(3*ell)]==
                [298+vv[(j-1)%ell] for j in range(3*ell)],'exact least boundary carry')
        target=[]
        for j in range(3*ell):
            a=int(j%3==2);b=vv[j%ell];c=vv[(j-1)%ell]
            target.extend([v+a*u+b*w+c*z for v,u,w,z in zip(b2,du,dv,prev)])
        require(h2==target,'whole-word third-state formula')
        Gq=sum((B**j*Z**(ell-1-j) for j in range(ell)),fmpz_poly())
        Vq=sum((B**j*Z**(ell-1-j) for j in marks),fmpz_poly())
        Vprev=sum((B**j*Z**(ell-1-j) for j in range(ell) if vv[(j-1)%ell]),fmpz_poly())
        H,rem=divmod((Z**(3*ell)-B**(3*ell))*(Z-B),
                     (Z**3-B**3)*(Z**ell-B**ell))
        require(rem==0,'cyclic common factor')
        R0=(P*G3+ci*B*B)*Gq+cj0*X*Vq*G3
        R2=(P2*G3+U2*B*B)*Gq+(c16*Vq+3*X**16*Vprev)*G3
        require(A.polynomial(h2,ee)==H*R2,'third residual factorization')
        elast=E+3*cj0*X*(Z-B)*G3*vv[-1]
        require(cj0*X*X*R2-(c16*X+3*B)*R0==elast*Gq,
                'fixed elimination identity, including the closing last mark')
        full.append(dict(ell=ell,marks=marks,K=len(word)))
    result=dict(promotion_ladder=ladder,base=b2,U_response=du,V_response=dv,
                previous_V_response=prev,E_degree=E.degree(),
                E=[int(v) for v in E],common_degree=common.degree(),
                variants=variants,prime_certificates=certificates,full_word_checks=full)
    (OUT/'third_state_probe_formula.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)

    return result


if __name__=='__main__':
    main()
