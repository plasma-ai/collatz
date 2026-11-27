"""Rebuild complete families and independently check retained selected outputs.

No discovery search, cached success, private path or floating-point obligation
is used. Finite Euclidean optima are restricted to the declared image rays.
"""
import json
import random
from itertools import product
from math import gcd, lcm, isqrt
from pathlib import Path
from flint import fmpq_mat
from common import (fmpq, fmpq_poly, fmpz_mat, require, rows, pair, combine,
                    contact, contacts, source, image, price, v2, same_lattice,
                    orthogonalize, dot)
from boundary import data, prefix, orbit, bezout_boundary
from cross_section import divide, determinant, grade, norm, Z
from sphere import exact_small_cvp

ASSETS = Path(__file__).resolve().parent.parent/'assets'
CONTEXTS = {}


def nonzero_rows(matrix):
    return [[int(matrix[i,j]) for j in range(matrix.ncols())]
            for i in range(matrix.nrows()) if any(matrix[i,j] for j in range(matrix.ncols()))]


def context(label):
    if label in CONTEXTS:
        return CONTEXTS[label]
    if label.startswith('wide'):
        depth=int(label[4:])
        rec=next(r for r in data('selected_boundaries.json')['wide'] if r['depths'][0]==depth)
        n,N,a,E=(rec[k] for k in ('n','N','a','E'))
        start,local=int(rec['start']),int(rec['localstart'])
        F=fmpq_poly(rec['source_coefficients'])
        bs=[(fmpq_poly(q),fmpq_poly((fmpq_poly(q)*F).coeffs()[:n])) for q in rec['basis_Q']]
        same_lattice(bs,contacts(F,n,N),n)
        floor=rec['guaranteed_v2']
    else:
        start=int(label[7:]);local=start;a=E=0
        n,N={62:(8,15),4094:(14,25),65534:(20,37)}[start]
        F,_=source(start,N);bs=contacts(F,n,N)
        _,_,es,_=orbit(start,N);floor=N+es[N-n]
    require(source(local,N)[0]==F,'complete literal local source independently rebuilt')
    HH,obs=prefix(start,local,a,E,n,N,bs)
    originalF=source(start,a+N)[0]
    for U in obs:
        contact(U,originalF,n+a,N+a)
    if label.startswith('wide'):
        ims=[image(U,n+a) for U in obs]
        image_hnf=nonzero_rows(fmpz_mat(ims).hnf())
        index=abs(int(fmpz_mat(image_hnf).det()))
        value_gcd=gcd(*(x*(start+1)+y for x,y in ims))
        expected={10:72,16:100,24:134}[depth]
        require(v2(index)==v2(value_gcd)==expected,
                'full odd-saturated index and maximal common value precision agree here')
    out=dict(n=n,N=N,a=a,E=E,start=start,local=local,F=F,bs=bs,obs=obs,
             HH=HH,g=n+a,originalF=originalF,floor=floor)
    CONTEXTS[label]=out
    return out


def belongs(U,c):
    old=fmpz_mat(rows(c['obs'],c['g'])).hnf()
    enlarged=fmpz_mat(rows([*c['obs'],U],c['g'])).hnf()
    require(nonzero_rows(old)==nonzero_rows(enlarged),'retained pair belongs to the entire declared family')


def measure(U,c):
    contact(U,c['originalF'],c['g'],c['N']+c['a'])
    out=price(U,c['g'],c['start']+1)
    guarantee=c['floor']-v2(out['image_content'])-sum(abs(x) for x in out['primitive_image']).bit_length()
    require(out['raw_value_v2']>=c['floor'],'complete original-source valuation floor')
    return out,guarantee


