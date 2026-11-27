"""Exact linear first tests for a nontriangular weighted-permutation accumulator.

F,T are fixed, all three ternary matrices are free nonnegative matrices
preserving the positive transient interior. No bounded coefficient box.
"""

from __future__ import annotations

import time
from fractions import Fraction

import z3


def q(x: int | Fraction) -> z3.ArithRef:
    """Embed a rational input into exact solver arithmetic."""
    return (
        z3.Q(x.numerator, x.denominator) if isinstance(x, Fraction) else z3.RealVal(x)
    )


def binary(
    permutation: tuple[int, ...],
    weights: tuple[int | Fraction, ...],
    increment: tuple[int, ...],
) -> list[list[z3.ArithRef]]:
    """Build a fixed binary accumulator with a weighted permutation block."""
    M = [[z3.RealVal(0) for _ in range(4)] for _ in range(4)]
    M[0][0] = z3.RealVal(1)
    for j in range(3):
        M[0][j + 1] = q(increment[j])
        M[permutation[j] + 1][j + 1] = q(weights[j])
    return M


def mul(
    A: list[list[z3.ArithRef]], B: list[list[z3.ArithRef]]
) -> list[list[z3.ArithRef]]:
    """Compose two four-dimensional ordinary real matrices."""
    return [
        [z3.simplify(z3.Sum([A[i][k] * B[k][j] for k in range(4)])) for j in range(4)]
        for i in range(4)
    ]


def probe() -> list[dict[str, object]]:
    """Return all 48 exact linear feasibility results and their input data."""
    records = []
    for weights in [(2, 1, Fraction(1, 2)), (Fraction(1, 2), 2, 1), (1, 1, 1)]:
        for uf in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1)]:
            for ut in [(1, 1, 1), (2, 1, 1), (1, 2, 1), (1, 1, 2)]:
                F = binary((1, 2, 0), weights, uf)
                T = binary((1, 0, 2), (Fraction(1, 2), 2, 1), ut)
                S = z3.SolverFor('QF_LRA')
                S.set(timeout=5000)
                M = {'f': F, 't': T}
                for c in 'ABC':
                    M[c] = [
                        [
                            z3.RealVal(int(i == 0)) if j == 0 else z3.Real(f'{c}{i}{j}')
                            for j in range(4)
                        ]
                        for i in range(4)
                    ]
                    S.add(*[M[c][i][j] >= 0 for i in range(4) for j in range(1, 4)])
                    S.add(*[z3.Sum(M[c][i][1:]) > 0 for i in range(1, 4)])
                for a, b, c, d in [
                    ('A', 'f', 'f', 'A'),
                    ('B', 'f', 't', 'A'),
                    ('C', 'f', 'f', 'B'),
                    ('A', 't', 't', 'B'),
                    ('B', 't', 'f', 'C'),
                    ('C', 't', 't', 'C'),
                ]:
                    L, R = mul(M[a], M[b]), mul(M[c], M[d])
                    S.add(*[L[i][j] >= R[i][j] for i in range(4) for j in range(4)])
                for c, R in [('A', T), ('B', mul(F, F)), ('C', mul(T, F))]:
                    S.add(*[z3.Sum(M[c][i][1:]) >= z3.Sum(R[i][1:]) for i in range(4)])
                S.add(*[T[0][j] >= M['C'][0][j] for j in range(4)])
                started = time.monotonic()
                res = S.check()
                row: dict[str, object] = {
                    'f_weights': [str(v) for v in weights],
                    'f_increment': uf,
                    't_increment': ut,
                    'result': str(res),
                    'seconds': time.monotonic() - started,
                }
                if res == z3.sat:
                    model = S.model()
                    row['model'] = {str(v): str(model[v]) for v in model.decls()}
                if res == z3.unknown:
                    row['reason_unknown'] = S.reason_unknown()
                records.append(row)
    return records
