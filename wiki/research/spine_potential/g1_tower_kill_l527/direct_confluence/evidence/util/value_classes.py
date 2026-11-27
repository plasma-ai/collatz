"""Complete actual-value fibers in the tested scalar two-anchor lattices.

Every CVP includes the entire actual-root kernel, not a prescribed-image fiber.
Only a completed exact enumeration certifies the Euclidean minimum.
"""
from pathlib import Path
from math import gcd,isqrt
import json

from gap_selection import (C,require,contacts,contact,rows,pair,image,price,
                         fmpq,fmpq_poly,fmpz_mat,dot,orthogonalize,
                         orbit_data,reduced_rows,v2,norm1)
from flint import fmpq_mat

HERE=Path(__file__).resolve().parent


def mrows(M):
    return [[int(M[i,j]) for j in range(M.ncols())] for i in range(M.nrows())]


def fiber_setup(bs,n,C0):
    rs=reduced_rows(bs,n)
    vals=[a*C0+b for a,b in (image(pair(r,n),n) for r in rs)]
    A=fmpz_mat([[v] for v in vals])
    H,T=A.hnf(transform=True)
    require(H==T*A and abs(T.det())==1,'whole actual-value ideal and exact root kernel')
    transformed=mrows(T*fmpz_mat(rs))
    where=next(i for i in range(len(vals)) if H[i,0])
    delta=int(H[where,0])
    u=transformed[where]
    root=[transformed[i] for i in range(len(vals)) if H[i,0]==0]
    if root:
        root=mrows(fmpz_mat(root).lll())
        gram=fmpq_mat([[dot(a,b) for b in root] for a in root])
        alpha=fmpq_mat([[dot(u,b) for b in root]])*gram.inv()
        p=[fmpq(u[j])-sum(alpha[0,i]*root[i][j] for i in range(len(root)))
           for j in range(len(u))]
    else:
        p=[fmpq(x) for x in u]
    R2=dot(p,p)
    require(R2>0 and all(dot(p,b)==0 for b in root),'exact perpendicular real value price')
    return delta,u,root,R2


