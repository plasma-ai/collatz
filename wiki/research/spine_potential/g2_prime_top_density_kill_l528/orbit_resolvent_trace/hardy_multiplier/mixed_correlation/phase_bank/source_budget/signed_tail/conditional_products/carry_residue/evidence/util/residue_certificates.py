"""Exact and interval-certified checks for the signed residue repair.

No diagnostic floating quadrature is used as evidence here. The one integral
certificate is an Arb midpoint sum with an explicit analytic error bound.
"""
from collections import Counter
from fractions import Fraction as F
import importlib.util
import json
from flint import arb, ctx
from carry_checks import HERE, BASE, check, p, complete, full_pd
from conditional_refinements import density, energy
from residue_fibers import fiber


def coarse(Y, q):
    return {z:F(v) for z,v in Y.items() if z[1]%q==0}


def valuation(n, p0):
    n=abs(n)
    check(n>0,'valuation only used on a nonzero displacement')
    v=0
    while n%p0==0:
        v+=1;n//=p0
    return v


def width_level(width, a):
    q=1;k=0
    while q<=width:
        q*=a;k+=1
    return k


def pair_transport(xs,N,a,c):
    good=0;same=0;resets=0;bad=[]
    for h in range(1,N):
        for t in range(N-h):
            x,z=xs[t],xs[t+h]
            d=z-x
            if not d:
                continue
            if d%2:
                image=((a-1)*x+a*d+c)//2 if x%2==0 else (d-(a-1)*x-c)//2
                kind='opposite-parity reset'
                resets+=1
            else:
                image=(a if x%2 else 1)*d//2
                kind='same-parity transport'
                same+=1
            check(image==p.step(z,a,c)-p.step(x,a,c),'exact pair formula applied to the two states')
            next_d=xs[t+h+1]-xs[t+1]
            if next_d!=image:
                bad.append(dict(t=t,h=h,displacement=d,
                                predicted=image,actual=next_d,kind=kind))
                continue
            if d%2==0:
                check(valuation(next_d,2)==valuation(d,2)-1,'dyadic valuation transport')
                check(valuation(next_d,a)==valuation(d,a)+(x%2),'native valuation transport')
            good+=1
    return dict(checked=good,same_parity_attempted=same,resets_attempted=resets,
                failures=len(bad),first_failure=bad[0] if bad else None)


def boundary(xs,N,a,c):
    Q=Counter({(t+1,p.step(xs[t],a,c)):1 for t in range(N)})
    F0=Counter({(t,xs[t]):1 for t in range(N)})
    F0[(N,xs[N])]+=1;F0[(0,xs[0])]-=1
    return {z:v for z,v in Q.items() if v}=={z:v for z,v in F0.items() if v}


def case(label,xs,N,a=3,c=1,full_pd_status=None):
    Y=density(xs,N,a,c)
    q2=coarse(Y,2);qa=coarse(Y,a);q2a=coarse(Y,2*a)
    check(coarse(q2,a)==coarse(qa,2)==q2a,'commuting exact root averages')
    mixed={z:F(v) for z,v in Y.items() if z[1]%2 and z[1]%a}
    v=energy(mixed)
    check(energy(Y)+energy(q2a)-energy(q2)-energy(qa)==v,
          'exact quadratic mixed curvature')
    width=max(abs(d) for h,d in Y)
    L=width_level(width,2);M=width_level(width,a)
    baseline=coarse(Y,2**L)
    check(baseline==coarse(Y,a**M)==coarse(Y,2**L*a**M),
          'all three resolved corners equal the time-only density')
    # The whole mixed ladder assigns each nonzero spatial mode exactly once.
    cells=Counter()
    for (h,d),z in Y.items():
        if d:
            i,j=valuation(d,2),valuation(d,a)
            check(i<L and j<M,'all nonzero modes enter the finite rectangle')
            cells[(i,j)]+=z*z
    check(sum(cells.values())==energy(Y)-energy(baseline),
          'complete valuation-cell energy partition')
    for i,j in list(cells)[:8]:
        q=2**i*a**j
        check(coarse(coarse(Y,2*q),a*q)==coarse(Y,2*a*q),
              'relative conditional operators use lcm, not the product of their moduli')
    if v:
        r=3
        while True:
            lam=F(1,4**r)
            upper=-lam**2*v/2+lam**3*N*N*(energy(Y)+energy(q2a))/3
            lower=-lam**2*v/2-lam**3*N*N*(energy(q2)+energy(qa))/3
            if upper<0:
                break
            r+=1
        certificate=dict(r=r,lower=str(lower),upper=str(upper))
        rr=3
        while True:
            lam=F(1,4**rr)
            wupper=-lam**2*v+lam**3*N*N*(energy(Y)+energy(q2a))
            wlower=-lam**2*v-lam**3*N*N*(energy(q2)+energy(qa))
            if wupper<0:
                break
            rr+=1
        certificate['resolvent']=dict(r=rr,lower=str(wlower),upper=str(wupper))
    else:
        certificate=None
    forcing=[t for t in range(N) if xs[t+1]!=p.step(xs[t],a,c)]
    ys=[p.step(x,a,c) for x in xs[:N]]
    out=dict(label=label,N=N,a=a,c=c,full_pd_status=full_pd_status,
             distinct_successors=len(set(ys))==N,
             forcing_failures=forcing,endpoints=boundary(xs,N,a,c),
             finite_rectangle=[L,M],time_only_modes=len(baseline),
             mixed_fourth_energy=str(v),active_valuation_cells=len(cells),
             weak_intensity_certificate=certificate,
             exact_cell_zero=(q2==dict(Y) or qa==dict(Y)),
             pair_transport=pair_transport(xs,N,a,c))
    if not forcing:
        check(out['endpoints'] and not out['pair_transport']['failures'],
              'original source obeys endpoints and pair transport together')
    print(label,N,'energy',v,'zero',out['exact_cell_zero'],
          'certificate scale',certificate['r'] if certificate else None,flush=True)
    return out


