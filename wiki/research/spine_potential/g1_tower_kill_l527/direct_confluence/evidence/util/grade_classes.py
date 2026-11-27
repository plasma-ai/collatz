"""Nested grade selection in one absolute value class and one common metric.

The positive 400-step realizer is unchanged. No H1 integer claim is made.
"""
from pathlib import Path
from math import gcd,isqrt,lcm
import json
from flint import fmpq_mat

from value_classes import (C,require,contacts,contact,rows,pair,image,price,
                         fmpq,fmpq_poly,fmpz_mat,dot,orbit_data,
                         v2,norm1,fiber_setup,affine_cvp,mrows)

HERE=Path(__file__).resolve().parent
ASSETS=HERE.parent/'assets/block_phases.json'


def odd_dual(target,basis):
    k=len(basis)
    gram=fmpq_mat([[dot(a,b) for b in basis] for a in basis])
    dual=gram.inv()*fmpq_mat(basis)
    parity=[2*sum(dual[i,j]*target[j] for j in range(len(target))) for i in range(k)]
    require(all(q.denominator==1 for q in parity),'the selected primal class has order two')
    parity=[int(q)%2 for q in parity]
    p=next(i for i,q in enumerate(parity) if q)
    den=1
    for i in range(k):
        for j in range(dual.ncols()):
            den=lcm(den,int(dual[i,j].denominator))
    integer_dual=[[int(den*dual[i,j]) for j in range(dual.ncols())] for i in range(k)]
    offset=integer_dual[p]
    difference=[[2*x for x in offset]]
    difference += [[x-parity[i]*y for x,y in zip(integer_dual[i],offset)]
                   for i in range(k) if i!=p]
    reduced=mrows(fmpz_mat(difference).lll())
    selected,cert=affine_cvp(offset,reduced,cap=100000)
    w=[fmpq(x,den) for x in selected]
    require(all(dot(w,b).denominator==1 for b in basis),'odd dual pairs integrally with the whole difference lattice')
    phase=2*dot(w,target)
    require(phase.denominator==1 and int(phase)%2==1,'odd dual has the required half-integer character')
    mu2=fmpq(cert['norm2'])/(den*den)
    return dict(minimum2=str(mu2),exact_minimum=cert['exact_minimum'],nodes=cert['nodes'],
                numerator=selected,denominator=den)


def complete_even_counts(start,order):
    x,E=start,0
    counts=[]
    for j in range(order):
        r=v2(x)
        counts.append([E,r])
        x=(3*(x>>r)+1)//2
        E+=r
    counts.append([E,None])
    return counts


def extension_certificate(oldbasis,oldtarget,olddual,newdual):
    w=[fmpq(x,newdual['denominator']) for x in newdual['numerator']]
    gram=fmpq_mat([[dot(a,b) for b in oldbasis] for a in oldbasis])
    evaluations=[dot(w,b) for b in oldbasis]
    require(all(x.denominator==1 for x in evaluations),
            'new odd dual restricts integrally to the entire old difference lattice')
    phase=2*dot(w,oldtarget)
    require(phase.denominator==1 and int(phase)%2==1,
            'new odd dual retains the inherited half-integral phase')
    alpha=fmpq_mat([evaluations])*gram.inv()
    projection=[sum(alpha[0,i]*oldbasis[i][j] for i in range(len(oldbasis)))
                for j in range(len(w))]
    residual=[a-b for a,b in zip(w,projection)]
    require(all(dot(residual,b)==0 for b in oldbasis),
            'extension component is perpendicular to the old space')
    p2,r2=dot(projection,projection),dot(residual,residual)
    require(p2+r2==fmpq(newdual['minimum2']),
            'exact Pythagorean odd-dual extension cost')
    if olddual['exact_minimum']:
        require(p2>=fmpq(olddual['minimum2']),
                'restriction cannot beat the complete old odd-dual minimum')
    return dict(restricted_evaluations=[int(x) for x in evaluations],
                twice_phase=int(phase),projection2=str(p2),extension2=str(r2))


def lattice_controls():
    target=[1,0]
    old=[[2,0]]
    orthogonal=[[2,0],[0,1]]
    coupled=[[2,0],[1,1]]
    controls=[]
    for name,basis,expected in [('old',old,fmpq(1,4)),
                                ('orthogonal',orthogonal,fmpq(1,4)),
                                ('coupled',coupled,fmpq(1,2))]:
        dual=odd_dual(target,basis)
        _,primal=affine_cvp(target,basis)
        require(dual['exact_minimum'] and fmpq(dual['minimum2'])==expected,
                'exact orthogonal/coupled extension odd-dual control')
        require(primal['exact_minimum'] and fmpq(primal['norm2'])==1,
                'exact orthogonal/coupled extension primal control')
        controls.append(dict(name=name,odd_dual=dual,primal=primal))
    # Coupled Gram [[4,2],[2,2]] has Schur complement 1.
    # Odd old coordinate m gives m^2/4+(n-m/2)^2, whose minimum is 1/2.
    require(min(fmpq(m*m,4)+(n-fmpq(m,2))**2
                for m in range(-5,6) if m%2 for n in range(-5,6))==fmpq(1,2),
            'Schur phase formula first test')
    return controls


