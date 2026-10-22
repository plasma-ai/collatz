"""Exact author evidence for the fixed signed crossing-scalar obstruction.

Run from the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L899_crossing_flux_scalar_obstruction/evidence/main.py

Default and --quick agree. Enumerate all length-10 weight-6 and length-12
weight-7 words, check direct carries, reconstruct four conductor partitions
with integer arithmetic, then verify both incompatible Fraction thresholds.
Python and tools only; no input fetched or output written; under one second.
This finite counterexample is not an eventual phase estimate.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from tools import Checker, evidence_parser

EXPECTED = {
    13: ({1464: 18, 1465: 3}, {1464: 15, 1465: 5}),
    14: ({732: 13, 733: 1}, {732: 13, 733: 1}),
    16: ({183: 4}, {183: 7}),
    17: ({91: 3}, {91: 2, 92: 2}),
}


def carries(length: int, weight: int) -> list[int]:
    rows = [[0]]
    for i in range(length):
        new = [[] for _ in range(i + 2)]
        for k, values in enumerate(rows):
            new[k].extend(values)
            new[k + 1].extend(3 * x + 2**i for x in values)
        rows = new
    return rows[weight]


def direct(length: int, weight: int) -> list[int]:
    return [
        sum(2**i * 3**sum(w[i + 1:]) for i, bit in enumerate(w) if bit)
        for w in product((0, 1), repeat=length) if sum(w) == weight
    ]


def table(left: list[int], right: list[int], d: int, s: int) -> dict[int, int]:
    bins = 2**s
    lc = Counter(((x + 1) * bins - 1) // d for x in left)
    rc = Counter(((x + 1) * bins - 1) // d for x in right)
    result = Counter()
    for i in lc.keys() & rc.keys():
        size = (i + 1) * d // bins - i * d // bins
        result[size] += lc[i] * rc[i]
    return dict(result)


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    d, n = 2**24 - 3**14, comb(10, 6) * comb(12, 7)
    checks.check("full conductor, even-weight deep strip and product denominator",
                 d == 11994247 and n == 166320 and 7 * 14 > 4 * 24
                 and 2 * 3**14 <= 2**24)
    left, right = carries(10, 6), carries(12, 7)
    checks.check("both complete half-word laws agree with direct defining sums",
                 len(left) == 210 and len(right) == 792
                 and sorted(left) == sorted(direct(10, 6))
                 and sorted(right) == sorted(direct(12, 7)))
    checks.check("literal crossing offsets and both dilations",
                 6561 == 3**8 and 2187 == 3**7 and 2048 == 2**11
                 and 2239488 == 2**10 * 3**7 and 2 * 6794285 == d + 3**13)
    up = [(6561 * x + 2239488) % d for x in left]
    down = [(2187 * x + 6794285) % d for x in left]
    reflected = [-2048 * y % d for y in right]
    qs = {}
    for s, expected in EXPECTED.items():
        rows = (table(up, reflected, d, s), table(down, reflected, d, s))
        checks.check(f"complete occupancy tables at conductor scale {s}", rows == expected)
        qs[s] = [Fraction(d, n) * sum((Fraction(p, size) for size, p in row.items()),
                                     Fraction()) for row in rows]
    dp, dn = (qs[14][i] - qs[13][i] for i in (0, 1))
    lower = -dn / (dp - dn)
    checks.check("scale 13->14 forces the positive lower threshold",
                 dp - dn < 0 and lower == Fraction(8591495, 1075311))
    dp, dn = (qs[17][i] - qs[16][i] for i in (0, 1))
    upper = -dn / (dp - dn)
    checks.check("scale 16->17 forces the incompatible negative upper threshold",
                 dp - dn > 0 and upper == Fraction(-4187, 4323) and lower > upper)
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
