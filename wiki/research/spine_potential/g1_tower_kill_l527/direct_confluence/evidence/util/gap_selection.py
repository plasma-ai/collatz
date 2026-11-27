"""Exact tests for the gap wall, coupled anchors and one fixed formal source.

All contacts use the saturated integral kernel and full prefix.
LLL selects witnesses; only completed sphere searches certify Euclidean minima.
"""
from pathlib import Path
from math import gcd, isqrt
import json

HERE = Path(__file__).resolve().parent.parent / 'assets'
from common import (C, require, contacts, contact, rows, pair, image, price,
                    fmpq, fmpq_poly, fmpz_mat, dot, orthogonalize, kernel, source)
from gap_source import orbit_data, find_gaps


def v2(x):
    require(x != 0, 'nonzero valuation argument')
    x = abs(x)
    return (x & -x).bit_length()-1


def norm1(v):
    return sum(abs(x) for x in v)


def reduced_rows(bs, n):
    if not bs:
        return []
    M = fmpz_mat(rows(bs, n)).lll()
    return [[int(M[i,j]) for j in range(M.ncols())] for i in range(M.nrows())]


def exact_nonroot_shortest(bs, f, cap=30000):
    """Complete Euclidean enumeration with an explicit refusal limit."""
    dim = len(bs)
    if dim == 0:
        return None
    choices = [b for b in bs if f(b) != 0]
    if not choices:
        return None
    bestrow = min(choices, key=lambda r: dot(r,r))
    best = dot(bestrow,bestrow)
    gs = orthogonalize(bs)
    ds = [dot(g,g) for g in gs]
    mu = [[dot(b,g)/d for g,d in zip(gs,ds)] for b in bs]
    z = [0]*dim
    count = 0
    def visit(i, partial):
        nonlocal best, bestrow, count
        if i < 0:
            row = [sum(z[j]*bs[j][t] for j in range(dim)) for t in range(len(bs[0]))]
            require(dot(row,row) == partial, 'sphere norm reconstruction')
            if f(row) != 0 and partial <= best:
                best, bestrow = partial, row
            return
        left = best-partial
        if left < 0:
            return
        center = -sum(z[j]*mu[j][i] for j in range(i+1,dim))
        p,q = int(center.numerator), int(center.denominator)
        rad2 = left/ds[i]*q*q
        rad = isqrt(int(rad2.numerator)//int(rad2.denominator))
        lo,hi = -(-(p-rad)//q),(p+rad)//q
        if hi-lo+1 > cap-count:
            raise RuntimeError('sphere budget refusal')
        for t in sorted(range(lo,hi+1),key=lambda t: abs(q*t-p)):
            count += 1
            if count > cap:
                raise RuntimeError('sphere budget refusal')
            z[i] = t
            visit(i-1,partial+(t-center)**2*ds[i])
    try:
        visit(dim-1,fmpq(0))
        proved = True
    except RuntimeError:
        proved = False
    return bestrow, dict(exact_minimum=proved,norm2=str(best),nodes=count)


def two_anchor():
    out = []
    for rec in json.loads((HERE/'anchor_windows.json').read_text()):
        if not rec['rows']:
            continue
        x0, C0 = rec['x0'], rec['x0']+1
        cs,us = orbit_data(x0,72)
        F = fmpq_poly(cs)
        k1,d1,k2,d2 = (rec[a] for a in ('k1','d1','k2','d2'))
        e1,e2 = k1+d1,k2+d2
        A1,A2 = fmpq_poly(cs[:k1]),fmpq_poly(cs[:k2])
        T = fmpq_poly(cs[e1:k2])
        z = fmpq_poly([0,1])
        require(A2-A1 == z**e1*T,'entire intermediate prefix')
        for rr in rec['rows']:
            n,N = rr['n'],rr['N']
            bs = contacts(F,n,N)
            for Q,R in bs:
                S1,rem1 = divmod(Q*A1-R,z**e1)
                S2,rem2 = divmod(Q*A2-R,z**e2)
                require(not rem1 and not rem2,'both complete polynomial divisions')
                require(S1+Q*T == z**(e2-e1)*S2,'exact two-anchor coupling')
                w = fmpq(2,3)
                a,b = image((Q,R),n)
                Lam1 = 3**(n-d1)*(Q(w)*us[e1]-S1(w))
                Lam2 = 3**(n-d2)*(Q(w)*us[e2]-S2(w))
                require(3**(k2-k1)*Lam1 == 2**(e2-e1)*Lam2,
                        'integer residuals are the same original value')
            rb = reduced_rows(bs,n)
            def f(row):
                a,b = image(pair(row,n),n)
                return a*C0+b
            best_found = max(price(pair(row,n),n,C0)['margin'] for row in rb if f(row))
            result = dict(x0=x0,n=n,N=N,rank=len(bs),anchors=[k1,d1,k2,d2],
                          trunc=rec['trunc'],lll_best_margin=best_found)
            if len(bs) <= 8:
                answer = exact_nonroot_shortest(rb,f)
                if answer:
                    row,cert = answer
                    require(cert['exact_minimum'], 'complete nonroot minimum enumeration')
                    U = pair(row,n)
                    contact(U,F,n,N)
                    result.update(cert)
                    result.update(minimizer=row,coefficient_l1_bits=norm1(row).bit_length(),
                                  minimizer_margin=price(U,n,C0)['margin'])
            out.append(result)
            print('TWO', {k:v for k,v in result.items() if k!='minimizer'},flush=True)
    return out


def formal_coeffs(order):
    """O^(i+8) E^floor(7(i+9)/5), i=1,2,..., the fixed L12389 word."""
    cs = [0]*order
    E,k = 0,0
    anchors = []
    for i in range(1,10000):
        d = i+8
        # The deposit after the preceding even block is at the FIRST odd
        # index of the next run. Thus c is zero for the subsequent d-1 odds.
        anchors.append((k,d))
        k += d
        gap = 7*(i+9)//5
        if k >= order:
            break
        cs[k] = 2**E*(2**gap-1)
        E += gap
    return cs, anchors


def gauss(u,v):
    norm = lambda a: a[0]**2+a[1]**2
    if norm(u)>norm(v): u,v=v,u
    while True:
        den = norm(u)
        num = u[0]*v[0]+u[1]*v[1]
        q = (2*num+den)//(2*den)
        v = tuple(y-q*x for x,y in zip(u,v))
        if norm(v)>=norm(u):
            return u,v
        u,v=v,u


def formal():
    cs, anchors = formal_coeffs(600)
    F = fmpq_poly(cs)
    B = 768
    mod = 1<<B
    wmod = 2*pow(3,-1,mod)%mod
    Cmod = -sum(c*pow(wmod,j,mod) for j,c in enumerate(cs))%mod
    # The omitted terms have j+E >= B, checked directly at the next deposit.
    more,_ = formal_coeffs(800)
    require(all(c==0 or j+v2(c)>=B for j,c in enumerate(more[600:],start=600)),
            'unchanged infinite formal source known to the stated precision')
    # Recompute at lower precision instead of changing the center.
    require(Cmod%(1<<384) == -sum(c*pow(2*pow(3,-1,1<<384),j,1<<384)
                                   for j,c in enumerate(cs))%(1<<384),
            'compatible residues of one fixed source')
    out=[]
    for k,d in find_gaps(cs,8)[:3]:
        N=k+d+2
        n0=max(d+1,(N+2)//2+1)
        trials=[]
        for n in range(n0,k+d+1):
            bs=contacts(F,n,N)
            rb=reduced_rows(bs,n)
            pairs=[pair(r,n) for r in rb]
            ims=[image(U,n) for U in pairs]
            first=next(((i,j) for i in range(len(ims)) for j in range(i+1,len(ims))
                        if ims[i][0]*ims[j][1]-ims[j][0]*ims[i][1]),None)
            trials.append([n,len(bs),2 if first else int(any(a or b for a,b in ims))])
            if first is not None:
                break
        require(first is not None,'fixed formal through-run image rank two')
        i,j=first
        aa,bb=ims[i]; cc,dd=ims[j]
        det=aa*dd-bb*cc
        trunc_a=3**k
        trunc_b=int(3**k*fmpq_poly(cs[:k])(fmpq(2,3)))
        def measure(a,b):
            g=gcd(a,b)
            a,b=a//g,b//g
            value=(a*Cmod+b)%mod
            require(value!=0,'valuation below fixed formal-source precision')
            return v2(value)-(abs(a)+abs(b)).bit_length(),v2(value)
        trunc=measure(trunc_a,trunc_b)[0]
        found=[]
        for precision in (64,128,256,512):
            short=gauss((1,(-Cmod)%(1<<precision)),(0,1<<precision))
            candidates=[tuple(s*u+t*v for u,v in zip(*short))
                        for s in range(-2,3) for t in range(-2,3) if s or t]
            target=max(candidates,key=lambda ab:measure(*ab)[0])
            a,b=target
            c1=dd*a-cc*b
            c2=-bb*a+aa*b
            U=tuple(c1*p+c2*q for p,q in zip(pairs[i],pairs[j]))
            contact(U,F,n,N)
            require(image(U,n)==(det*a,det*b),'explicit complete integral lift of fixed direction')
            margin,valuation=measure(*image(U,n))
            row=rows([U],n)[0]
            found.append(dict(precision=precision,image_direction=[a,b],image_multiplier=det,
                              lift=row,coefficient_l1_bits=norm1(row).bit_length(),
                              primitive_margin=margin,primitive_value_v2=valuation))
        record=dict(anchor=[k,d],n=n,N=N,rank=len(bs),grade_trials=trials,truncation_margin=trunc,
                    fixed_source_modulus_bits=B,outputs=found)
        out.append(record)
        print('FORMAL',k,d,n,N,'trunc',trunc,[(r['precision'],r['primitive_margin'],
                                             r['coefficient_l1_bits']) for r in found],flush=True)
    return out


def audit_wall():
    # n=d is also rigid; preserve the degree=-infinity convention explicitly.
    out=[]
    for x0 in (65534,68594617959,50066141905):
        cs,_=orbit_data(x0,72)
        F=fmpq_poly(cs)
        for k,d in find_gaps(cs,4):
            if k+d+1>=72:
                continue
            n,N=d,k+d+1
            bs=contacts(F,n,N)
            predicted=max(0,d-k)
            require(len(bs)==predicted,'equality-depth exact kernel rank')
            for Q,R in bs:
                require(Q.degree()<=d-k and Q[0]==0,'equality-depth rigid support')
                require(R==Q*fmpq_poly(cs[:k]),'equality-depth truncation ray')
            out.append([x0,k,d,len(bs)])
    print('EQUALITY-DEPTH',out,flush=True)
    return out


def rank_counterexample():
    wanted=[1,0,0,2,0,0,4]
    x0=next(x for x in range(2,4096,4) if orbit_data(x,7)[0]==wanted)
    F=fmpq_poly(wanted)
    U=fmpq_poly([1,0,0,-2]),fmpq_poly([1])
    bs=contacts(F,3,7)
    contact(U,F,3,7)
    require(len(bs)==1,'literal rank defect above the gap depth')
    rec=dict(x0=x0,coefficients=wanted,anchor=[1,2],n=3,N=7,
             generic_nullity=0,actual_nullity=len(bs),image=image(U,3))
    print('RANK COUNTEREXAMPLE',rec,flush=True)
    return rec


def controls():
    cs,_=orbit_data(14,8)
    require(cs[0]!=0 and cs[1]==cs[2]==0 and cs[3]!=0,
            'first odd of the run can precede the native zero run')
    trajectory=[14]
    for _ in range(24):
        x=trajectory[-1]
        trajectory.append((3*x+1)//2 if x%2 else x//2)
    scores=[3*v2(x+1)-2*t for t,x in enumerate(trajectory)]
    require(trajectory[1]==7 and v2(8)==3 and max(scores[1:])==scores[1],
            'present-dominated depth three with native zero-run length two')
    require(trajectory[-2:]==[2,1] or trajectory[-2:]==[1,2],
            'eventual 1-2 cycle proves the complete future score comparison')
    cycle=[]
    for start,p,eta in ((1,3,1),(1,3,-1),(5,3,-1),(1,5,1)):
        F,info=source(start,20,p,eta)
        bs=contacts(F,8,20)
        vals=[a*info['C']+b for a,b in (image(U,8,p) for U in bs)]
        require(vals and all(v==0 for v in vals),'complete cycle actual-value ideal remains zero')
        cycle.append([start,p,eta,len(bs)])
    cs,_=orbit_data(68594617959,29)
    F=fmpq_poly(cs)
    bs=contacts(F,15,25)
    U,V=next((U,V) for i,U in enumerate(bs) for V in bs[i+1:]
             if U[0](fmpq(2,3))*V[1](fmpq(2,3)) != U[1](fmpq(2,3))*V[0](fmpq(2,3)))
    D=fmpq_poly([-2,3])
    J=1+1000000007*D
    VM=tuple(J*u+D*D*v for u,v in zip(U,V))
    W=[]
    for u,v in zip(U,VM):
        q,r=divmod(v-J*u,D*D)
        require(not r,'inflated relation divides exactly')
        W.append(q)
    require(tuple(W)==V,'inflated relation returns the complete unchanged output')
    contact(tuple(W),F,15,25)
    return dict(pd_source=14,pd_depth=3,native_zero_run=[1,2],cycle_ideals=cycle,
                inflated_relation_coefficient=1000000007)


def run():
    result=dict(controls=controls(),equality_depth=audit_wall(),rank_counterexample=rank_counterexample(),
                two_anchor=two_anchor(),formal=formal())
    return result
