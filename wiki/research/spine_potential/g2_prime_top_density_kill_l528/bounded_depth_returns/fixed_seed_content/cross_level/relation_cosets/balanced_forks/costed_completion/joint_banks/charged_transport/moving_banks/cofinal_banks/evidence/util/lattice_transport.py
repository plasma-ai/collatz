"""Exact overlap saturation and original-price distortion on five exits.

All sources are ordinary integers. Finite orbit tests do not assert DIV.
Every index is recomputed from a saturated integer kernel independently
of the determinantal formula. The transport price is minimized over all
integer decompositions into the two overlapping four-exit kernels.
"""
from fractions import Fraction
from functools import reduce
from itertools import combinations, product
import json
from math import gcd
from pathlib import Path
import sys
from sympy import Matrix

UTIL = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
sys.path.insert(0, str(UTIL))
import arithmetic as ar
import kernels as ker
import lattices as lat


def need(b, msg):
    if not b:
        raise AssertionError(msg)


def raw_constraint(z, bank):
    nn = [e['a'] * z + e['b'] for e in bank]
    return [[n*n for n in nn], [e['a']*n for e, n in zip(bank, nn)]]


def kernel_data(C, indices):
    CC = [[row[i] for i in indices] for row in C]
    basis, delta, _ = ker.kernel_Z(CC)
    embedded = []
    for v in basis:
        w = [0] * len(C[0])
        for i, x in zip(indices, v):
            w[i] = x
        embedded.append(tuple(w))
    return embedded, delta


def coordinates(basis, vectors):
    B = Matrix(basis).T
    inds = list(B.T.rref()[1])
    inv = B[inds, :].inv()
    coords = inv * Matrix(vectors).T[inds, :]
    need(B*coords == Matrix(vectors).T, 'kernel coordinates')
    need(all(v.q == 1 for v in coords), 'saturated integral coordinates')
    return [list(map(int, row)) for row in coords.tolist()]


def weight_price(w, rho):
    return sum(abs(x)*r for x,r in zip(w,rho))


