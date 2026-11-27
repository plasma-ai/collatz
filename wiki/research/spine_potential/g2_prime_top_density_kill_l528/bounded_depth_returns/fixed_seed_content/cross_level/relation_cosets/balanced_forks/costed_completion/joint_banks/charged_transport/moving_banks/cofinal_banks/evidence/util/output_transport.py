"""Output-preserving repair of expensive exact coefficient transport.

The target output is fixed, but the five-exit coefficient representation
may change by the full output kernel. All independent original-prefix
coefficients in the two four-exit windows are still charged. An explicit
finite ellipsoid proves completeness when its scan stays within the cap.
"""
from fractions import Fraction
from math import gcd,isqrt
import json
from pathlib import Path
from sympy import Matrix
import lattice_transport as lt
ar,ker,lat=lt.ar,lt.ker,lt.lat


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def add(base,basis,ss):
    return tuple(x+sum(s*v[i] for s,v in zip(ss,basis)) for i,x in enumerate(base))


def integer_particular(M,target):
    K,delta,U=ker.kernel_Z(M)
    H=Matrix(M)*Matrix(U)
    fixed=H[:,:len(M)].inv()*Matrix(target)
    lt.need(all(x.q==1 for x in fixed),'integer image membership')
    coords=Matrix(list(map(int,fixed))+[0]*(len(M[0])-len(M)))
    return tuple(map(int,Matrix(U)*coords)),K


def optimize_line(base,V,rho,guard):
    roots=[Fraction(-x,v) for x,v in zip(base,V) if v]
    trials={0}
    for q in roots:
        floor=q.numerator//q.denominator
        trials.update(range(floor-1,floor+3))
    candidates=[]
    for s in trials:
        w=add(base,[V],[s])
        if dot(w,guard):
            candidates.append((lt.weight_price(w,rho),w,s))
    lt.need(candidates,'proper genuine guard on affine line')
    cost,w,s=min(candidates)
    return dict(cost=cost,weights=w,parameter=s)


def optimize_plane(base,basis,rho,guard,cap=100000):
    U,V=lat.gauss(basis,rho)
    a,b,c=lat.gram(U,U,rho),lat.gram(U,V,rho),lat.gram(V,V,rho)
    det=a*c-b*b
    ub=lat.gram(U,base,rho)
    vb=lat.gram(V,base,rho)
    ct=Fraction(b*ub-a*vb,det)
    incumbent=None
    def test_t(t):
        nonlocal incumbent
        shifted=add(base,[V],[t])
        roots=[Fraction(-x,u) for x,u in zip(shifted,U) if u]
        trials={0}
        for q in roots:
            f=q.numerator//q.denominator
            trials.update(range(f-1,f+3))
        for s in trials:
            w=add(shifted,[U],[s])
            if not dot(w,guard):
                continue
            rec=(lt.weight_price(w,rho),w,s,t)
            if incumbent is None or rec<incumbent:
                incumbent=rec
    for t in range(ct.numerator//ct.denominator-2,ct.numerator//ct.denominator+4):
        test_t(t)
    lt.need(incumbent,'proper genuine guard on affine plane')
    radius=isqrt(incumbent[0]**2*a//det)+1
    low=ct.numerator//ct.denominator-radius-1
    high=-((-ct.numerator)//ct.denominator)+radius+1
    if high-low+1>cap:
        return dict(verdict='envelope_too_large',envelope=high-low+1,
                    upper_cost=incumbent[0],upper_weights=incumbent[1])
    for t in range(low,high+1):
        test_t(t)
    return dict(verdict='complete',cost=incumbent[0],weights=incumbent[1],
                coordinates=incumbent[2:],envelope=high-low+1)


def test(z,bank,H,w):
    C=lt.raw_constraint(z,bank)
    A,da=lt.kernel_data(C,range(4))
    B,db=lt.kernel_data(C,range(1,5))
    UU,du=lt.kernel_data(C,range(5))
    k=min(e['u']-e['T'] for e in bank)
    R=ker.rows(z,bank,H,k)
    target=ker.mix(w,R)
    aa=[e['a']**2 for e in bank]
    rho=[sum(map(abs,ker.coeff(e,z))) for e in bank]
    images=[ker.mix(v,R) for v in A+B]
    M=[list(map(int,row)) for row in Matrix(images).T.tolist()]
    delta=ker.divisor(M)
    expanded=[row+[target[i]] for i,row in enumerate(M)]
    target_order=delta//ker.divisor(expanded)
    target=tuple(target_order*x for x in target)
    base,free=integer_particular(M,target)
    # Retain separate copies of the original coefficients in each window.
    D=[tuple(list(v)+[0]*5) for v in A]+[tuple([0]*5+list(v)) for v in B]
    emb=lambda c: tuple(sum(x*v[j] for x,v in zip(c,D)) for j in range(10))
    double=optimize_plane(emb(base),[emb(v) for v in free],rho+rho,aa+aa)
    if double['verdict']=='complete':
        ww=double['weights']
        lt.need(ker.mix(ww[:5],R)[0]+ker.mix(ww[5:],R)[0]==target[0], 'leading transport')
        lt.need(ker.mix(ww[:5],R)[1]+ker.mix(ww[5:],R)[1]==target[1], 'constant transport')
        lt.need(all(dot(c,ww[:5])==dot(c,ww[5:])==0 for c in C),'both moment kernels')
    whole=Matrix(C+[list(x) for x in zip(*R)])
    allfree,_,_=ker.kernel_Z([list(map(int,row)) for row in whole.tolist()])
    lt.need(len(allfree)==1,'full output kernel is one-dimensional')
    minimum=optimize_line(tuple(target_order*x for x in w),allfree[0],rho,aa)
    return dict(z=z,times=[e['T'] for e in bank],target=target,
                primitive_content=gcd(*target),target_order=target_order,
                Q=ar.Qfrac(target,z),original_price=lt.weight_price(w,rho),
                union_minimum=minimum,overlap_minimum=double,
                distortion=(Fraction(double['cost'],minimum['cost'])
                            if double['verdict']=='complete' else None))


def run():
    data=[]
    for z in (28,704,77032):
        H=ar.history(z,20000)
        E=[e for e in ar.exits(z,H) if e['u']-e['T']==1 and e['u']+1<len(H)]
        for i in range(min(4,len(E)-4)):
            bank=E[i:i+5]
            rec=lt.check_bank(z,bank,H)
            for tag in ('largest_distortion','best_Q'):
                w=rec[tag]['weights']
                ans=test(z,bank,H,w)
                ans['selection']=tag
                data.append(ans)
    return data
