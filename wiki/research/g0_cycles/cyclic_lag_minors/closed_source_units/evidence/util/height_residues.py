"""Source-conditioned tests of the best-upper and height-defect repairs."""

from paths import OUTPUT, REPOSITORY, require
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from records import data, ray, bezout, tree
from sources import SOURCES, best_upper

OUT = OUTPUT


def check_order(w,mu=3,c=1):
    w,D,S,xs,B=data(w,mu,c)
    K,A=len(w),sum(w)
    ok,_=best_upper(A,K,mu)
    if not ok or D<=0 or min(xs)<=0:
        return None
    require((all(2**B[t]<mu**t for t in range(1,K))), 'height_residues: all((2 ** B[t] < mu ** t for t in range(1, K)))')
    count=0
    for i in range(K):
        for j in range(i+1,K):
            delta=(2**(B[j]-B[i])>mu**(j-i))
            require((delta==(xs[j]<xs[i])), 'height_residues: delta == (xs[j] < xs[i])')
            count+=1
    t=tree(w,mu,c)
    require((not t['up_edges']), "height_residues: not t['up_edges']")
    return {'pair_checks':count,'no_up_edges':True}


def modular_peel(w,p=929):
    w,D,S,xs,B=data(w)
    K,A=len(w),sum(w)
    require((D%p==0 and S%p!=0), 'height_residues: D % p == 0 and S % p != 0')
    # Lower selected individual prefix heights by one. Validity follows
    # from e_(t-1)>=2; neighboring moves do not threaten positivity.
    candidates=[t for t in range(1,K) if w[t-1]>=2]
    target=S%p
    best={0:()}
    for t in candidates:
        removed=pow(3,K-1-t,p)*pow(2,B[t]-1,p)%p
        updates={}
        for residue,moves in best.items():
            new=(residue+removed)%p
            trial=moves+(t,)
            previous=updates.get(new,best.get(new))
            if previous is None or len(trial)<len(previous):
                updates[new]=trial
        best.update(updates)
    moves=best[target]
    bb=[b-(t in moves) for t,b in enumerate(B)]
    ww=[bb[t+1]-bb[t] for t in range(K)]
    require((all(e>=1 for e in ww)), 'height_residues: all((e >= 1 for e in ww))')
    require((sum(ww)==A), 'height_residues: sum(ww) == A')
    _,DD,SS,xx,BB=data(ww)
    require((DD==D and SS%p==0), 'height_residues: DD == D and SS % p == 0')
    require((all(2**BB[t]<3**t for t in range(1,K))), 'height_residues: all((2 ** BB[t] < 3 ** t for t in range(1, K)))')
    _,u,v=bezout(K,A)
    gam=pow(2,u,p)*pow(3,v,p)%p
    order=1
    z=gam
    while z!=1:
        z=z*gam%p
        order+=1
    hs=[K*BB[t]-A*t for t in range(K)]
    require((sum(pow(gam,h,p) for h in hs)%p==0), 'height_residues: sum((pow(gam, h, p) for h in hs)) % p == 0')
    rr=ray(ww)
    return {'prime':p,'gamma_mod_prime':gam,'order_mod_prime':order,
            'changed_prefixes':moves,'edits':len(moves),'word':ww,'minimum':str(xx[0]),
            'gcd_D_S':gcd(D,SS),'q':xx[0].denominator,
            'height_support_mod_order':len({h%order for h in hs}),
            'heights_distinct_mod_K':len({h%K for h in hs}),
            'sum_mod_prime':0,'sum_mod_D':rr['sum_mod_D']}


