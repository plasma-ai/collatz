"""Complete finite-budget Q optimization in a saturated double-root kernel.

The budget is the least displayed price of a nonzero three-exit double-root
row in the four exits. Exhaust the entire ellipse containing that price ball;
all scalars and both coordinates are retained. This is a finite first test,
not an occurrence theorem or a dynamical height estimate.
"""
from fractions import Fraction
from itertools import combinations
import json
from math import gcd, isqrt
from pathlib import Path
import sys

UTIL = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
sys.path.insert(0, str(UTIL))
import arithmetic as ar
import kernels as ker
import lattices as lat


def need(b, message):
    if not b:
        raise AssertionError(message)


def record(z, w, R, rho, aa):
    F = ker.mix(w, R)
    if not ker.val(F, z) or not ker.dot(w, aa):
        return None
    c = gcd(*F)
    return dict(weights=list(w), row=F, content=c, primitive=[x // c for x in F],
                Q=ar.Qfrac(F, z), primitive_precision=ar.v2(ker.val(F, z) // c),
                price=sum(abs(x) * r for x, r in zip(w, rho)),
                initial_A=ker.dot(w, aa))


def test(z, bank, H):
    n = [e['a'] * z + e['b'] for e in bank]
    aa = [e['a'] ** 2 for e in bank]
    C = lat.independent([[x*x for x in n], [e['a'] * x for e, x in zip(bank, n)]])
    K, delta, _ = ker.kernel_Z(C)
    need(len(K) == 2, 'full rank two moment kernel')
    k = bank[0]['u'] - bank[0]['T']
    need(all(e['u'] - e['T'] == k for e in bank), 'same zero length')
    R = ker.rows(z, bank, H, k)
    rho = [sum(map(abs, ker.coeff(e, z))) for e in bank]
    images = [ker.mix(w, R) for w in K]
    det = images[0][0] * images[1][1] - images[0][1] * images[1][0]
    base = []
    for js in combinations(range(4), 3):
        w, _, _ = ker.double_kernel(z, [bank[j] for j in js])
        ww = [0] * 4
        for j, x in zip(js, w):
            ww[j] = x
        rec = record(z, ww, R, rho, aa)
        if rec:
            base.append(rec)
    if not base:
        return dict(z=z, times=[e['T'] for e in bank], verdict='zero_triples')
    B = min(rec['price'] for rec in base)
    incumbent = max((rec for rec in base if rec['price'] <= B), key=lambda d:d['Q'])
    U, V = lat.gauss(K, rho)
    a, b, c = lat.gram(U, U, rho), lat.gram(U, V, rho), lat.gram(V, V, rho)
    gramdet = a*c-b*b
    tmax = isqrt(B*B*a // gramdet)
    smax = isqrt(B*B*c // gramdet)
    envelope = (2*tmax+1)*(2*smax+1)
    if envelope > 200000:
        return dict(z=z, times=[e['T'] for e in bank], verdict='envelope_too_large',
                    envelope=envelope, tmax=tmax, smax=smax)
    best = incumbent
    feasible = 0
    for t in range(-tmax, tmax+1):
        for s in range(-smax, smax+1):
            if gcd(s,t) != 1:
                continue
            w = tuple(s*u+t*v for u,v in zip(U,V))
            if sum(abs(x)*r for x,r in zip(w,rho)) > B:
                continue
            rec = record(z, w, R, rho, aa)
            if rec is None:
                continue
            feasible += 1
            if (rec['Q'], -rec['price']) > (best['Q'], -best['price']):
                best = rec
    need(best['Q'] <= z, 'fixed-seed integer consumer')
    return dict(z=z, times=[e['T'] for e in bank], k=k, verdict='complete',
                constraint_delta=delta, image_determinant=det, budget=B,
                envelope=envelope, feasible=feasible, baseline=incumbent,
                best=best, improved=best['Q'] > incumbent['Q'])


def run():
    data=[]
    for z in (28, 704, 77032, 63728128, 13816528):
        H=ar.history(z,20000)
        E=ar.exits(z,H)
        for k in (1,2,3):
            selected=[e for e in E if e['u']-e['T']==k and e['T']+k+1<len(H)]
            for j in range(min(8,len(selected)-3)):
                data.append(test(z,selected[j:j+4],H))
    wins=[x for x in data if x.get('improved')]
    return data
