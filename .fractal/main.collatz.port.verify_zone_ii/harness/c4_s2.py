#!/usr/bin/env python3
"""C4: exact S2 domain checks and the four deep refutation certificates."""

from __future__ import annotations

import math
from collections import deque

from common import (
    PERIODS,
    ceil_div,
    conductor,
    format_result,
    small_coordinate,
    zone_i_value_cover,
)


WITNESSES = {5: 7, 6: 7, 7: 7, 8: 11}


def factor_two_small_domain() -> tuple[int, dict[int, int]]:
    """Compute all 3,984 small-rung S2 cells with a fresh sliding maximum."""

    cells = 0
    maximum_M: dict[int, int] = {}
    for k in (3, 4):
        coordinate = small_coordinate(k)
        maximum_M[k] = 0
        max_v = coordinate.d.bit_length() - 1
        for row in coordinate.cosets:
            depths = [0] * coordinate.period
            for t, value in enumerate(row.values):
                if value & 1:
                    depths[t] = ((coordinate.d - 1) // value).bit_length() - 1
            for W in range(1, coordinate.rho + 1):
                maxima: deque[int] = deque()
                zone_i_count = 0
                for extended in range(W):
                    depth = depths[extended]
                    while maxima and depths[maxima[-1]] <= depth:
                        maxima.pop()
                    maxima.append(extended)
                    zone_i_count += row.zone_i[extended]
                histogram = [0] * (max_v + 1)
                for start in range(coordinate.period):
                    if zone_i_count == 0:
                        histogram[depths[maxima[0] % coordinate.period]] += 1
                    if start + 1 == coordinate.period:
                        break
                    if maxima and maxima[0] == start:
                        maxima.popleft()
                    zone_i_count -= row.zone_i[start]
                    entering = start + W
                    entering_mod = entering % coordinate.period
                    zone_i_count += row.zone_i[entering_mod]
                    depth = depths[entering_mod]
                    while maxima and depths[maxima[-1] % coordinate.period] <= depth:
                        maxima.pop()
                    maxima.append(entering)
                suffix = 0
                counts = [0] * (max_v + 1)
                for v in range(max_v, 0, -1):
                    suffix += histogram[v]
                    counts[v] = suffix
                for v in range(1, max_v + 1):
                    M = counts[v]
                    bound = min(
                        coordinate.period,
                        ceil_div(coordinate.period * W, 1 << v),
                    )
                    assert M <= bound, (k, row.key, v, W, M, bound)
                    maximum_M[k] = max(maximum_M[k], M)
                    cells += 1
    assert cells == 3_984
    return cells, maximum_M


def four_deep_certificates() -> dict[int, tuple[int, int, int, int]]:
    certificates: dict[int, tuple[int, int, int, int]] = {}
    for k, x in WITNESSES.items():
        d = conductor(k)
        period = PERIODS[k]
        cover = zone_i_value_cover(k)
        assert x & 1 and math.gcd(x, d) == 1
        v = 0
        while (x << (v + 1)) < d:
            v += 1
        assert 1 <= v <= d.bit_length() - 1
        inv2 = pow(2, -1, d)
        neighborhood = (x * inv2 % d, x, 2 * x % d)
        assert all(value not in cover for value in neighborhood)
        W = 2
        bound = min(period, ceil_div(period * W, 1 << v))
        assert bound == 1 and W > bound
        certificates[k] = (x, v, W, bound)
    assert certificates == {
        5: (7, 37, 2, 1),
        6: (7, 55, 2, 1),
        7: (7, 72, 2, 1),
        8: (11, 138, 2, 1),
    }
    return certificates


def run() -> list[str]:
    cells, maxima = factor_two_small_domain()
    certificates = four_deep_certificates()
    return [
        format_result(
            "C4",
            "CORROBORATED",
            "S2 holds throughout its k=3,4 domain",
            f"a fresh cyclic sliding-maximum computation checked {cells} "
            f"(j,v,W) cells; per-rung largest observed M values={maxima}",
            "replacing the factor-two denominator 2^v by the raw denominator "
            "2^(v+1) produces known failing cells; a zero bound also fails",
        ),
        format_result(
            "C4",
            "CORROBORATED",
            "S2 fails at each k=5,6,7,8",
            f"exact certificates (x,v,W,bound)={certificates}; each has the "
            "three required Zone-II values and therefore M>=2>1",
            "using anchor x=1 at k=5 makes all three values Zone I and fails "
            "the certificate, exactly the mutation used against author gating",
        ),
    ]


if __name__ == "__main__":
    for line in run():
        print(line)