def run():
    controls=lattice_controls()
    data=json.loads(ASSETS.read_text())
    x0=int(data['source_realizer'])
    C0=x0+1
    G,N=62,116
    wc=1<<(G//2)
    cs,_=orbit_data(x0,N+3)
    F=fmpq_poly(cs)
    counts=complete_even_counts(x0,N+3)
    out=[]
    previous=None
    prevnu=None
    prevexcess=None
    target_nu=None
    previous_dual=None
    previous_basis=None
    previous_target=None
    for n in range(58,63):
        bs=contacts(F,n,N)
        delta,u,L,R2=fiber_setup(bs,n,C0)
        nu=v2(delta)
        j=N-n
        floor=N+counts[j][0]
        excess=nu-floor
        require(excess>=0,'complete orbit floor paid at original source')
        rec=dict(n=n,N=N,rank=len(bs),delta=delta,nu=nu,reflected_index=j,
                 even_block=counts[j][1],model_floor=floor,excess=excess)
        if prevnu is not None:
            r=prevnu-nu
            require(r==counts[j][1]+prevexcess-excess,'exact reflected-index window identity')
            require(r>=0,'nested grades have nonincreasing value-ideal binary order')
            rec['binary_window']=r
        prevnu,prevexcess=nu,excess
        if n==58:
            out.append(rec)
            print('BASE',rec,flush=True)
            continue
        if target_nu is None:
            target_nu=nu
        h=target_nu-nu
        require(h>=0,'same absolute value level remains available')
        q=1<<h
        def embed(rr):
            U=pair(rr,n)
            padded=rows([U],G)[0]
            return [wc*x for x in padded]+list(image(U,G))
        class_basis=L+[[2*q*x for x in u]]
        embedded=mrows(fmpz_mat([embed(rr) for rr in class_basis]).lll())
        target=embed([q*x for x in u])
        answer,cert=affine_cvp(target,embedded,cap=100000,initial=previous)
        dual=odd_dual(target,embedded)
        extension=None
        if previous_basis is not None:
            extension=extension_certificate(previous_basis,previous_target,previous_dual,dual)
        product=fmpq(cert['norm2'])*fmpq(dual['minimum2'])
        require(product>=fmpq(1,4),'primal and odd dual obey the Cauchy lower product bound')
        if previous_dual is not None and dual['exact_minimum'] and previous_dual['exact_minimum']:
            require(fmpq(dual['minimum2'])>=fmpq(previous_dual['minimum2']),
                    'odd dual minimum increases under the complete grade extension')
        previous_dual=dual
        previous_basis,previous_target=embedded,target
        require(all(x%wc==0 for x in answer[:-2]),'common metric decodes integral coefficients')
        coeff=[x//wc for x in answer[:-2]]
        U=pair(coeff,G)
        contact(U,F,n,N)
        require(image(U,G)==tuple(answer[-2:]),'common original image reconstructs exactly')
        a,b=image(U,G)
        require(v2(a*C0+b)==target_nu,'one unchanged absolute value class')
        pp=price(U,G,C0)
        if previous is not None:
            require(dot(answer,answer)<=dot(previous,previous),
                    'complete grade selection never loses the retained feasible witness')
        previous=answer
        Hbound=isqrt(2*int(fmpq(cert['norm2'])))
        lower=target_nu-Hbound.bit_length()
        require(pp['margin']>=lower,'common joint norm pays original primitive margin')
        rec.update(common_grade=G,coefficient_weight=wc,target_value_v2=target_nu,
                   relative_class=h,coefficients=coeff,
                   coefficient_l1_bits=norm1(coeff).bit_length(),
                   actual_margin=pp['margin'],norm_guaranteed_margin=lower,
                   image_content=pp['image_content'],primitive_image=pp['primitive_image'],
                   odd_dual=dual,odd_dual_extension=extension,
                   primal_dual_product2=str(product),**cert)
        out.append(rec)
        print('SELECT', {k:v for k,v in rec.items() if k not in
              ('delta','coefficients','primitive_image','image_content','norm2','phase2','perpendicular2',
               'odd_dual','odd_dual_extension','primal_dual_product2')},
              'norm2bits',int(fmpq(cert['norm2'])).bit_length(),flush=True)
        print('DUAL',n,'exact',dual['exact_minimum'],'nodes',dual['nodes'],
              'product',float(product)**0.5,flush=True)
    require(all(r['exact_minimum'] and r['odd_dual']['exact_minimum'] for r in out[1:]), 'all nested primal and odd-dual minima complete')
    return dict(x0=x0,lattice_controls=controls,rows=out)
