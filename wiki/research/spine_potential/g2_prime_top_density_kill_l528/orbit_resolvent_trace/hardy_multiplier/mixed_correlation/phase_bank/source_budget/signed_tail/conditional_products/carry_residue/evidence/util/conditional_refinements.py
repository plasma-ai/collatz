"""Exact conditional-algebra and coefficient-residue first tests.

There is no numerical quadrature. Positive kernel bounds use certified open
phase boxes with the literal local denominators. All cut/scale generators
are included, not just a selected list of cuts.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd
import json
from carry_checks import *
from conditional_algebra import pair_project, one_project


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def lattice_index(vs):
    D = 0
    for v,w in combinations(vs,2):
        D = gcd(D,abs(det(v,w)))
    return D


def direction(v):
    d = gcd(*v)
    w = tuple(t//d for t in v)
    return w if w > (0,0) else tuple(-t for t in w)


def frac(x):
    return F(str(x))


def project(Y, vectors):
    vectors = sorted(set(tuple(v) for v in vectors))
    if not vectors:
        return {(0,0):F(Y[(0,0)])}, 'constants'
    dirs = {}
    for v in vectors:
        w = direction(v)
        k = next(v[i]//w[i] for i in range(2) if w[i])
        dirs[w] = gcd(dirs.get(w,0),abs(k))
    axes = [tuple(k*t for t in w) for w,k in dirs.items()]
    if len(axes) == 1:
        out = one_project(Y,axes[0])
        kind = 'one cosine'
    elif len(axes) == 2:
        out = pair_project(Y,*axes)
        kind = 'two independent cosines'
    else:
        D = lattice_index(vectors)
        check(D>0,'rank-two lattice')
        out = {z:c for z,c in Y.items() if all(det(v,z)%D==0 for v in vectors)}
        kind = 'lattice projection, index '+str(D)
    return {z:frac(c) for z,c in out.items() if c},kind


def density(xs,N,a,c):
    ys = [p.step(x,a,c) for x in xs[:N]]
    Y = Counter()
    for i,y in enumerate(ys):
        for j,z in enumerate(ys):
            Y[(i-j,y-z)] += 1
    return Y


def energy(f):
    return sum((frac(c)**2 for c in f.values()),F(0))


def box(b,c,r):
    """Local denominators; exact quarter-turn values plus derivative bounds."""
    if b == c:
        return None
    Ls = max(sum(abs(h*z) for (h,d),z in f.items()) for f in (b,c))
    Lu = max(sum(abs(d*z) for (h,d),z in f.items()) for f in (b,c))
    best = None
    lam = F(1,4**r)
    for j in range(4):
        for k in range(4):
            vals = [sum((z*(1,0,-1,0)[(h*j+d*k)%4] for (h,d),z in f.items()),F(0)) for f in (b,c)]
            bv,cv = vals
            check(min(vals)>=0,'nonnegative conditional density at a torsion phase')
            delta = abs(bv-cv)
            if not delta:
                continue
            rs = min(F(1,10),delta/(8*max(1,Ls)))
            ru = min(F(1,10),delta/(8*max(1,Lu)))
            ub,uc = bv+delta/4,cv+delta/4
            lower = lam**2*delta**2*rs*ru/(64*(1+lam*ub)**2*(1+lam*uc))
            row = dict(s_quarter=j,u_quarter=k,old=str(bv),new=str(cv),
                       radius_s=str(rs),radius_u=str(ru),kernel_lower=str(lower),r=r)
            if best is None or lower>F(best['kernel_lower']):
                best=row
    return best


def certificate(Y,old,new,r0=3):
    check(old[(0,0)] == new[(0,0)] == Y[(0,0)],'same full successor mass')
    diff = {z:new.get(z,0)-old.get(z,0) for z in new.keys()|old.keys()}
    variance = energy(diff)
    check(energy(new)-energy(old)==variance,'nested projection orthogonality')
    check(sum(F(Y.get(z,0))*v for z,v in new.items())==energy(new),'full source conditional projection orthogonality')
    return dict(exact_zero=(variance==0),variance=str(variance),
                all_scale_gain_upper=str(F(16,15*16**r0)*variance),
                local_kernel_box=box(old,new,r0))


def case(label,n,a,c,N,xs=None,starts=None):
    if xs is None:
        if label.startswith('quinary7'):
            xs=p.orbit(n,N+4,a,c)
            ds=[depth(x) for x in xs]
            starts=[i for i in range(len(xs)) if ds[i]<=2 and all(ds[j]<=ds[i]+2*(j-i)//3 for j in range(i,len(xs)))]
        else:
            xs,starts=p.complete_case(n,N+4,a,c)
    rows,vs,groups=all_cut_bank(xs,starts,N,3)
    # A residual grouped row is harmless only after checking that the retained
    # pure-phase algebra already measures it. Do not identify support rank
    # with measurability.
    check(all(project(f,vs)[0] == {z:frac(v) for z,v in f.items()} for f in rows),
          'every original grouped row is measurable in the displayed pure phases')
    Y=density(xs,N,a,c)
    old,kind=project(Y,vs)
    augmented,akind=project(Y,vs+[(0,a)])
    unit_augmented,unit_kind=project(Y,vs+[(0,1)])
    coeff={z:F(v) for z,v in Y.items() if z[1]%a==0}
    # Full successor forcing is evaluated even for the non-orbit controls.
    bad=[t for t in range(N) if p.step(xs[t],a,c)!=xs[t+1]]
    row=dict(label=label,N=N,r0=3,a=a,c=c,n=str(n),native_kind=kind,
             native_lattice_index=lattice_index(vs),augmentation_kind=akind,
             pure_modes=vs,forcing_failures=bad,
             harmonic=certificate(Y,old,augmented),
             including_level_zero=certificate(Y,old,unit_augmented),
             level_zero_kind=unit_kind,
             coefficient_residue=certificate(Y,{(0,0):F(N)},coeff),
             native_density_terms=len(old),full_density_terms=len(Y))
    print(label,N,'harmonic zero',row['harmonic']['exact_zero'],
          'coefficient variance',row['coefficient_residue']['variance'],flush=True)
    return row


def signed_window():
    xs,starts=p.complete_case(27,80)
    YA=density(xs,72,3,1); YB=density(xs,74,3,1)
    ba,va,_=all_cut_bank(xs,starts,72,3)
    bb,vb,_=all_cut_bank(xs,starts,74,3)
    a,ka=project(YA,va); b,kb=project(YB,va); c,kc=project(YB,vb)
    check(a == {z:F(v) for z,v in YA.items() if z[1]%3==0},'old density is exact cube-rotation average')
    check(b == {z:F(v) for z,v in YB.items() if z[1]%3==0},'old algebra applied to new full density')
    check(c == dict(YB),'new full density is original measurable')
    # A certified counterexample to local all-degree non-increase at r=7.
    # f(z)>=z-z^2 and f(z)<=z, pointwise for z>=0.
    r=7; lam=F(1,4**r)
    increase_lower=lam*2-lam**2*energy(c)
    check(increase_lower>0,'all-degree local non-increase is false within J=8')
    # Check full outgoing/source endpoints explicitly, in coefficient form.
    for N in (72,74):
        Q=Counter({(t+1,xs[t+1]):1 for t in range(N)})
        shifted=Counter({(t,xs[t]):1 for t in range(N)})
        shifted[(N,xs[N])]+=1
        shifted[(0,xs[0])]-=1
        check({z:v for z,v in Q.items() if v}=={z:v for z,v in shifted.items() if v},'both endpoints retained')
    return dict(source=27,A=72,B=74,A_full_pd=72 in starts,B_full_pd=74 in starts,
                source_sigma_A=str(27+actual_corrector(xs,0,72,3)),
                source_sigma_B=str(27+actual_corrector(xs,0,74,3)),
                old_kind=ka,new_kind=kc,refinement=certificate(YB,b,c),
                fourth_moment_B=str(energy(c)),r=r,J=8,
                signed_increase_lower=str(increase_lower),
                signed_increase_upper=str(lam*2+lam**2*energy(a)))


def run():
    out={'cases':[]}
    cases=[('source1',1,3,1,16),('source16',16,3,1,32),
           *[('source27',27,3,1,N) for N in (64,66,67,68,69,70,71,72,73,74,80)],
           ('power',2**20,3,1,20),('odd_completion',(4**8-1)//3,3,1,16),
           ('glide40',2**40-1,3,1,128),('glide853',2081751768559,3,1,166),
           ('signed5',5,3,-1,32),('signed17',17,3,-1,32),
           ('quinary13',13,5,1,32),('quinary7',7,5,1,128)]
    for args in cases:
        out['cases'].append(case(*args))
    from lattice_control import tape,starts as tape_starts
    xs=tape(40)
    out['cases'].append(case('full_lattice_nonorbit',1,3,1,32,xs,tape_starts(xs)))
    xs=[4*(t+5)**2+1 for t in range(40)]
    out['cases'].append(case('quadratic_nonorbit',101,3,1,32,xs,list(range(40))))
    spec=importlib.util.spec_from_file_location('formal7',BASE/'evidence/util/source_mass_controls.py')
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    bits=[];j=0
    while len(bits)<40:
        bits+=mod.stage(j,'L4901_k1')['word'];j+=1
    xs=[2-b for b in bits[:40]]
    starts=[t for t in range(len(xs)-1) if xs[t]==1 or xs[t+1]==2]
    out['cases'].append(case('formal_L4901_marking',xs[0],3,1,32,xs,starts))
    out['signed_window']=signed_window()
    return out
