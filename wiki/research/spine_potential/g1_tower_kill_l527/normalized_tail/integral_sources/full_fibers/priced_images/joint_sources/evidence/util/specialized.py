"""Exact finite checks of specialized.

Uses the shared non-removable Checker. Finite tests do not prove cofinal price escape."""

from __future__ import annotations

from math import gcd

from flint import fmpz_mat

from .checks import ck


def epsilon(n):
    return 1 - 2 * (n.bit_count() % 2)


def run():
    bs = [14 + 2 * j for j in range(5)]
    degree = 32
    columns = [(b, h) for b in bs for h in range(degree + 1)]
    lower, upper = (2 * 25**2 + 22 * 25, 2 * 50**2 + 14 * 50)
    constant = {}
    twisted = {}
    for col, (b, h) in enumerate(columns):
        for n in range(60):
            exponent = 2 * n * n + b * n + h
            if lower <= exponent <= upper:
                constant.setdefault(exponent, [0] * len(columns))[col] = 4**n
                twisted.setdefault(exponent, [0] * len(columns))[col] = (
                    epsilon(n) * 4**n
                )
    rows = []
    for exponent in sorted(constant):
        row = constant[exponent] + twisted[exponent]
        content = gcd(*row)
        rows.append([x // content for x in row])
    full = fmpz_mat(rows)
    base = fmpz_mat([row[: len(columns)] for row in rows])
    rank0, rank = (base.rank(), full.rank())
    ck(rank - rank0 == len(columns), "rank - rank0 == len(columns)")
    for b in (14, 16, 18):
        left = {2 * n * n + b * n: 4**n for n in range(1, 80)}
        right = {b + 2 + 2 * m * m + (b + 4) * m: 4 ** (m + 1) for m in range(79)}
        ck(left == right, "left == right")
    for b in bs:
        lhs = {2 * n * n + b * n: epsilon(n) * 4**n for n in range(120)}
        rhs = {8 * m * m + 2 * b * m: epsilon(m) * 16**m for m in range(60)}
        for m in range(60):
            exponent = 8 * m * m + (2 * b + 8) * m + b + 2
            rhs[exponent] = rhs.get(exponent, 0) - 4 * epsilon(m) * 16**m
        ck(lhs == rhs, "lhs == rhs")
    b = 14
    exponent = 8 + 2 * b
    ck(epsilon(2) * 4**2 == -16, "epsilon(2) * 4 ** 2 == -16")
    ck(epsilon(1) * 4**1 == -4, "epsilon(1) * 4 ** 1 == -4")
    out = dict(
        shift_bs=bs,
        polynomial_degree=degree,
        twisted_columns=len(columns),
        theta_columns=len(columns),
        coefficient_rows=len(rows),
        theta_rank=rank0,
        total_rank=rank,
        twisted_increment=rank - rank0,
        window=[lower, upper],
        theta_recursion_verified=True,
        exact_binary_amplitude=16,
        fixed_amplitude_counterexample=dict(
            exponent=exponent, correct=-16, incorrect=-4
        ),
    )
    return out