def exact_split(w, left_basis, shared, rho, mleft):
    """Least price of a split of the least positive transport multiple."""
    U,V = left_basis
    gg,s,t = ar.egcd(U[0], V[0])
    need(abs(gg) == mleft, 'projection ideal on deleted column')
    if gg < 0:
        gg,s,t = -gg,-s,-t
    multiplier = mleft // gcd(mleft, w[0])
    W = tuple(multiplier*x for x in w)
    need(W[0] % gg == 0, 'least multiplier permits transport')
    scale = W[0] // gg
    initial = tuple(scale*(s*u+t*v) for u,v in zip(U,V))
    breaks = []
    for j,p in enumerate(shared):
        if p:
            breaks.extend((Fraction(-initial[j],p), Fraction(W[j]-initial[j],p)))
    tests = {0}
    for q in breaks:
        tests.update((q.numerator//q.denominator, -((-q.numerator)//q.denominator)))
    best = None
    for t0 in tests:
        left = tuple(x+t0*p for x,p in zip(initial,shared))
        right = tuple(x-y for x,y in zip(W,left))
        need(left[-1] == right[0] == 0, 'supported in overlapping windows')
        cost = weight_price(left,rho)+weight_price(right,rho)
        candidate = (cost,t0,left,right)
        if best is None or candidate < best:
            best = candidate
    return dict(multiplier=multiplier, split_price=best[0], parameter=best[1],
                left=best[2], right=best[3],
                distortion=Fraction(best[0],multiplier*weight_price(w,rho)))


def check_bank(z, bank, H, beta=1, optimize=True, alpha=3):
    C = raw_constraint(z,bank)
    A, da = kernel_data(C, range(4))
    B, db = kernel_data(C, range(1,5))
    I, di = kernel_data(C, range(1,4))
    U, du = kernel_data(C, range(5))
    need(di*du % (da*db) == 0, 'integral overlap index')
    J = di*du // (da*db)
    co = coordinates(U,A+B)
    actual_J = ker.divisor(co)
    need(J == actual_J, 'overlap index from saturated basis')
    need(gcd(J,2*alpha) == 1, 'no dyadic or multiplier-prime saturation defect')
    k = min(e['u']-e['T'] for e in bank)
    R = ker.rows(z,bank,H,k,beta)
    RA = [ker.mix(w,R) for w in A]
    RB = [ker.mix(w,R) for w in B]
    RU = [ker.mix(w,R) for w in U]
    dsum = ker.divisor(Matrix(RA+RB).T.tolist())
    dout = ker.divisor(Matrix(RU).T.tolist())
    if dout:
        need(dsum % dout == 0 and J % (dsum//dout) == 0,
             'output saturation defect divides kernel defect')
    else:
        need(dsum == 0,'degenerate output controls')
    rho = [sum(map(abs,ker.coeff(e,z,beta))) for e in bank]
    rec = dict(z=z,times=[e['T'] for e in bank],ks=[e['u']-e['T'] for e in bank],
               us=[e['u'] for e in bank],Os=[e['O'] for e in bank],
               delta_left=da,delta_right=db,delta_shared=di,delta_union=du,
               overlap_index=J, image_union_index=dout, image_sum_index=dsum,
               image_defect=(dsum//dout if dout else None))
    if not optimize:
        return rec
    reduced = Matrix([[x*r for x,r in zip(w,rho)] for w in U]).lll()
    reduced = [tuple(int(x)//r for x,r in zip(row,rho)) for row in reduced.tolist()]
    need(abs(int(Matrix(coordinates(U,reduced)).det()))==1,'unimodular price reduction')
    trials=[]
    aa=[e['a']**2 for e in bank]
    for ss in product(range(-1,2),repeat=3):
        if not any(ss):
            continue
        if next(s for s in ss if s) < 0:
            continue
        w=tuple(sum(s*v[j] for s,v in zip(ss,reduced)) for j in range(5))
        F=ker.mix(w,R)
        genuine=ker.dot(w,aa)
        value=ker.val(F,z)
        if not genuine or not value:
            continue
        split=exact_split(w,A,I[0],rho,di//da)
        need(J % split['multiplier']==0,'least transport order divides J')
        need(split['distortion']>=1,'triangle inequality')
        L,Ri=split['left'],split['right']
        need(all(ker.dot(row,L)==ker.dot(row,Ri)==0 for row in C),'split constraints')
        trials.append(dict(weights=w,row=F,content=gcd(*F),genuine=genuine,
                           Q=ar.Qfrac(F,z),price=weight_price(w,rho),**split))
    if trials:
        rec['largest_distortion']=max(trials,key=lambda r:r['distortion'])
        rec['best_Q']=max(trials,key=lambda r:(r['Q'],-r['price']))
        rec['trial_count']=len(trials)
    return rec


def main():
    records=[]
    for z in (10,28,704,77032,63728128,13816528):
        H=ar.history(z,20000)
        E=[e for e in ar.exits(z,H) if e['T']+e['u']-e['T']+1<len(H)]
        for k in (1,2,3):
            S=[e for e in E if e['u']-e['T']==k]
            for i in range(min(6,len(S)-4)):
                records.append(check_bank(z,S[i:i+5],H))
    controls=[]
    for z,p,beta in ((2,3,1),(4,3,-1),(22,5,1)):
        H=ker.generalized_history(z,500,p,beta,False)
        E=ker.generalized_exits(z,H,beta)
        for k in (1,2,3):
            S=[e for e in E if e['u']-e['T']==k and e['u']+1<len(H)]
            for i in range(min(3,len(S)-4)):
                r=check_bank(z,S[i:i+5],H,beta,False,p)
                r.update(alpha=p,beta=beta)
                controls.append(r)
    best=sorted((r for r in records if 'largest_distortion' in r),
                key=lambda r:r['largest_distortion']['distortion'],reverse=True)
    return dict(records=records,controls=controls,summary=dict(
        tested=len(records), controls=len(controls),
        nontrivial_kernel_defects=sum(r['overlap_index']>1 for r in records),
        nontrivial_image_defects=sum((r['image_defect'] or 0)>1 for r in records),
        maximum_kernel_defect=max(r['overlap_index'] for r in records),
        largest_distortions=best[:3]))



def run():
    return main()
