"""Rational-kernel spanning sublattice: no saturation claim."""

import math, json, time
from flint import fmpz_mat, fmpq_mat
from .kernel import kernel, coeffs


def fast_kernel(cs, D, L):
    A = fmpq_mat([[cs[k - j] for j in range(D + 1)] for k in range(D + 1, L)])
    R, rank = A.rref()
    piv = [next((j for j in range(D + 1) if R[i, j])) for i in range(rank)]
    free = [j for j in range(D + 1) if j not in set(piv)]
    rows = []
    for j in free:
        den = math.lcm(*(int(R[i, j].denominator) for i in range(rank)))
        q = [0] * (D + 1)
        q[j] = den
        for i, k in enumerate(piv):
            q[k] = -int(den * R[i, j])
        p = [sum((q[j] * cs[k - j] for j in range(k + 1))) for k in range(D + 1)]
        rows.append(p + q)
    return rows


CHECKER = None


def check(label, condition):
    if CHECKER is None:
        raise RuntimeError('evidence checker not initialized')
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
