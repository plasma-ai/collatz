"""Exact first tests of endpoint carries and spatial-harmonic refinement.

All original cut/scale columns are retained by their rational linear span.
No quadrature is used, and finite quinary pd candidates are labelled as such.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import sys

HERE = Path(__file__).resolve().parent
PRODUCTS = HERE.parents[2]
BASE = PRODUCTS.parents[4]
UTIL = PRODUCTS / 'evidence/util'
sys.path.insert(0, str(UTIL))
import conditional_paths
import scale_dissipation as p
from phase_orbits import complete, full_pd, depth
from flint import fmpq_mat, ctx
ctx.threads = 1


def check(b, msg):
    if not b:
        raise AssertionError(msg)


def word_corrector(xs, t, N, a, c):
    odd = [j-t for j in range(t, N) if xs[j] % 2]
    return c * sum((F(2**q, a**(j+1)) for j, q in enumerate(odd)), F(0))


def actual_corrector(xs, t, N, a):
    m = sum(x % 2 for x in xs[t:N])
    return F(xs[N] * 2**(N-t), a**m) - xs[t]


def corrector_audit():
    checked = 0
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        for n in range(1, 50):
            xs = p.orbit(n, 19, a, c)
            for N in range(1, 18):
                for t in range(N):
                    R = actual_corrector(xs, t, N, a)
                    check(R == word_corrector(xs, t, N, a, c), 'endpoint-word identity')
                    kappa = F(a if xs[t] % 2 else 1, 2)
                    check(actual_corrector(xs, t+1, N, a) == kappa*R - (F(c, 2) if xs[t] % 2 else 0), 'one-step corrector')
                    M = (N+t)//2
                    coeff = F(2**(M-t), a**sum(x % 2 for x in xs[t:M]))
                    check(R == actual_corrector(xs, t, M, a) + coeff*actual_corrector(xs, M, N, a), 'window cocycle')
                    oN = sum(x % 2 for x in xs[:N])
                    ot = sum(x % 2 for x in xs[:t])
                    y = a**ot * 2**(N-t)
                    e = a**oN * R
                    check(e.denominator == 1, 'integer carry')
                    check(a**oN*xs[t] == xs[N]*y-e, 'carry coordinates')
                    check((e/a**ot).denominator == 1, 'divisibility uses an integer quotient')
                    checked += 1
    badxs = [101, 145]
    check(actual_corrector(badxs, 0, 1, 3) == F(-13, 3), 'nonorbit actual pullback')
    check(word_corrector(badxs, 0, 1, 3, 1) == F(1, 3), 'nonorbit word forcing mismatch')
    return {'checked_windows': checked, 'nonorbit_pullback': '-13/3', 'nonorbit_word': '1/3'}


def all_cut_bank(xs, starts, N, r0):
    # Different spatial displacements have disjoint positive-frequency support.
    # Keep every unique original row, then exact RREF independently in each block.
    by_delta = defaultdict(set)
    for K in range(2, N+1):
        for r in range(r0+1):
            fs, _, _ = p.current_features(xs[:K], starts, r)
            for f in fs:
                pos = tuple(sorted((h, d, int(c)) for (h, d), c in f.items() if h > 0))
                if pos:
                    check(len({d for h, d, c in pos}) == 1, 'original displacement grouping')
                    by_delta[pos[0][1]].add(pos)
    rows, pure, groups = [], [], []
    for d, fs in sorted(by_delta.items()):
        hs = sorted({h for f in fs for h, _, c in f})
        mat = fmpq_mat([[next((c for h0, _, c in f if h0 == h), 0) for h in hs] for f in sorted(fs)])
        rr, rank = mat.rref()
        groups.append({'delta':d, 'unique_original_rows':len(fs), 'rank':rank, 'lags':hs})
        for i in range(rank):
            pos = {(h, d): rr[i,j] for j,h in enumerate(hs) if rr[i,j]}
            rows.append({**pos, **{(-h, -d): c for (h, d), c in pos.items()}})
            if len(pos) == 1:
                pure.extend(pos)
    return rows, pure, groups
