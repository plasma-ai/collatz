"""Exact data-dependent row-source annihilators, including their full cost."""

from __future__ import annotations

from math import gcd, lcm

from flint import fmpq, fmpq_mat
from util.common import verify


def bit(j, tape):
    return 0 if tape == 'periodic' else j.bit_count() % 2


def depth(j, tape):
    return 1 + (j + 2) // 3 + bit(j, tape)


def source(i, c, tape, a=3):
    q = fmpq(a, 2)
    j = 3 * i + c
    return (
        2**j
        + 2 ** (j - 1) * q ** depth(j, tape)
        + 2 ** (j - 2) * q ** (depth(j, tape) + depth(j - 1, tape))
    )


def vp(n, p):
    n = abs(int(n))
    if not n:
        return None
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def nullspace_rows(matrix):
    rref, rank = matrix.rref()
    cols = matrix.ncols()
    pivots = [next((j for j in range(cols) if rref[i, j])) for i in range(rank)]
    output = []
    for free in range(cols):
        if free in pivots:
            continue
        vector = [fmpq(int(j == free)) for j in range(cols)]
        for i, pivot in enumerate(pivots):
            vector[pivot] = -rref[i, free]
        output.append(vector)
    return (rank, output)


def analyze(n, tape, a=3):
    target = 2 * n + 3
    for order in range(1, n + 2):
        matrix = fmpq_mat(
            [
                [source(target - r, c, tape, a) for r in range(order + 1)]
                for c in range(n)
            ]
        )
        rank, kernel = nullspace_rows(matrix)
        candidate = next((v for v in kernel if v[0]), None)
        if candidate is None:
            continue
        denominator = lcm(*(int(c.denominator) for c in candidate))
        integers = [int(c * denominator) for c in candidate]
        content = gcd(*integers)
        integers = [c // content for c in integers]
        if integers[0] < 0:
            integers = [-c for c in integers]
        verify(
            all(
                (
                    sum(
                        (
                            f * source(target - r, c, tape, a)
                            for r, f in enumerate(integers)
                        )
                    )
                    == 0
                    for c in range(n)
                )
            ),
            'adaptive: all((sum((f * source(target - r, c, tape, a) for r, f in enumerate(integers))) == 0 for c in range(n)))',
        )
        source_gain = min(
            (
                vp(f, a)
                + sum((depth(3 * (target - r) + c - k, tape) for k in range(3)))
                for r, f in enumerate(integers)
                if f
                for c in range(n)
            )
        )
        return dict(
            n=n,
            tape=tape,
            a=a,
            row=target,
            order=order,
            rank=rank,
            coefficient_H=sum(map(abs, integers)).bit_length(),
            leading_v_a=vp(integers[0], a),
            source_gain=source_gain,
            monic_cost_H=sum(map(abs, integers)).bit_length()
            - abs(integers[0]).bit_length(),
        )
    raise ArithmeticError('no data-dependent annihilator')
