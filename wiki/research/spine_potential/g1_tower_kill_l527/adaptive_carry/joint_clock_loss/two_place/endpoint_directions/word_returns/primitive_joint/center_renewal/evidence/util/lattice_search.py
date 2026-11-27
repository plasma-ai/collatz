"""Bounded positive toll-lattice search, with source and all tolls charged.

LLL is only a basis choice.  Exhaustion refers to coefficients [-2,2] in
that basis, not to all positive lattice points or all clock schedules.
"""
from pathlib import Path
from itertools import product
from math import gcd, log2
import json
import sympy as sp
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'packet_trees/evidence/util'))
from common import require

HERE = Path(__file__).resolve().parents[1] / 'output'


def lg(x):
    b = max(x.bit_length()-53, 0)
    return b+log2(x >> b)


def one(Ks, Ds):
    r = len(Ks)
    N, S = sum(Ks), sum(Ds)
    Q = 1 << N
    ns, ss = [0], [0]
    for D,K in zip(Ds,Ks):
        ns.append(ns[-1]+K)
        ss.append(ss[-1]+D)
    ai = [(1 << ns[i])*pow(3, -ss[i+1], Q) % Q for i in range(r)]
    bits = [max(1, N//40)]+[max(1, (951*K)//1000) for K in Ks]
    scales = [1 << (max(bits)-b) for b in bits]
    rows = [[Q]+[0]*r]
    for i in range(r):
        row = [-ai[i] % Q]+[0]*r
        row[i+1] = 1
        rows.append(row)
    mat = sp.Matrix([[z*s for z,s in zip(row,scales)] for row in rows])
    red = mat.lll(delta=sp.Rational(3,4))
    basis = [[int(red[i,j])//scales[j] for j in range(r+1)] for i in range(r+1)]
    require(all((int(red[i, j]) % scales[j] == 0 for i in range(r + 1) for j in range(r + 1))), 'lattice_search: all((int(red[i, j]) % scales[j] == 0 for i in range(r + 1) for j in range(r + 1)))')
    require(all(((row[0] + sum((a * c for a, c in zip(ai, row[1:])))) % Q == 0 for row in basis)), 'lattice_search: all(((row[0] + sum((a * c for a, c in zip(ai, row[1:])))) % Q == 0 for row in basis))')
    stats = dict(Ks=Ks, Ds=Ds, candidates=0, positive=0, six_units=0, floor=0,
                 envelope=0, best=None, max_entropy_ratio=None)
    ent = sum(log2(2+K+D) for K,D in zip(Ks,Ds))
    for zs in product(range(-2,3), repeat=r+1):
        if not any(zs):
            continue
        stats['candidates'] += 1
        row = [sum(zs[i]*basis[i][j] for i in range(r+1)) for j in range(r+1)]
        if min(row) <= 0:
            continue
        stats['positive'] += 1
        M, Cs = row[0], row[1:]
        if any(gcd(x,6) != 1 for x in row):
            continue
        m = M
        banks = [m]
        for D,K,C in zip(Ds,Ks,Cs):
            v = 3**D*m+C
            require(v % (1 << K) == 0, 'lattice_search: v % (1 << K) == 0')
            m = v >> K
            banks.append(m)
        if any(gcd(m,6) != 1 for m in banks):
            continue
        stats['six_units'] += 1
        floor = all(C**1000 <= 2**(951*K) for C,K in zip(Cs,Ks))
        stats['floor'] += floor
        # Exact source envelope c=0, at every prefix.
        env = all((1 << ns[i])*banks[i] <= M*3**ns[i] for i in range(1,r+1))
        stats['envelope'] += floor and env
        X = (1 << N)*m
        Ex = N-lg(M)-sum(lg(c) for c in Cs)
        score = (Ex-.01*lg(X))/ent
        if stats['max_entropy_ratio'] is None or Ex/ent > stats['max_entropy_ratio']:
            stats['max_entropy_ratio'] = Ex/ent
        if stats['best'] is None or score > stats['best']['score']:
            stats['best'] = dict(M=str(M), Cs=list(map(str,Cs)), banks=list(map(str,banks)),
                                 excess=Ex, entropy=ent, score=score,
                                 ratio=Ex/ent, floor=floor, envelope=env)
    return stats


results = []
for K in [16,32,64,128,256]:
    for kind in ['flat','ramp','alternating']:
        Ks = ([K]*4 if kind=='flat' else [K+2*i for i in range(4)] if kind=='ramp'
              else [K, K+K//2, K, K+K//2])
        Ds = [(4*k)//5 for k in Ks]
        rec = one(Ks, Ds)
        rec['kind'] = kind
        results.append(rec)
        print(json.dumps({k:v for k,v in rec.items() if k!='best'}),
              'best ratio', None if rec['best'] is None else rec['best']['ratio'], flush=True)
        (HERE/'lattice_search.json').write_text(json.dumps(results,indent=2)+'\n')
