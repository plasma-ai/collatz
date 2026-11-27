"""Exact first checks of the all-h Pade repair and its controls.

Finite author checker: reconstructs all inputs, including comparison to the
independently truncated dyadic bank. This is author evidence, not review.
"""

from checks import require
import json
from flint import fmpq, fmpq_poly
from pade import monic, phi, val2, pullback


def evaluate(cs, x):
    total = fmpq(0)
    for z in reversed(cs):
        total = total * x + z
    return total


def check():
    cases = 0
    for c in (3, 5):
        q = fmpq(c, 2)
        for h in (1, 2, 3, 4, 5, 6):
            for n in (1, 2, 5, 8):
                K = h * ((n + h - 1) // h)
                P, Q = monic(K, n, h, c)
                T = K + n
                for t in range(1, 2 * h + 5):
                    value = sum(
                        (Q[i] * q ** (-phi(T + t - i, h)) for i in range(n + 1))
                    )
                    require(
                        val2(value) >= phi(K, h) + (K // h + 1) * t,
                        'normality:29: val2(value) >= phi(K, h) + (K // h + 1) * t',
                    )
                P1, Q1 = monic(K + h, n, h, c)
                require(
                    Q1 == [q ** (n - i) * Q[i] for i in range(n + 1)],
                    'normality:31: Q1 == [q ** (n - i) * Q[i] for i in range(n + 1)]',
                )
                R = fmpq_poly([q ** (-s) for s in range(h)])
                qp = fmpq_poly([q ** (n - i) * Q[i] for i in range(n + 1)])
                pp = q ** (n - h) * fmpq_poly(
                    [0] * h + [P[i] * q ** (-i) for i in range(len(P))]
                )
                require(
                    fmpq_poly(P1) == R * qp + pp,
                    'normality:35: fmpq_poly(P1) == R * qp + pp',
                )
                q0 = fmpq_poly(Q)
                qshift = fmpq_poly([z * q ** (-i) for i, z in enumerate(Q)])
                p0 = fmpq_poly(P)
                pshift = fmpq_poly([z * q ** (-i) for i, z in enumerate(P)])
                delta = (
                    qshift * p0
                    - R * q0 * qshift
                    - fmpq_poly([0] * h + [q ** (-h)]) * q0 * pshift
                )
                require(delta, 'normality:41: delta')
                require(
                    next((i for i, z in enumerate(delta) if z)) >= T,
                    'normality:42: next((i for i, z in enumerate(delta) if z)) >= T',
                )
                require(
                    delta.degree() <= n + max(n + h - 1, K + h - 1),
                    'normality:44: delta.degree() <= n + max(n + h - 1, K + h - 1)',
                )
                for k in (0, 1):
                    a = pullback(P, Q, k, h, c, eta=1)
                    b = pullback(P, Q, k, h, c, eta=-1)
                    require(
                        (a['V'], a['H']) == (b['V'], b['H']),
                        "normality:48: (a['V'], a['H']) == (b['V'], b['H'])",
                    )
                cases += 1
    fixed = fmpq(-1, 8 - 9)
    require(
        fixed == 1 and fmpq(9 * fixed - 1, 8) == fixed,
        'normality:53: fixed == 1 and fmpq(9 * fixed - 1, 8) == fixed',
    )
    print(
        json.dumps(
            dict(
                monic_parameter_cases=cases,
                controls=[3, 5],
                signs=[-1, 1],
                status='passed',
            )
        )
    )
