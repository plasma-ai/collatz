"""Conditional product/deflation closure, exact certified nonnegative means.

Support-list completeness stays conditional on L7856 section 3. Every row,
membership, and optimization certificate below is checked over Q. No source
or exponent-word census is performed. Discovery uses linear programming; every returned certificate is checked exactly.
"""

import importlib.util
import os
import sys
import warnings
from fractions import Fraction as Q
from pathlib import Path

os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'
import numpy as np
from scipy.optimize import linprog, OptimizeWarning
from sympy import Matrix

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
source = (
    ROOT
    / 'wiki/theory/g0_cycles/unit_support/L7856_integer_neighbor_count/evidence/util'
)
name = '_unit_support_pell'
spec = importlib.util.spec_from_file_location(
    name, source / '__init__.py', submodule_search_locations=[str(source)]
)
pkg = importlib.util.module_from_spec(spec)
sys.modules[name] = pkg
spec.loader.exec_module(pkg)
spec = importlib.util.spec_from_file_location(
    name + '.pell_count', source / 'pell_count.py'
)
pell = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pell)


def check(ok, x):
    if not ok:
        raise AssertionError(x)


def fac(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = 1
    return out


def row(m, n, c):
    z = m * n + c
    a = 0
    while z % 2 == 0:
        z //= 2
        a += 1
    check(n > 0 and n % 2 and n % m and a > 0, (m, n, c))
    return dict(n=n, c=c, a=a, v=z)


def vector(r, S, m):
    f = fac(m * r['n'] + r['c'])
    g = fac(m * r['n'])
    return Matrix([f.get(p, 0) - g.get(p, 0) for p in S])


def member(B, t):
    try:
        x, params = B.gauss_jordan_solve(t)
    except ValueError:
        return False
    check(params.rows == 0, 'basis dependent')
    return all(z.q == 1 for z in x)


def lp(c, A, b, **kwargs):
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', OptimizeWarning)
        return linprog(
            c, A_eq=A, b_eq=b, method='highs', options={'threads': 1}, **kwargs
        )


def certify_cone(rows, S, m):
    if not rows:
        return dict(kind='empty_rows')
    primes = [p for p in S if p not in (2, m)]
    B = [[fac(r['v']).get(p, 0) - fac(r['n']).get(p, 0) for r in rows] for p in primes]
    A = B + [[1] * len(rows)]
    b = [0] * len(B) + [1]
    result = lp([0] * len(rows), np.array(A, float), b)
    if not result.success:
        # Exact Farkas witness: w . B_col >= 1 on every row.
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', OptimizeWarning)
            sep = linprog(
                [0] * len(B),
                A_ub=-np.array(B, float).T,
                b_ub=[-1] * len(rows),
                bounds=[(None, None)] * len(B),
                method='highs',
                options={'threads': 1},
            )
        check(sep.success, ('no separating certificate', rows, result.message))
        w = [Q(float(z)).limit_denominator(10**8) for z in sep.x]
        check(
            all(
                sum(w[i] * B[i][j] for i in range(len(B))) >= 1
                for j in range(len(rows))
            ),
            w,
        )
        return dict(kind='no_nonzero_nonnegative_balance', primes=primes, dual=w)
    extrema = []
    for sign in (1, -1):
        costs = [sign * r['a'] for r in rows]
        opt = lp(costs, np.array(A, float), b)
        check(opt.success, opt.message)
        x = [Q(float(z)).limit_denominator(10**8) for z in opt.x]
        y = [Q(float(z)).limit_denominator(10**8) for z in opt.eqlin.marginals]
        check(all(z >= 0 for z in x), x)
        check(
            all(sum(a * z for a, z in zip(line, x)) == rhs for line, rhs in zip(A, b)),
            x,
        )
        check(
            all(
                sum(y[i] * A[i][j] for i in range(len(A))) <= costs[j]
                for j in range(len(rows))
            ),
            y,
        )
        objective = sum(c * z for c, z in zip(costs, x))
        check(sum(a * z for a, z in zip(b, y)) == objective, (x, y))
        extrema.append(dict(mean=sign * objective, weights=x, dual=y))
    return dict(kind='balanced', rank=Matrix(B).rank(), min=extrema[0], max=extrema[1])


def closure(label, m, inputs, c=1):
    originals = [row(m, n, c) for n in inputs]
    S = sorted({2, m}.union(*(set(fac(r['n'])) | set(fac(r['v'])) for r in originals)))
    check(len(S) <= 10, (label, 'support too big', S))
    raw = pell.enumerate_support(S)
    cert = {
        t: (z['D'], z['u'], z['v'], j)
        for z in raw['certificates']
        if not z.get('excluded')
        for j, t in z['hits']
    }
    candidates = []
    for t in raw['values']:
        for sign in (1, -1):
            den = t if sign == 1 else t + 1
            if den % 2 and den % m == 0 and den % (m * m):
                candidates.append(row(m, den // m, sign))
    B = Matrix.hstack(*(vector(r, S, m) for r in originals))
    check(B.rank() == B.cols, ('dependent source generators', label))
    history = []
    while True:
        accepted = [r for r in candidates if member(B, vector(r, S, m))]
        new = []
        for r in accepted:
            t = min(m * r['n'], m * r['n'] + r['c'])
            D, x, y, j = cert[t]
            if j == 1:
                continue
            if j % 2:
                n, rem = divmod(x - r['c'], 2 * m)
                check(rem == 0, (r, x))
                child = row(m, n, r['c'])
                check(child['a'] == r['a'], (r, child))
            else:
                from math import isqrt

                z = isqrt(m * r['n'] + 1)
                sign = 1 if z % m == 1 else -1
                child = row(m, (z - sign) // m, sign)
            target = vector(child, S, m)
            if not member(B, target):
                newB = B.row_join(target)
                check(
                    newB.rank() == newB.cols,
                    ('dependent lattice refinement needed', label, child),
                )
                B = newB
                new.append(dict(parent=r, child=child, index=j))
        history.append(dict(accepted=accepted, rank=B.cols, added=new))
        if not new:
            break
    records = dict(
        name=label,
        m=m,
        c=c,
        S=S,
        originals=originals,
        neighbors=raw['count'],
        eligible=len(candidates),
        history=history,
        standing='Completeness conditional on L7856 section 3; certificates exact for displayed lists',
    )
    records['cones'] = {
        str(sign): certify_cone([r for r in accepted if r['c'] == sign], S, m)
        for sign in (1, -1)
    }
    records['full_cones'] = {
        str(sign): certify_cone([r for r in candidates if r['c'] == sign], S, m)
        for sign in (1, -1)
    }
    records['full_rows'] = candidates
    print(
        label,
        'S',
        len(S),
        'accepted',
        len(accepted),
        'cones',
        {
            s: (z['kind'], z.get('min', {}).get('mean'), z.get('max', {}).get('mean'))
            for s, z in records['cones'].items()
        },
        flush=True,
    )
    return records


def run():
    cases = [
        ('T1', 3, [1], 1),
        ('M5', 3, [5, 7], -1),
        ('M17', 3, [17, 25, 37, 55, 41, 61, 91], -1),
        ('F1', 5, [1, 3], 1),
        ('F13', 5, [13, 33, 83], 1),
        ('F17', 5, [17, 43, 27], 1),
        ('P65', 3, [65, 49], 1),
        ('P13', 3, [13, 5], 1),
        ('P31', 3, [31, 47, 71, 107], 1),
        ('P7', 3, [7, 11, 17, 13, 5], 1),
    ]
    out = []
    for case in cases:
        out.append(closure(*case))

    return out