def affine_cvp(target,bs,cap=50000,initial=None):
    if not bs:
        return target,dict(exact_minimum=True,norm2=str(dot(target,target)),
                           phase2='0',perpendicular2=str(dot(target,target)),nodes=1)
    dim=len(bs)
    gram=fmpq_mat([[dot(a,b) for b in bs] for a in bs])
    alpha=fmpq_mat([[dot(target,b) for b in bs]])*gram.inv()
    p=[fmpq(target[j])-sum(alpha[0,i]*bs[i][j] for i in range(dim))
       for j in range(len(target))]
    perp2=dot(p,p)
    gs=orthogonalize(bs)
    ds=[dot(g,g) for g in gs]
    mu=[[dot(b,g)/d for g,d in zip(gs,ds)] for b in bs]
    z=[0]*dim
    for i in reversed(range(dim)):
        c=alpha[0,i]+sum((alpha[0,j]-z[j])*mu[j][i] for j in range(i+1,dim))
        z[i]=(2*int(c.numerator)+int(c.denominator))//(2*int(c.denominator))
    def vec():
        return [target[t]-sum(z[j]*bs[j][t] for j in range(dim)) for t in range(len(target))]
    bestrow=vec()
    best=dot(bestrow,bestrow)-perp2
    if initial is not None:
        diff=[a-b for a,b in zip(target,initial)]
        coordinates=fmpq_mat([[dot(diff,b) for b in bs]])*gram.inv()
        require(all(coordinates[0,i].denominator==1 for i in range(dim)),
                'incumbent belongs to the complete affine lattice')
        require(all(diff[j]==sum(coordinates[0,i]*bs[i][j] for i in range(dim))
                    for j in range(len(diff))), 'incumbent affine reconstruction')
        if dot(initial,initial)-perp2<best:
            bestrow,best=initial,dot(initial,initial)-perp2
    count=0
    def visit(i,partial):
        nonlocal bestrow,best,count
        if i<0:
            row=vec()
            require(dot(row,row)==partial+perp2,'complete fiber norm identity')
            if partial<=best:
                best,bestrow=partial,row
            return
        budget=best-partial
        if budget<0:
            return
        c=alpha[0,i]+sum((alpha[0,j]-z[j])*mu[j][i] for j in range(i+1,dim))
        p,q=int(c.numerator),int(c.denominator)
        rad2=budget/ds[i]*q*q
        rad=isqrt(int(rad2.numerator)//int(rad2.denominator))
        lo,hi=-(-(p-rad)//q),(p+rad)//q
        if hi-lo+1>cap-count:
            raise RuntimeError('sphere refusal')
        for t in sorted(range(lo,hi+1),key=lambda t:abs(q*t-p)):
            count+=1
            if count>cap:
                raise RuntimeError('sphere refusal')
            z[i]=t
            visit(i-1,partial+(c-t)**2*ds[i])
    try:
        visit(dim-1,fmpq(0))
        exact=True
    except RuntimeError:
        exact=False
    return bestrow,dict(exact_minimum=exact,norm2=str(best+perp2),phase2=str(best),
                       perpendicular2=str(perp2),nodes=count)


def run(cases):
    results=[]
    for rec in cases:
        if rec['rank']>8:
            continue
        x0,n,N=rec['x0'],rec['n'],rec['N']
        C0=x0+1
        cs,_=orbit_data(x0,N+4)
        F=fmpq_poly(cs)
        bs=contacts(F,n,N)
        delta,u,root,R2=fiber_setup(bs,n,C0)
        old=contacts(F,n-1,N)
        oldvalues=[3*(a*C0+b) for a,b in (image(U,n-1) for U in old)]
        olddelta=gcd(*oldvalues) if oldvalues else 0
        require(olddelta%delta==0,'old value ideal contained in new one')
        window=None if not olddelta else v2(olddelta)-v2(delta)
        record=dict(x0=x0,n=n,N=N,delta=delta,old_delta=olddelta,
                    real_minimum2=str(R2),binary_window=window,outputs=[],odd_classes=[],joint_classes=[])
        if window is None:
            levels=[0,1,2,4,8]
        elif window==0:
            levels=[0,2,4]
        else:
            levels=sorted(set([0,min(1,window-1),window-1,window,window+4]))
        for h in levels:
            q=1<<h
            target=[q*x for x in u]
            row,cert=affine_cvp(target,root)
            U=pair(row,n)
            contact(U,F,n,N)
            a,b=image(U,n)
            require(a*C0+b==q*delta,'unchanged actual value after entire root correction')
            require(fmpq(cert['perpendicular2'])==q*q*R2,'exact dyadic real price')
            surviving=not olddelta or (q*delta)%(1<<v2(olddelta))!=0
            require(surviving==(window is None or h<window),'finite binary boundary lifetime')
            pp=price(U,n,C0)
            record['outputs'].append(dict(h=h,boundary_survives=surviving,
                 coefficients=row,coefficient_l1_bits=norm1(row).bit_length(),
                 actual_margin=pp['margin'],primitive_image=pp['primitive_image'],
                 phase_to_real_ratio=str(fmpq(cert['phase2'])/(q*q*R2)),**cert))
        class_levels=range(window) if window is not None else (0,1,2,3,4)
        for h in class_levels:
            q=1<<h
            # This is the ENTIRE class f/delta == 2^h modulo 2^(h+1).
            # Its span is the full contact space, hence no perpendicular term.
            L=mrows(fmpz_mat(root+[[2*q*x for x in u]]).lll())
            target=[q*x for x in u]
            row,cert=affine_cvp(target,L)
            U=pair(row,n)
            contact(U,F,n,N)
            a,b=image(U,n)
            value=a*C0+b
            require(value%delta==0 and v2(value//delta)==h,'entire selected odd value class')
            require(cert['perpendicular2']=='0','full selected odd class spans the contact space')
            pp=price(U,n,C0)
            record['odd_classes'].append(dict(h=h,coefficients=row,
                value_multiplier=value//delta,
                coefficient_l1_bits=norm1(row).bit_length(),
                actual_margin=pp['margin'],primitive_image=pp['primitive_image'],**cert))
            # Price the complete image simultaneously with every coefficient.
            # The weight is a declared finite-test choice, not an H1 law.
            if window is not None:
                wc=1<<(n//2)
                def embed(rr):
                    return [wc*x for x in rr]+list(image(pair(rr,n),n))
                joint_L=mrows(fmpz_mat([embed(rr) for rr in L]).lll())
                joint,certj=affine_cvp(embed(target),joint_L)
                require(all(x%wc==0 for x in joint[:-2]),'joint metric decodes integrally')
                rj=[x//wc for x in joint[:-2]]
                Uj=pair(rj,n)
                contact(Uj,F,n,N)
                require(image(Uj,n)==tuple(joint[-2:]),'complete original image retained in the metric')
                aj,bj=image(Uj,n)
                require(v2((aj*C0+bj)//delta)==h,'joint metric keeps the whole odd value class')
                pj=price(Uj,n,C0)
                Hbound=isqrt(2*int(fmpq(certj['norm2'])))
                lower=v2(delta)+h-Hbound.bit_length()
                require(pj['margin']>=lower,'joint norm pays a rigorous original-image margin bound')
                record['joint_classes'].append(dict(h=h,coefficient_weight=wc,coefficients=rj,
                    coefficient_l1_bits=norm1(rj).bit_length(),actual_margin=pj['margin'],
                    norm_guaranteed_margin=lower,primitive_image=pj['primitive_image'],**certj))
        results.append(record)
        print('WINDOW',x0,n,N,'nu',v2(delta),'oldnu',v2(olddelta) if olddelta else None,
              'r',window,'outputs',[(r['h'],r['coefficient_l1_bits'],r['actual_margin'],
                 r['boundary_survives'],r['exact_minimum'],r['nodes']) for r in record['outputs']],flush=True)
        print('ODD CLASSES',[(r['h'],r['coefficient_l1_bits'],r['actual_margin'],
                             r['exact_minimum'],r['nodes'],r['value_multiplier'])
                            for r in record['odd_classes']],flush=True)
        print('JOINT CLASSES',[(r['h'],r['coefficient_l1_bits'],r['actual_margin'],
                r['norm_guaranteed_margin'],r['exact_minimum'],r['nodes'])
                for r in record['joint_classes']],flush=True)
    require(all(r['exact_minimum'] for rec in results for key in ('outputs','odd_classes','joint_classes') for r in rec[key]), 'all declared class minima complete')
    return results
