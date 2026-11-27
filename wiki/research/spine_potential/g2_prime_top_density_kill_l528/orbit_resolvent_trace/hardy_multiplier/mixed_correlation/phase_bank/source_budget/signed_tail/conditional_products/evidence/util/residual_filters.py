"""Exact nonuniform-direction and joint residual first tests."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import importlib.util
import json
import sys

from conditional_paths import BASE
import scale_dissipation as p
from products import product_centered
from flint import fmpq, fmpq_mat, ctx
from phase_orbits import complete, full_pd
from grouped_filters import inner_form
ctx.threads=1


def check(ok,msg):
    if not ok:
        raise RuntimeError(msg)


def packet_checks():
    cases=[('cycle',1,3,1,128),('source27',27,3,1,128),
           ('power',2**64,3,1,128),('odd_completion',(4**32-1)//3,3,1,128),
           ('glide',2081751768559,3,1,853),('signed5',5,3,-1,128),
           ('signed17',17,3,-1,128),('quinary13',13,5,1,128)]
    result=[]
    for label,n,a,c,N in cases:
        xs=p.orbit(n,N+1,a,c)
        ys=xs[1:]
        directions={(1,1),(1,-1),(2,1),(15,486)}
        # Include actual return directions, regardless of shallow eligibility.
        for h in (1,2,3,8,16):
            if h>=N: continue
            counts=Counter(ys[t+h]-ys[t] for t in range(N-h))
            directions.update((h,d) for d,count in counts.most_common(3) if d)
        rows=[]
        for h,d in sorted(directions):
            labels=[h*y-d*t for t,y in enumerate(ys)]
            K=len(set(labels))
            pairs=list(zip(labels,labels[1:]))
            check(len(set(pairs))==N-1,'ordered line-label pairs are injective')
            check(K*K>=N-1,'nonuniform direction packet bound')
            rows.append(dict(h=h,delta=d,real_line_packets=K))
        result.append(dict(label=label,N=N,tests=rows))
    # A formal affine tape is a decisive negative control for exact forcing.
    ys=list(range(100,228))
    labels=[y-t for t,y in enumerate(ys)]
    check(len(set(labels))==1 and len(ys)-1>1,'affine non-orbit violates packet conclusion')
    return dict(actual=result,affine_nonorbit=dict(N=128,h=1,delta=1,K=1,first_failure=[100,101,50]))


def native_bank(xs,starts,N,r):
    native=[[{(0,0):1}] for _ in range(r+1)]
    for cut in sorted({4,min(16,N),N}):
        if cut>N: continue
        closed=[{(0,0):1}]
        for scale in range(r+1):
            ff,_,_=p.current_features(xs[:cut],starts,scale)
            native[scale]=p.independent_extension(native[scale],ff)
            closed=p.independent_extension(closed,native[scale][1:])
    return closed


def residual_case(label,n,a,c,N,r,xs=None,starts=None,actual=True):
    if xs is None:
        xs,starts=p.complete_case(n,N+1,a,c)
    base=native_bank(xs,starts,N,r)
    check(len(base)<=24,'finite residual first test stays within its declared dimension')
    quadratic=[]
    for i in range(1,len(base)):
        for j in range(i,len(base)):
            f,_=product_centered(base[i],base[j])
            if f: quadratic.append(f)
    bank=p.independent_extension(base,quadratic)
    ys=[p.step(x,a,c) for x in xs[:N]]
    failures=[t for t in range(N) if ys[t]!=xs[t+1]]
    if actual: check(not failures,'same-source full successor')
    # All correlations, including four original parity pieces and endpoints.
    ac=p.parity_counts(xs[:N],ys,N-1)
    lam=fmpq(1,4**r)
    G=p.matrix(bank,ac,lam)
    q,w=p.solve(G)
    # One simultaneous residual direction from multiplication by each original
    # mean-zero generator. These are cubic, not independent replacement phases.
    qpoly={}
    for j,f in enumerate(bank):
        for v,cj in f.items(): qpoly[v]=qpoly.get(v,fmpq(0))+q[j,0]*cj
    qpoly={v:cj for v,cj in qpoly.items() if cj}
    candidates=[]
    for i in range(1,len(base)):
        f,_=product_centered(qpoly,base[i])
        if not f: continue
        ell=inner_form(f,qpoly,ac,lam)
        # f has mean zero; the residual is -ell. A scalar line search is an
        # explicit trial, so its gain needs no matrix-independent conjecture.
        norm=inner_form(f,f,ac,lam)
        if norm==0: continue
        gain=ell*ell/norm
        candidates.append(dict(generator=i,residual=str(ell),norm=str(norm),
                               gain=str(gain),cost_after=str(w-gain)))
    positive=[z for z in candidates if fmpq(z['gain'])>0]
    best=max(candidates,key=lambda z:fmpq(z['gain']),default=None)
    if best is not None:
        check(0<=fmpq(best['cost_after'])<=w,'exact cubic residual trial gain')
        f,_=product_centered(qpoly,base[best['generator']])
        alpha=fmpq(best['residual'])/fmpq(best['norm'])
        trial=qpoly.copy()
        for v,cj in f.items(): trial[v]=trial.get(v,fmpq(0))-alpha*cj
        trial={v:cj for v,cj in trial.items() if cj}
        # Independent direct coefficient convolution, retaining time and spatial
        # phases as well as every finite-successor row.
        conv={}
        for t,y in enumerate(ys,1):
            for (h,d),cj in trial.items():
                v=(t+h,y+d)
                conv[v]=conv.get(v,fmpq(0))+cj
        direct=1-2*trial.get((0,0),fmpq(0))+sum((cj*cj for cj in trial.values()),fmpq(0))
        direct+=lam*sum((cj*cj for cj in conv.values()),fmpq(0))
        check(direct==fmpq(best['cost_after']),'independent coefficient convolution certifies the gain')
    return dict(label=label,n=str(n),a=a,c=c,N=N,r=r,base_dimension=len(base),
                quadratic_dimension=len(bank),quadratic_cost=str(w),
                positive_cubic_directions=len(positive),tested_directions=len(candidates),
                best=best,forcing_failures=failures)


def run():
    result={'packet_checks':packet_checks(),'residual_cases':[]}
    print('packet checks passed',flush=True)
    cases=[('cycle',1,3,1,16,2),('source27_rank1',27,3,1,64,4),
           ('source27_joint',27,3,1,80,3),('power',2**16,3,1,32,2),
           ('odd_completion',(4**8-1)//3,3,1,32,2),
           ('signed5',5,3,-1,16,2),('quinary13',13,5,1,10,2),
           ('glide853',2081751768559,3,1,853,4)]
    for row in cases:
        print('starting '+row[0],flush=True)
        z=residual_case(*row)
        result['residual_cases'].append(z)
        print(row[0]+': '+str(z['positive_cubic_directions'])+' positive residual directions',flush=True)
    xs=[4*(t+5)**2+1 for t in range(66)]
    result['residual_cases'].append(residual_case('quadratic_nonorbit',101,3,1,64,3,
                                                xs,list(range(65)),False))
    from lattice_control import tape,starts as tape_starts
    xs=tape(66)
    result['residual_cases'].append(residual_case('full_lattice_nonorbit',1,3,1,32,2,
                                                xs,tape_starts(xs),False))
    path=BASE/'evidence/util/source_mass_controls.py'
    spec=importlib.util.spec_from_file_location('formal_control',path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    bits=[]
    j=0
    while len(bits)<34:
        bits+=mod.stage(j,'L4901_k1')['word']
        j+=1
    xs=[2-b for b in bits[:34]]
    starts=[t for t in range(33) if xs[t]==1 or xs[t+1]==2]
    result['residual_cases'].append(residual_case('formal_marking',xs[0],3,1,32,2,
                                                xs,starts,False))
    print('all exact filter tests passed',flush=True)

    return result