def product_integral():
    ctx.prec=100
    m=4096
    total=arb(0);wtotal=arb(0)
    for j in range(m):
        theta=arb.pi()*(2*j+1)/m
        A=2+2*theta.cos()
        total+=((1+2*A+(1+4*A).sqrt())/2).log()
        wtotal+=1-1/(1+4*A).sqrt()
    J=total/m
    # The integrand has angular Lipschitz constant at most 4.
    error=2*arb.pi()/m
    I=J+arb(5).log()-2*arb(4).log()
    lower=I-error;upper=I+error
    check(lower>arb(3)/100,'certified positive integral for the product control')
    # lambda*d/dlambda of the same exact integrated formula at lambda=1.
    WI=wtotal/m+arb(4)/5-2*(1-arb(1)/3)
    wlower=WI-error;wupper=WI+error
    check(wlower>arb(1)/50,'certified positive resolvent interaction for the control')
    return dict(N=4,lambda_value='1',states=[202,208,206,212],
                actual_successors=[101,104,103,106],first_failed_step='202 -> 208, T(202)=101',
                factorization='u^101 (1+s*u^3)(1+s^2*u^2), up to the harmless time monomial',
                change_of_phase_determinant=-4,midpoints=m,lipschitz=4,
                error=str(error),lower=str(lower),upper=str(upper),
                strict_rational_lower='3/100',
                resolvent_lower=str(wlower),resolvent_upper=str(wupper),
                resolvent_strict_rational_lower='1/50')


def full_pd_positive_fiber():
    xs,starts=p.complete_case(27,80)
    check(72 in starts and 74 in starts,'original complete full-pd cuts')
    ys=[p.step(x) for x in xs[:72]]
    row=fiber(ys,1,3)
    check(row['positive'],'source27 has a positive exact six-root interaction')
    ratio=F(row['interaction_exp6'])
    # log(ratio)>=1-1/ratio; I_fiber=log(ratio)/6.
    lower=(ratio-1)/(6*ratio)
    # Each of four root-averaged logarithms has derivative bounded by
    # sqrt(lambda)*sum of centered monomial exponents. Here sqrt(lambda)=1/8.
    Lt=F(sum(abs((t+1)-36) for t in range(72)),2)
    Lu=F(sum(abs(y-ys[36]) for y in ys),2)
    rs=min(F(1,10),lower/(4*max(F(1),F(Lt))))
    ru=min(F(1,10),lower/(4*max(F(1),F(Lu))))
    # Normalized area >= rs*ru/16, since pi<4.
    mass_lower=lower*rs*ru/32
    row.update(source=27,N=72,full_pd=True,endpoint_exact=boundary(xs,72,3,1),
               fiber_log_lower=str(lower),phase_radius_s=str(rs),phase_radius_u=str(ru),
               positive_part_integral_lower=str(mass_lower))
    wr=fiber(ys,1,4)
    check(wr['resolvent_positive'],'source27 also has a positive resolvent mixed cell')
    w=F(wr['resolvent_interaction'])
    wLs=F(sum(abs((t+1)-36) for t in range(72)),4)
    wLu=F(sum(abs(y-ys[36]) for y in ys),4)
    wRs=min(F(1,10),w/(4*max(F(1),wLs)))
    wRu=min(F(1,10),w/(4*max(F(1),wLu)))
    row['resolvent_counterexample']=dict(r=4,value=str(w),
            phase_radius_s=str(wRs),phase_radius_u=str(wRu),
            positive_part_integral_lower=str(w*wRs*wRu/32))
    return row


def run():
    out=dict(cases=[])
    for label,n,a,c,N in [('source27',27,3,1,72),('power16',16,3,1,32),
                         ('power20_prefix',2**20,3,1,20),
                         ('odd_completion',(4**8-1)//3,3,1,16),
                         ('glide40',2**40-1,3,1,128),
                         ('glide40_odd_head',2**40-1,3,1,32),
                         ('signed5',5,3,-1,32),('signed17',17,3,-1,32),
                         ('quinary13',13,5,1,32),('quinary7',7,5,1,128)]:
        if label=='quinary7':
            xs=p.orbit(n,N+1,a,c);status='finite history; no full-future assertion'
        else:
            xs,starts=p.complete_case(n,N+1,a,c)
            status='complete eventual cycle; cut is '+('full pd' if N in starts else 'not selected as full pd')
        out['cases'].append(case(label,xs,N,a,c,status))
    from lattice_control import tape
    out['cases'].append(case('full_lattice_nonorbit',tape(40),32))
    out['cases'].append(case('quadratic_nonorbit',[4*(t+5)**2+1 for t in range(40)],32))
    spec=importlib.util.spec_from_file_location('formal7p',BASE/'evidence/util/source_mass_controls.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    bits=[];j=0
    while len(bits)<40:
        bits+=mod.stage(j,'L4901_k1')['word'];j+=1
    out['cases'].append(case('formal_L4901_marking',[2-b for b in bits[:40]],32))
    out['product_integral']=product_integral()
    out['full_pd_positive_fiber']=full_pd_positive_fiber()
    return out
