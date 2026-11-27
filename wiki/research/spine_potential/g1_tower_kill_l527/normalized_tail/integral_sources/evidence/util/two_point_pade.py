"""Two formal expansions, one fully paid original-bank form.

H is expanded at zero; -G is the distinct formal solution at infinity.
No equality between their analytic values at different places is used.
"""

from checks import require
import json
import sys
from pathlib import Path
from flint import fmpq, fmpq_mat, fmpq_poly
from image_minima import vp
from pade import phi, pullback, monic


def build(h, n, A, multiplier=3):
    require(
        0 < A <= n and A % h == n % h == 0,
        'exact obligation: 0 < A <= n and A % h == n % h == 0',
    )
    B = n + 1 - A
    q = fmpq(multiplier, 2)
    c = lambda j: q ** (-phi(j, h))
    levels = range(1 - B, A)
    mat = fmpq_mat([[c(j - i) for i in range(n)] for j in levels])
    require(mat.det(), 'exact obligation: mat.det()')
    sol = mat.solve(fmpq_mat([[-c(j - n)] for j in levels]))
    Q = [sol[i, 0] for i in range(n)] + [fmpq(1)]
    P = [-sum((Q[i] * c(j - i) for i in range(j + 1, n + 1))) for j in range(n)]
    require(
        all(
            (sum((Q[i] * c(j - i) for i in range(j + 1))) - P[j] == 0 for j in range(A))
        ),
        'exact obligation: all((sum((Q[i] * c(j - i) for i in range(j + 1))) - P[j] == 0 for j in range(A)))',
    )
    require(
        all(
            (sum((Q[i] * c(j - i) for i in range(n + 1))) == 0 for j in range(1 - B, 0))
        ),
        'exact obligation: all((sum((Q[i] * c(j - i) for i in range(n + 1))) == 0 for j in range(1 - B, 0)))',
    )
    return (P, Q, B)


def verify_covariance(h, n, A, multiplier=3):
    P, Q, B = build(h, n, A, multiplier)
    Ps, Qs = monic(n, n, h, multiplier)
    q = fmpq(multiplier, 2)
    t = (2 * n - A) // h
    substitute = lambda cs: fmpq_poly([x * q ** (t * i) for i, x in enumerate(cs)])
    U, C = (fmpq_poly([1]), fmpq_poly([]))
    for j in range(1, t + 1):
        Rj = fmpq_poly([q ** ((j - 1) * s) for s in range(h)])
        Aj = fmpq_poly([0] * h + [q ** ((j - 1) * h)])
        C, U = (Rj + Aj * C, Aj * U)
    numerator = substitute(Ps) - C * substitute(Qs)
    quotient = numerator // U
    require(quotient * U == numerator, 'exact obligation: quotient * U == numerator')
    require(
        fmpq_poly(Q) == q ** (-t * n) * substitute(Qs),
        'exact obligation: fmpq_poly(Q) == q ** (-t * n) * substitute(Qs)',
    )
    require(
        fmpq_poly(P) == q ** (-t * n) * quotient,
        'exact obligation: fmpq_poly(P) == q ** (-t * n) * quotient',
    )
    if multiplier == 3:
        for k in (t, t + 2):
            z = pullback(P, Q, k, h)
            zs = pullback(Ps, Qs, k - t, h)
            require(
                (z['V'], z['H'], z['margin']) == (zs['V'], zs['H'], zs['margin']),
                "exact obligation: (z['V'], z['H'], z['margin']) == (zs['V'], zs['H'], zs['margin'])",
            )
    return t


def run(h, n, A):
    P, Q, B = build(h, n, A)
    t = verify_covariance(h, n, A)
    candidates = [pullback(P, Q, k, h) for k in range(-n // h - 2, 4 * n // h + 5)]
    best = max(candidates, key=lambda z: z['margin'])
    return dict(
        h=h,
        n=n,
        A=A,
        B=B,
        monic_shift=t,
        covariance_verified=True,
        best=best,
        P=list(map(str, P)),
        Q=list(map(str, Q)),
        candidates=candidates,
    )
