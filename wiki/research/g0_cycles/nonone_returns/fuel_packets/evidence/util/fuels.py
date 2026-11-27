"""First test of full ternary-free fuel, including the unbounded reset family.

g=log2(U/(2^v2(U) 3^v3(U))) is a nonnegative second fuel.  The exact
stronger predicate M^16*(U/3^v3(U)) < 2^(32*d) avoids log tolerances.
This tests a candidate invariant; finite success does not prove it.
"""
from pathlib import Path
from itertools import product
import json, math, sys
from core import step
from algebra import data, H, C, K, c, lam, family

def val3(n):
    if n <= 0:
        raise ArithmeticError('ternary valuation requires a positive integer')
    u = 0
    while n % 3 == 0:
        n //= 3
        u += 1
    return (u, n)

def measures(s):
    d, L, p, q = s
    M = -L
    U, f, _ = data(s)
    u, S = val3(U)
    g = math.log2(S) - f
    if not (M > 0 and U > 0 and S % (1 << f) == 0 and S >= (1 << f)):
        raise ArithmeticError('positive ordinary fuel factors required')
    mu = 2 * d - math.log2(M)
    psi = mu - lam * math.log2(S)
    phi = 2 * d - math.log2(U) - lam * math.log2(S) + C[p] - c * C[q]
    exact = M ** 16 * S < 1 << 32 * d
    return dict(U=U, f=f, u=u, S=S, g=g, psi=psi, phi=phi, exact=exact)

def row_test(s, a, b, t):
    x = measures(s)
    y = measures(t)
    d, _, p, q = s
    kl = K.get((p, a), 0)
    kr = K.get((q, b), 0)
    if 2**b*y['U'] != 3*x['U'] + kl*2**d - kr:
        raise ArithmeticError('exact shifted carry identity')
    if y['U'] % 3:
        raise ArithmeticError('forward output must be divisible by three')
    el = {(0, 2): 2, (1, 2): 1}.get((p, a), 0)
    er = {(0, 2): 2, (1, 2): 1}.get((q, b), 0)
    ratio = (3 * x['U'] + kl * 2 ** d - kr) / (3 * x['U'])
    rhs = el - c * er - (1 + lam) * math.log2(ratio) + lam * math.log2(3) * (y['u'] - x['u'] - 1)
    if not abs(y['phi'] - x['phi'] - rhs) < 1e-10:
        raise ArithmeticError("Exact obligation failed: abs(y['phi'] - x['phi'] - rhs) < 1e-10")
    return rhs

def check_union(seeds):
    seen = set()
    todo = []
    for seed in seeds:
        for a, b, t in step(seed):
            if t[0] > 0 and t[1] < 0 and (t not in seen):
                seen.add(t)
                todo.append(t)
    best = (1000000000.0, None)
    bad = []
    edges = 0
    drop = (1000000000.0, None)
    while todo:
        s = todo.pop()
        m = measures(s)
        if m['psi'] < best[0]:
            best = (m['psi'], s)
        if not m['exact']:
            bad.append(s)
        for a, b, t in step(s):
            if not t[0] > 0:
                raise ArithmeticError('Exact obligation failed: t[0] > 0')
            delta = row_test(s, a, b, t)
            edges += 1
            if delta < drop[0]:
                drop = (delta, (s, a, b, t))
            if t not in seen:
                seen.add(t)
                todo.append(t)
        if not len(seen) < 2000000:
            raise ArithmeticError('Exact obligation failed: len(seen) < 2000000')
    return dict(states=len(seen), edges=edges, min_psi=best, failed_exact=bad, min_phi_step=drop)

def all_small():
    for d in range(3, 15):
        for L in range(1, (2 ** d - 1) // 3, 2):
            if 3 * L + 1 < 2 ** d:
                for p, q in product(range(4), repeat=2):
                    yield (d, L, p, q)