def forms(c):
    ims=[image(U,c['n']) for U in c['bs']]
    g0=gcd(*(x for im in ims for x in im))
    normalized=[[x//g0 for x in im] for im in ims]
    aa=[v[0] for v in normalized]
    ff=[c['HH']*v[0]+2**(c['a']+c['E'])*v[1] for v in normalized]
    vv=[v[0]*(c['local']+1)+v[1] for v in normalized]
    delta=gcd(*vv)
    require(delta>0,'nonzero full local value ideal')
    return g0,aa,ff,[v//delta for v in vv],delta


def class_check(coeff,c,r,s,j):
    g0,aa,ff,nu,delta=forms(c)
    require(sum(x*y for x,y in zip(ff,coeff))%3**(r+s)==0 and
            sum(x*y for x,y in zip(aa,coeff))%3**(s+1)==3**s and
            sum(x*y for x,y in zip(nu,coeff))%2**(j+1)==2**j,
            'all normalized ternary and binary class equations')
    return v2(g0*delta)+c['a']+c['E']+j


def selected_outputs(fixtures):
    require(len(fixtures)==15,'complete retained selection domain')
    for rec in fixtures:
        c=context(rec['fixture']);g=c['g']
        if rec['method']=='joint':
            U=pair(rec['coefficient_row'],g)
            raw=combine(rec['basis_coefficients'],c['obs'])
            valuation=class_check(rec['basis_coefficients'],c,rec['r'],rec['s'],rec['j'])
            require(price(raw,g,c['start']+1)['raw_value_v2']==valuation,
                    'joint class fixes exact nonzero original valuation')
            formal=gcd(*rows([raw],g)[0])
            primitive=tuple(P/formal for P in raw)
            require(primitive==U or tuple(-P for P in primitive)==U,'full formal reduction and retained output agree')
            require(str(formal)==rec['formal_content_removed'],'formal content is distinct from image content')
            expected=rec;expected_norm=rec['full_norm_bits']
        else:
            U=(fmpq_poly(rec['Q']),fmpq_poly(rec['R']))
            belongs(U,c)
            expected=rec['expected'];expected_norm=expected['original_norm_bits']
        measured,guarantee=measure(U,c)
        require(measured==expected['measured'],'all exact retained original image contents and prices')
        require(guarantee==expected['guaranteed_margin'] and
                int(norm(U)).bit_length()==expected_norm,'full norm and common-floor price')
        if rec['label']=='literal65534_joint_15':
            require(int(norm(U))==683838869290304<2**50 and measured['margin']==15,
                    'complete low-norm changing-direction contact')
        if rec['label']=='wide24_joint_39':
            require(int(norm(U))==4435360935904923036452 and measured['margin']==40 and guarantee==32,
                    'complete joint norm and two-price improvement')


def affine_solution(equations,target):
    mat=fmpz_mat(equations).transpose();h,t=mat.hnf(transform=True)
    require(h==t*mat and abs(t.det())==1,'complete affine integer-image HNF')
    rank=len(equations)
    square=fmpq_mat([[int(h[i,j]) for j in range(rank)] for i in range(rank)])
    cc=fmpq_mat([target])*square.inv()
    require(all(x.denominator==1 for x in cc.entries()),'specified affine class exists')
    solution=[sum(int(cc[0,i])*int(t[i,j]) for i in range(rank)) for j in range(t.ncols())]
    null=[[int(t[i,j]) for j in range(t.ncols())] for i in range(rank,t.nrows())]
    return solution,null


def weighted_certificates():
    for label,r,s,j,w,expected_margin,normbits in (
            ('literal65534',0,1,24,-8,15,57),('wide24',15,1,32,16,81,104),
            ('wide24',15,1,0,32,65,104)):
        c=context(label);g0,aa,ff,nu,delta=forms(c);k=len(aa)
        target,null=affine_solution([[*ff,-3**(r+s),0,0],[*nu,0,-2**(j+1),0],
                                    [*aa,0,0,-3**(s+1)]],[0,2**j,3**s])
        target=target[:k];null=[row[:k] for row in null]
        require(len(null)==k and abs(fmpz_mat(null).det())>0,'full-rank selected difference lattice')
        odd=(g0//2**v2(g0))*3**(r+s);wc,wi=2**max(0,-w),2**max(0,w)
        def embedded(coeff):
            U=combine(coeff,c['obs']);im=image(U,c['g'])
            require(all(x%odd==0 for x in im),'known full odd image content')
            return [wc*x for x in rows([U],c['g'])[0]]+[wi*(x//odd) for x in im]
        matrix=fmpz_mat([embedded(v) for v in null]);red,t=matrix.lll(transform=True)
        require(red==t*matrix and abs(t.det())==1,'whole selected metric lattice retained')
        rr=nonzero_rows(red);orth=orthogonalize(rr)
        reducednull=[[sum(int(t[i,u])*null[u][v] for u in range(k)) for v in range(k)] for i in range(k)]
        residual=[fmpq(x) for x in embedded(target)];coeff=target[:]
        for i in reversed(range(k)):
            q=dot(residual,orth[i])/dot(orth[i],orth[i])
            nearest=(2*int(q.numerator)+int(q.denominator))//(2*int(q.denominator))
            coeff=[coeff[v]-nearest*reducednull[i][v] for v in range(k)]
            residual=[x-nearest*y for x,y in zip(residual,rr[i])]
        radius=sum((dot(b,b) for b in orth),fmpq(0))/4
        require(dot(residual,residual)<=radius,'exact complete rounding bound')
        imagebound=2*radius/(wi*wi);coeffbound=(2*c['g']+1)*radius/(wc*wc)
        ib=isqrt(int(imagebound.numerator)//int(imagebound.denominator))
        cb=isqrt(int(coeffbound.numerator)//int(coeffbound.denominator))
        V=class_check(coeff,c,r,s,j);U=combine(coeff,c['obs']);measured,_=measure(U,c)
        require(int(norm(U))<=cb and sum(abs(x) for x in image(U,c['g']))//odd<=ib,
                'simultaneous complete coefficient and original-image caps')
        require(V-ib.bit_length()==expected_margin and cb.bit_length()==normbits and
                measured['margin']>=expected_margin,'retained exact joint-metric price certificates')


def image_fiber(c,primitive):
    matrix=fmpz_mat([image(U,c['g']) for U in c['obs']]);h,t=matrix.hnf(transform=True)
    require(h==t*matrix and abs(t.det())==1,'entire original image and integer kernel')
    piv=[i for i in range(h.nrows()) if any(h[i,j] for j in range(2))]
    require(len(piv)==2,'rank-two original image for ray certificate')
    hh=fmpq_mat([[int(h[i,j]) for j in range(2)] for i in piv])
    cc=fmpq_mat([primitive])*hh.inv();factor=lcm(*(int(x.denominator) for x in cc.entries()))
    coeff=[sum(int(factor*cc[0,u])*int(t[piv[u],j]) for u in range(2)) for j in range(t.ncols())]
    target=combine(coeff,c['obs'])
    roots=[combine([int(t[i,j]) for j in range(t.ncols())],c['obs']) for i in range(h.nrows()) if i not in piv]
    require(len(roots)==2 and all(image(U,c['g'])==(0,0) for U in roots),'complete rank-two image kernel')
    require(image(target,c['g'])==tuple(factor*x for x in primitive),'minimal ray generator')
    return factor,target,roots


def reduced_rows(pairs,g):
    matrix=fmpz_mat(rows(pairs,g));red,t=matrix.lll(transform=True)
    require(red==t*matrix and abs(t.det())==1,'unimodular full fiber reduction')
    return nonzero_rows(red)


def ray_certificates(fixtures):
    require(len(fixtures)==3,'complete exact image-ray certificate domain')
    for rec in fixtures:
        c=context(rec['fixture']);g=c['g']
        origin=(fmpq_poly(rec['origin_Q']),fmpq_poly(rec['origin_R']))
        winner=(fmpq_poly(rec['Q']),fmpq_poly(rec['R']))
        belongs(origin,c);belongs(winner,c)
        old,_=measure(origin,c);measured,guarantee=measure(winner,c)
        require(int(norm(origin)).bit_length()==rec['original_norm_bits'],
                'complete coefficient norm of the specified minimal-image lift')
        require(measured==rec['measured'] and old['margin']==measured['margin'] and
                guarantee==rec['guaranteed_margin'],'whole ray primitive price and known-floor invariance')
        primitive=old['primitive_image'];factor,target,roots=image_fiber(c,primitive)
        require(str(factor)==rec['minimal_ray_content'] and old['image_content']==factor,
                'compared origin is at the exact minimal image scale')
        ix=next(i for i,x in enumerate(primitive) if x)
        scale=image(winner,g)[ix]//(factor*primitive[ix])
        require(scale%2==1 and str(scale)==rec['odd_ray_scale'] and
                image(winner,g)==tuple(scale*factor*x for x in primitive) and
                measured['pair_content']==1,'extra odd image content is not formal scalar content')
        fixedrow,fixed=exact_small_cvp(rows([target],g)[0],reduced_rows(roots,g))
        require(fmpq(fixed['minimum_full_norm2'])>2**(2*rec['fixed_image_lower_power']),
                'all lifts of the fixed minimal image have the stated norm lower bound')
        require(image(pair(fixedrow,g),g)==image(target,g),'fixed-image CVP preserves complete image')
        oddrow,odd=exact_small_cvp(rows([target],g)[0],reduced_rows([*roots,tuple(2*x for x in target)],g))
        rayrows=reduced_rows([*roots,target],g)
        def functional(row):
            return image(pair(row,g),g)[ix]
        allrow,allray=exact_small_cvp([0]*len(oddrow),rayrows,functional,oddrow)
        require(fmpq(allray['minimum_full_norm2'])>=2**(2*rec['exact_full_ray_nonzero_minimum']['norm_lower_power2']),
                'entire nonzero image ray has the stated global Euclidean lower bound')
        for row in (oddrow,allrow,rec['exact_odd_ray_coefficients'],rec['exact_full_ray_coefficients']):
            U=pair(row,g);belongs(U,c);value,_=measure(U,c)
            require(value['margin']==measured['margin'],'exact ray minima preserve actual primitive price')
        require(dot(rec['exact_odd_ray_coefficients'],rec['exact_odd_ray_coefficients'])==fmpq(odd['minimum_full_norm2']) and
                dot(rec['exact_full_ray_coefficients'],rec['exact_full_ray_coefficients'])==fmpq(allray['minimum_full_norm2']),
                'retained witnesses attain both independently recomputed Euclidean minima')
        require(int(norm(winner)).bit_length()==rec['odd_ray_winner_norm_bits'],
                'entire primitive coefficient norm of odd-ray output')
        if rec['fixture']=='wide24':
            full_cross_witness(winner,c)


def full_cross_witness(original,c):
    a,E,n,N=c['a'],c['E'],c['n'],c['N'];d=24;F=c['F']
    head=fmpq_poly(c['originalF'].coeffs()[:a])
    U=(original[0],divide(original[1]-original[0]*head,2**E*Z**a))
    contact(U,F,n,N)
    A=fmpq_poly([F[i] for i in range(d,2*d)]);B=fmpq_poly([F[i] for i in range(2*d,3*d)])
    q,r=A-B*Z**d,A+(A*A-B)*Z**d
    m=next(i for i,x in enumerate(q*F-r) if x);ell=N-m
    explicit,_=bezout_boundary(F,d,N);scale=divide(-determinant((q,r),explicit),Z**m)[0]
    V=tuple(P/scale for P in explicit);old=(Z**ell*q,Z**ell*r)
    P=divide(determinant((q,r),U),Z**m);K=divide(U[0]+P*V[0],old[0])
    require(U==tuple(-P*V[i]+K*old[i] for i in range(2)) and all(x.denominator==1 for x in P),
            'entire integral cross and rational correction reconstruct the odd-ray output')
    require((m,ell,P.degree(),K.degree(),grade(U))==(88,9,6,5,50) and
            max(grade(tuple(P*x for x in V)),grade(tuple(K*x for x in old)))==59,
            'all nine excess grade layers cancel')
    def v3(x):
        require(x!=0,'finite ternary valuation in the recovered selected class')
        result=0
        while x%3==0:
            result+=1;x//=3
        return result
    g0,_,_,_,delta=forms(c)
    la,lb=(x//g0 for x in image(U,n))
    s=v3(la);fv=v3(c['HH']*la+2**(a+E)*lb)
    valclass=(la*(c['local']+1)+lb)//delta
    require((s,min(a,fv-s),v2(valclass))==(3,15,3),
            'odd image scaling changes the recovered ternary stratum exactly')


def complete_borders(fixtures):
    require(len(fixtures)==2,'two complete same-integer ray-border domains')
    for rec in fixtures:
        c=context(rec['label']);v=rec['ray'];previous=None
        for expected in rec['records']:
            order=expected['order'];F,_=source(c['local'],order);bs=contacts(F,c['n'],order)
            _,obs=prefix(c['start'],c['local'],c['a'],c['E'],c['n'],order,bs)
            ims=[image(U,c['g']) for U in obs];rr=nonzero_rows(fmpz_mat(ims).hnf())
            require(len(bs)==expected['rank'] and len(rr)==expected['image_rank'],
                    'full coefficient and image ranks at the next complete source border')
            require(all(x*(c['start']+1)+y==0 for x,y in ims)==expected['all_values_zero'],
                    'ray loss is distinct from value-kernel collapse')
            if len(rr)==2:
                cc=fmpq_mat([v])*fmpq_mat(rr).inv();factor=lcm(*(int(x.denominator) for x in cc.entries()))
                require(str(factor)==expected['minimal_ray_content'],'complete new ray image factor')
                if previous is not None:
                    require(factor%previous==0 and str(factor//previous)==expected['ray_index'] and
                            v2(factor//previous)==expected['binary_ray_index'],'full odd and binary ray-index update')
                previous=factor
            else:
                require((rr[0][0]*v[1]==rr[0][1]*v[0])==expected['selected_ray_survives'],
                        'specified ray absent from the final rank-one image')


def sphere_controls():
    rng=random.Random(12383)
    for rank in (2,3):
        for _ in range(12):
            mat=fmpz_mat([[2*(rng.randrange(4,8) if i==j else rng.randrange(-2,3))
                           for j in range(rank)] for i in range(rank)])
            require(mat.det()!=0,'nonsingular small sphere control')
            basis=nonzero_rows(mat.lll());target=[2*rng.randrange(-4,5) for _ in range(rank)];target[0]+=1
            _,cert=exact_small_cvp(target,basis)
            brute=min(sum((target[j]-sum(z[i]*basis[i][j] for i in range(rank)))**2 for j in range(rank))
                      for z in product(range(-8,9),repeat=rank))
            require(fmpq(cert['minimum_full_norm2'])==brute,'independent exhaustive affine sphere control')
            initial=next(row for row in basis if row[0])
            _,cert=exact_small_cvp([0]*rank,basis,lambda row:row[0],initial)
            brute=min(sum(x*x for x in v) for z in product(range(-8,9),repeat=rank)
                      if (v:=[sum(z[i]*basis[i][j] for i in range(rank)) for j in range(rank)])[0])
            require(fmpq(cert['minimum_full_norm2'])==brute,'independent exhaustive nonzero-functional sphere control')


def run():
    fixtures=json.loads((ASSETS/'selected_geometry.json').read_text())
    selected_outputs(fixtures['outputs'])
    weighted_certificates()
    ray_certificates(fixtures['rays'])
    complete_borders(fixtures['borders'])
    sphere_controls()