def height_profile(w):
    w,D,S,xs,B=data(w)
    K,A=len(w),sum(w)
    require((gcd(K,A)==1), 'height_residues: gcd(K, A) == 1')
    hs=[K*B[t]-A*t for t in range(K)]
    # On a best-upper minimum rotation all h_t are <=0.
    require((max(hs)==0), 'height_residues: max(hs) == 0')
    depths=[(-h)//K for h in hs]
    H=max(depths)
    _,u,v=bezout(K,A)
    gam=pow(2,u,D)*pow(3,v,D)%D
    base=sum(pow(gam,-r,D) for r in range(K))%D
    require((gcd(base,D)==1), 'height_residues: gcd(base, D) == 1')
    require((base==gam*pow(2*(gam-1),-1,D)%D), 'height_residues: base == gam * pow(2 * (gam - 1), -1, D) % D')
    # Exact normalized defect identity C F = 1 - W, all denominators are 2-units.
    C=2*(gam-1)*pow(gam,-1,D)%D
    defect=0
    for h,n in zip(hs,depths):
        r=(-h)%K
        defect+=pow(gam,-r,D)*(1-pow(2,-n,D))
    W=C*defect%D
    total=sum(pow(gam,h,D) for h in hs)%D
    require((C*total%D==(1-W)%D), 'height_residues: C * total % D == (1 - W) % D')
    return {'maximum_depth':H,'sum_depths':sum(depths),'depth_zero':depths.count(0),
            'baseline_unit':base,'normalized_defect':W,'one_minus_defect':(1-W)%D,
            'dyadic_clearing':H}


def rung_pairs(w,c):
    w,D,S,xs,B=data(w,3,c)
    K=len(w)
    rn=rd=1
    s=0
    r=[]
    for t in range(1,K+1):
        s=3*s+2**B[t-1]
        if 2**B[t]*rd>rn*3**t:
            rn,rd=2**B[t],3**t
            d=2**B[t]-3**t
            kap=(xs[t%K]-xs[0])/2
            require((kap.denominator==1), 'height_residues: kap.denominator == 1')
            rho=c*s*pow(2**(B[t]+1),-1,d)%d
            require((int(kap)%d==rho), 'height_residues: int(kap) % d == rho')
            r.append((t,B[t],d,s,int(kap)))
    pairs=[]
    for i,a in enumerate(r):
        for b in r[i+1:]:
            t,Bt,dt,st,kt=a
            u,Bu,du,su,ku=b
            E=Bt*u-Bu*t
            g=gcd(dt,du)
            if E:
                require(((2**abs(E)-1)%g==0 and (3**abs(E)-1)%g==0), 'height_residues: (2 ** abs(E) - 1) % g == 0 and (3 ** abs(E) - 1) % g == 0')
            require((du*(c*st-2**(Bt+1)*kt)==dt*(c*su-2**(Bu+1)*ku)), 'height_residues: du * (c * st - 2 ** (Bt + 1) * kt) == dt * (c * su - 2 ** (Bu + 1) * ku)')
            pairs.append({'t':t,'u':u,'determinant':E,'gcd':g,'charges':[kt,ku]})
    return {'rungs':r,'pairs':pairs}


def small_orders():
    from sympy import factorint, n_order
    D=2**65-3**41
    _,u,v=bezout(41,65)
    gam=pow(2,u,D)*pow(3,v,D)%D
    fac=factorint(D)
    order=int(n_order(gam,D))
    require((pow(gam,order,D)==1), 'height_residues: pow(gam, order, D) == 1')
    for p in factorint(order):
        require((pow(gam,order//int(p),D)!=1), 'height_residues: pow(gam, order // int(p), D) != 1')
    return {'D':D,'factors':{str(k):int(v) for k,v in fac.items()},'order':order,
            'order_factors':{str(k):int(v) for k,v in factorint(order).items()}}


def main():
    checks={}
    for name,w,mu,c in SOURCES:
        if c>0:
            checks[name]=check_order(w,mu,c)
    print('order checks',checks,flush=True)
    out={'order_checks':checks,'r2_domain_counterexample':{
        'word':[1,1,2,4,3],'c':19,'m':5,'t':4,'N':'219/256',
        'one_minus_cN_over_3m':'-107/1280'}}
    require((1-F(19,15)*F(219,256)==F(-107,1280)), 'height_residues: 1 - F(19, 15) * F(219, 256) == F(-107, 1280)')
    for name,w,mu,c in SOURCES:
        if name.endswith('306'):
            out[name]={'profile':height_profile(w)}
            print(name,'profile',out[name]['profile'],flush=True)
    original=next(w for name,w,mu,c in SOURCES if name=='original 306')
    out['modular_cancellation']=modular_peel(original)
    print('modular cancellation',{k:v for k,v in out['modular_cancellation'].items() if k!='word'},flush=True)
    out['rung_pairs']={name:rung_pairs(w,c) for name,w,mu,c in SOURCES if name.startswith('interior ')}
    out['order65']=small_orders()
    # Native multiplier-five: the complete-height-residue property and a
    # ballot path coexist with genuine unit integral vanishing.
    w,D,S,xs,B=data([1,3,3],5,1)
    _,u,v=bezout(3,7)
    gam=pow(2,u,D)*pow(5,v,D)%D
    hs=[3*B[t]-7*t for t in range(3)]
    require((D==3 and xs[0]==17 and sum(pow(gam,h,D) for h in hs)%D==0), 'height_residues: D == 3 and xs[0] == 17 and (sum((pow(gam, h, D) for h in hs)) % D == 0)')
    out['native_five_ray']={'word':w,'D':D,'gamma':gam,'heights':hs,'labels':list(map(str,xs)),
                           'height_sum_mod_D':0}
    (OUT/'height_residues.json').write_text(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
