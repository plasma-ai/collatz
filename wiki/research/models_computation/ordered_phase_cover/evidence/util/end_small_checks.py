"""Exact native counterexample, direct invariance failure and cutoff bridge."""

from __future__ import annotations

from util import end_numerator as full
from util.core import require as req
from util.end_models import paired_decode
from util.residue_cubes import sums


def invariance():
    r, A, q, s0, M, n = 41, 65, 0, 0, 12, 8
    t, Q2, Q3 = A - r, 2**M, 3**n
    N = ((M + 1) * r + A - 1) // A
    b2, d2 = -pow(3, -1, Q2), []
    for i in range(1, N):
        z = (q + i * A) // r + s0
        b2 -= pow(3, -i - 1, Q2) * 2**z
        if 0 < (q + i * A) % r < t and z - 1 < M:
            d2.append(pow(3, -i - 1, Q2) * 2 ** (z - 1) % Q2)
    b3, d3 = 0, []
    for j in range(1, n + 1):
        z = (q - j * A) // r + s0
        co = 3 ** (j - 1) * pow(2, z, Q3) % Q3
        b3 += co
        if 0 < (q - j * A) % r < t:
            d3.append(-co * pow(2, -1, Q3) % Q3)
    L = {(b2 + x) % Q2 for x in sums(d2, Q2)}
    R = {(b3 + x) % Q3 for x in sums(d3, Q3)}
    req(all(x % 2 for x in L), 'forward parity')
    req(all(x % 3 for x in R), 'backward native residue')
    req(not ({2 * x % Q2 for x in L} & L), 'direct binary level is not invariant')
    req(not ({3 * x % Q3 for x in R} & R), 'direct ternary level is not invariant')
    return dict(
        r=r,
        A=A,
        q=q,
        s0=s0,
        M=M,
        n=n,
        left_points=len(L),
        right_points=len(R),
        T2_intersection=0,
        T3_intersection=0,
        scope='No conclusion about a possible enlarged limit model',
    )


def counterexample():
    z = full.data(13, 21)
    row = full.check(z)
    req(row['survivors'] == [11], 'native two-end relaxation has a survivor')
    req(2 ** (13 * 21 - 1) > 3 ** (13**2), 'exactly outside delta*r<1')
    req(
        paired_decode(z, z['C'] - 11 * z['D']) is None,
        'the full integer completion still fails',
    )
    return row | dict(good_cell=False, full_completion=False)


def bridge():
    req(2520 < 2**16, 'height constant')
    req(4097 * 160 == 38560 * 17, 'cutoff exponent')
    req(10**18047 > 2**59000, 'finite exclusion overlap')
    return dict(
        height_coefficient=2520,
        power_gap='17/160',
        count_prefactor_power=4096,
        period_bound_power=38560,
        certified_endpoint_lower_power=59000,
        scope='Conditional reduction; the joint-count bound is not proved',
    )
