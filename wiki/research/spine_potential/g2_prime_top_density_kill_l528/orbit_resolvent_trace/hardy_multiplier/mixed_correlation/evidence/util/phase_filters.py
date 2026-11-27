"""Exact checks of the positive resolvent variational repair.

Floating Cholesky proposes coefficients only. Every reported upper bound is
recomputed as an exact rational quadratic form on the original graph.
"""

from phase_guard import require
from collections import Counter
from fractions import Fraction
from math import comb, factorial
import numpy as np
from scipy.linalg import solve
from flint import fmpq
from phase_pade import rule, evaluate


def dirichlet_moment(m, r):
    if r == 0:
        return 1
    return sum(
        (
            (-1) ** k * comb(2 * r, k) * comb((r - k) * m + r - 1, 2 * r - 1)
            for k in range(r)
            if (r - k) * m + r - 1 >= 2 * r - 1
        )
    )


def cycle_moment(m, r):
    return comb(2 * r, r) * dirichlet_moment(m, r)


def radial_cycle_tests():
    out = []
    for N in [16, 64, 256, 1024, 4096, 16384]:
        m = N // 2
        row = dict(N=N, orders=[])
        mu = [fmpq(cycle_moment(m, r)) for r in range(10)]
        for order in [1, 2, 4]:
            rr = rule(mu, order, 0)
            lo = evaluate(rr, fmpq(1))
            row['orders'].append(
                dict(order=order, resolvent_lower=str(lo), approx=float(lo))
            )
        out.append(row)
    b = {}
    for r in range(1, 11):
        c = Fraction(
            sum(
                ((-1) ** k * comb(2 * r, k) * (r - k) ** (2 * r - 1) for k in range(r))
            ),
            factorial(2 * r - 1),
        )
        b[r] = Fraction(comb(2 * r, r), 2 ** (2 * r - 1)) * c
    return (out, {str(k): str(v) for k, v in b.items()})


def autocor(xs):
    return Counter(
        ((j - i, xs[j] - xs[i]) for i in range(len(xs)) for j in range(len(xs)))
    )


def trial(xs, lam, L, starts, mode):
    N = len(xs)
    ac = autocor(xs)
    if mode == 'time':
        ds = [(j, 0) for j in range(-L, L + 1)]
    else:
        pos = Counter(
            (
                (h, xs[t + h] - xs[t])
                for t in starts
                if t < N
                for h in range(1, min(L, N - 1 - t) + 1)
            )
        )
        keep = sorted(
            (d for d, k in pos.items() if k >= 2), key=lambda d: (-pos[d], d)
        )[:150]
        ds = sorted({(0, 0)} | set(keep) | {(-a, -b) for a, b in keep})
    ix = ds.index((0, 0))
    n = len(ds)
    A = np.array(
        [[ac[a[0] - b[0], a[1] - b[1]] for b in ds] for a in ds], dtype=np.int64
    )
    H = np.eye(n) + float(lam) * A
    target = np.zeros(n)
    target[ix] = 1
    candidate = solve(H, target, assume_a='pos', check_finite=False)
    denominator = 1 << 40
    coeff = [round(float(v) * denominator) for v in candidate]
    norm = sum((v * v for v in coeff))
    energy = sum(
        (coeff[i] * int(A[i, j]) * coeff[j] for i in range(n) for j in range(n))
    )
    require(norm >= 0 and energy >= 0, 'norm >= 0 and energy >= 0')
    loss = Fraction(
        denominator**2 - 2 * denominator * coeff[ix] + norm, denominator**2
    ) + lam * Fraction(energy, denominator**2)
    require(0 <= loss <= 1, '0 <= loss <= 1')
    return dict(
        mode=mode,
        L=L,
        dimension=n,
        lambda_value=str(lam),
        loss_upper=str(loss),
        loss_approx=float(loss),
        coefficient_denominator=denominator,
        coefficients=coeff,
        frequencies=ds,
    )
