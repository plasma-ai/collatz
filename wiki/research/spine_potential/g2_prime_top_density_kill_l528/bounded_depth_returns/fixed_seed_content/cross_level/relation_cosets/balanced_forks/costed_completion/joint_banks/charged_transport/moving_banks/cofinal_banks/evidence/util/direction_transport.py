"""Charge a primitive direction over ALL nonzero integer output scalars.

This repairs fixed-raw-output transport, where a larger scalar can have a
cheaper integral preimage. A saturated homogeneous direction constraint
retains every scalar. Exact low-dimensional price-ball scans are bounded
and report a skip if their enclosure is too large.
"""
from fractions import Fraction
from itertools import product
from math import gcd,isqrt
import json
from pathlib import Path
from sympy import Matrix
import lattice_transport as lt
ar,ker,lat=lt.ar,lt.ker,lt.lat


def mix_basis(basis,ss):
    return tuple(sum(s*v[i] for s,v in zip(ss,basis)) for i in range(len(basis[0])))


def minimum(basis,rho,guards,cap=100000):
    weighted=Matrix([[x*r for x,r in zip(w,rho)] for w in basis]).lll()
    lt.need(all(int(x)%r==0 for row in weighted.tolist() for x,r in zip(row,rho)),
            'weighted reduction preserves divisibility')
    B=[tuple(int(x)//r for x,r in zip(row,rho)) for row in weighted.tolist()]
    lt.need(abs(int(Matrix(lt.coordinates(basis,B)).det()))==1,
            'full primitive-direction kernel retained')
    m=len(B)
    lt.need(m in (2,3),'supported rank')
    lt.need(all(any(ker.dot(w,g) for w in B) for g in guards),
            'both forbidden hyperplanes are proper')
    best=None
    tested=0
    def consider(ss):
        nonlocal best,tested
        w=mix_basis(B,ss)
        if any(not ker.dot(w,g) for g in guards):
            return
        tested+=1
        candidate=(lt.weight_price(w,rho),w,tuple(ss))
        if best is None or candidate<best:
            best=candidate
    for ss in product(range(-1,2),repeat=m):
        consider(ss)
    lt.need(best,'two proper forbidden hyperplanes')
    C=best[0]
    G=Matrix([[lat.gram(u,v,rho) for v in B] for u in B])
    gi=G.inv()
    scanned=0
    a=int(G[0,0])
    if m==2:
        bound=isqrt(int(Fraction(C*C)*Fraction(gi[1,1])))+1
        if 2*bound+1>cap:
            return dict(verdict='envelope_too_large',envelope=2*bound+1,upper_cost=C)
        pairs=[(t,) for t in range(-bound,bound+1)]
    else:
        n3max=isqrt(int(Fraction(C*C)*Fraction(gi[2,2])))+1
        n2max=isqrt(int(Fraction(C*C)*Fraction(gi[1,1])))+1
        if (2*n3max+1)*(2*n2max+1)>cap:
            return dict(verdict='envelope_too_large',envelope=(2*n3max+1)*(2*n2max+1),
                        upper_cost=C)
        pairs=product(range(-n2max,n2max+1),range(-n3max,n3max+1))
    for tail in pairs:
        scanned+=1
        rest=mix_basis(B[1:],tail)
        roots=[Fraction(-v,u) for v,u in zip(rest,B[0]) if u]
        ss={0}
        for q in roots:
            f=q.numerator//q.denominator
            ss.update(range(f-2,f+4))
        for s in ss:
            consider((s,)+tuple(tail))
    return dict(verdict='complete',cost=best[0],weights=best[1],
                coordinates=best[2],envelope=scanned,tested=tested)


def test(z,bank,H,w):
    C=lt.raw_constraint(z,bank)
    A,_=lt.kernel_data(C,range(4))
    B,_=lt.kernel_data(C,range(1,5))
    k=min(e['u']-e['T'] for e in bank)
    R=ker.rows(z,bank,H,k)
    F=ker.mix(w,R)
    g=gcd(*F)
    primitive=tuple(x//g for x in F)
    relation=[r[0]*F[1]-r[1]*F[0] for r in R]
    union_basis,_,_=ker.kernel_Z(lat.independent(C+[relation]))
    aa=[e['a']**2 for e in bank]
    ev=[ker.val(r,z) for r in R]
    rho=[sum(map(abs,ker.coeff(e,z))) for e in bank]
    whole=minimum(union_basis,rho,[aa,ev])
    D=[tuple(list(v)+[0]*5) for v in A]+[tuple([0]*5+list(v)) for v in B]
    rel=[ker.dot(v,relation+relation) for v in D]
    free,_,_=ker.kernel_Z(lat.independent([rel]))
    overlap_basis=[mix_basis(D,ss) for ss in free]
    overlap=minimum(overlap_basis,rho+rho,[aa+aa,ev+ev])
    for rec,rows,genuine in ((whole,R,aa),(overlap,R+R,aa+aa)):
        if rec['verdict']=='complete':
            row=ker.mix(rec['weights'],rows)
            lt.need(row[0]*F[1]==row[1]*F[0],'same full primitive direction')
            lt.need(ker.val(row,z)!=0 and ker.dot(rec['weights'],genuine)!=0,'both guards')
            rec.update(row=row,content=gcd(*row),Q=ar.Qfrac(row,z))
    ratio=(Fraction(overlap['cost'],whole['cost']) if
           whole['verdict']==overlap['verdict']=='complete' else None)
    return dict(z=z,times=[e['T'] for e in bank],primitive=primitive,
                original_Q=ar.Qfrac(F,z),union_minimum=whole,
                overlap_minimum=overlap,distortion=ratio)


def run():
    data=[]
    for z in (28,704,77032):
        H=ar.history(z,20000)
        E=[e for e in ar.exits(z,H) if e['u']-e['T']==1 and e['u']+1<len(H)]
        for i in range(min(4,len(E)-4)):
            bank=E[i:i+5]
            rec=lt.check_bank(z,bank,H)
            for tag in ('largest_distortion','best_Q'):
                result=test(z,bank,H,rec[tag]['weights'])
                result['selection']=tag
                data.append(result)
    return data
