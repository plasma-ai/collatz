"""Generic-specialization tests for higher cyclotomic content.

The determinant is computed in F_p[[t]]/(t^precision), q=zeta+t.
A nonzero result is an upper bound on generic cyclotomic content;
it is not an all-order content theorem.
"""

from checks import require
import json
import sys
from pathlib import Path
from flint import nmod_poly, fmpz_mat


def valuation(p, limit):
    for i, c in enumerate(p):
        if c:
            return i
    return limit


def determinant_order(mat, precision, p):
    n = len(mat)
    total = 0
    prec = precision
    for k in range(n):
        val, i, j = min(
            (
                (valuation(mat[i][j], prec), i, j)
                for i in range(k, n)
                for j in range(k, n)
            )
        )
        require(val < prec, ('insufficient precision', k, total, prec))
        if val:
            total += (n - k) * val
            prec -= val
            for a in range(k, n):
                for b in range(k, n):
                    mat[a][b] = mat[a][b].right_shift(val)
        mat[k], mat[i] = (mat[i], mat[k])
        for row in mat:
            row[k], row[j] = (row[j], row[k])
        inv = mat[k][k].inverse_series_trunc(prec)
        for a in range(k + 1, n):
            factor = (mat[a][k] * inv).truncate(prec)
            for b in range(k + 1, n):
                mat[a][b] = (mat[a][b] - factor * mat[k][b]).truncate(prec)
    return total


def run(h, n, m, p=1009, root=11, precision=100):
    require((p - 1) % m == 0, 'exact obligation: (p - 1) % m == 0')
    zeta = pow(root, (p - 1) // m, p)
    require(pow(zeta, m, p) == 1, 'exact obligation: pow(zeta, m, p) == 1')
    require(
        all((pow(zeta, j, p) != 1 for j in range(1, m))),
        'exact obligation: all((pow(zeta, j, p) != 1 for j in range(1, m)))',
    )
    q = nmod_poly([zeta, 1], p)
    top = (h + 1) * (n - 1)
    powers = {d: (q**d).truncate(precision) for d in range(1, 2 + top // h + 2)}
    A = [nmod_poly([1], p)]
    B = [nmod_poly([-1], p)]
    for j in range(1, top + 1):
        ratio = powers[1 + (j + h - 1) // h]
        A.append((A[-1] * ratio).truncate(precision))
        B.append((B[-1] * ratio - pow(2, j, p)).truncate(precision))
    vals = []
    for x in (0, 1, 7):
        mat = [
            [(A[i + h * j] * x + B[i + h * j]).truncate(precision) for j in range(n)]
            for i in range(n)
        ]
        vals.append(determinant_order(mat, precision, p))
    return dict(
        h=h,
        n=n,
        m=m,
        p=p,
        orders=vals,
        old=max(n - 2 * m, 0),
        two_branch=sum((max(n - m * (j + (j + 1) // 2), 0) for j in range(1, n + 1))),
        phase_prediction=sum(
            (max(n - m * (j + (h * j + h) // (h + 1)), 0) for j in range(1, n + 1))
        ),
    )


def independent_counterexample(p=1009, precision=40):
    """Integer modular determinant, independent of the series elimination."""
    h, n = (4, 16)
    mod = p**precision
    q = p - 1
    values = [-1]
    for j in range(1, (h + 1) * (n - 1) + 1):
        values.append(
            (pow(q, 1 + (j + h - 1) // h, mod) * values[-1] - pow(2, j, mod)) % mod
        )
    mat = fmpz_mat([[values[i + h * j] for j in range(n)] for i in range(n)])
    value = int(mat.det()) % mod
    require(value, 'exact obligation: value')
    order = 0
    while value % p == 0:
        value //= p
        order += 1
    require(order == 26, 'exact obligation: order == 26')
    return dict(
        h=h,
        n=n,
        X=0,
        q=q,
        p=p,
        modulus_exponent=precision,
        determinant_order=order,
        claimed_divisor_order=32,
        leading_unit=value % p,
    )
