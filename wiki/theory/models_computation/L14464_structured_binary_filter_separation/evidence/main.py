"""Check the finite Schur exclusions and inequalities in L14464.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L14464_structured_binary_filter_separation/evidence/main.py

Both modes use the same fixed point intervals rounded outwards.
"""

from __future__ import annotations

from fractions import Fraction

from tools import Checker, evidence_parser

UNIT = 1 << 110
ONE = (UNIT, UNIT)
ZERO = (0, 0)
Interval = tuple[int, int]


def add(a: Interval, b: Interval) -> Interval:
    """Add intervals in the common scale."""
    return a[0] + b[0], a[1] + b[1]


def negate(a: Interval) -> Interval:
    """Reflect an interval around zero."""
    return -a[1], -a[0]


def mul(a: Interval, b: Interval) -> Interval:
    """Enclose all pairwise products with outward rounding."""
    products = [x * y for x in a for y in b]
    return min(products) // UNIT, -(-max(products) // UNIT)


def reciprocal(a: Interval) -> Interval:
    """Enclose reciprocals of a positive interval."""
    return UNIT**2 // a[1], -(-(UNIT**2) // a[0])


def possible(row: list[Interval]) -> bool:
    """Return false only on a necessary coefficient test."""
    while row:
        c = row[0]
        if c[0] > UNIT or c[1] < -UNIT:
            return False
        if len(row) == 1:
            return True
        den = add(ONE, negate(mul(c, c)))
        if any(x > den[1] or y < -den[1] for x, y in row[1:]):
            return False
        if den[0] <= 0:
            return True
        inv = reciprocal(den)
        out = []
        for j, a in enumerate(row[1:]):
            total = ZERO
            for k in range(j):
                total = add(total, mul(row[j - k], out[k]))
            out.append(mul(inv, add(a, mul(c, total))))
        row = out
    return True


def count(x: Interval, depth: int) -> list[int]:
    """Count all prefixes surviving the necessary tests."""
    layer = [(1, [x])]
    counts = []
    for n in range(1, depth + 1):
        new = []
        for last, row in layer:
            offset = add(mul(x, row[-1]), (-last * UNIT, -last * UNIT))
            lo, hi = mul(add((-UNIT, UNIT), negate(offset)), reciprocal(x))
            start = -(-lo // UNIT)
            if n == 1:
                start = max(start, 1)
            for u in range(start, hi // UNIT + 1):
                term = add(offset, mul(x, (u * UNIT, u * UNIT)))
                if possible([*row, term]):
                    new.append((u, [*row, term]))
        layer = new
        counts.append(len(layer))
    return counts


def main() -> int:
    """Verify the gap, factor bounds and determinant constants."""
    evidence_parser('Verify the structured cases of L14464.').parse_args()
    checker = Checker()
    center = UNIT * 243 // 128
    radius = UNIT // 10**7 + 1
    x = reciprocal((center - radius, center + radius))
    expected = [2, 5, 8, 7, 10, 9, 8, 8, 8, 8, 5, 3, 3, 2, 1, 1, 1, 1, 0]
    checker.check('Schur counts through degree 19', count(x, 19) == expected)
    # Use the tribonacci root
    # as a nonreciprocal control, bracketed at 1.83928675 to 1.83928676.
    lo, hi = 183928675, 183928676
    scale = 10**8
    poly = [v**3 - scale * v**2 - scale**2 * v - scale**3 for v in (lo, hi)]
    checker.check('cubic bracket', poly[0] < 0 < poly[1])
    y = reciprocal((UNIT * lo // scale, -(-UNIT * hi // scale)))
    checker.check('cubic survives', count(y, 8)[-1] > 0)

    lam = Fraction(243, 128)
    z = 1 / lam
    phi6 = lam**2 - lam + 1
    checker.check('three terms', lam**6 * (lam**2 - lam - 1) > 3)
    checker.check(
        'Euler product',
        (1 - z) * (1 - z**2) * (1 - z**3 / (1 - z)) > (1 - z + z**2) ** 6,
    )
    values = {}
    degrees = {}
    small = []
    for n in range(1, 201):
        value = lam**n - 1
        degree = n
        for d in range(1, n):
            if n % d == 0:
                value /= values[d]
                degree -= degrees[d]
        values[n] = value
        degrees[n] = degree
        if n >= 2 and degree <= 10:
            small.append(n)
            checker.check(f'cyclotomic at {n}', value**2 >= phi6**degree)
    checker.check('small totients', len(small) == 19)

    # The columns are slope times 1000, residual fraction times 1000,
    # and the lower bound on log2(height) per degree times 1000.
    for slope, residual, lower in (
        (4000, 320, 405),
        (7000, 775, 70),
        (7500, 845, 70),
        (8000, 912, 70),
    ):
        bound = lam ** (slope - 1000) * (lam - 1) ** (1000 - residual)
        checker.check(
            f'general factors at {slope}/1000', bound > 2 ** (lower + 7 * residual)
        )
    checker.check('without order one', lam**3000 * phi6**300 > 2**3205)
    checker.check('small degree log', 48**100 < 2 ** (12 * 47))
    checker.check('large degree log', 2401 < 2**12)
    checker.check(
        'log of e',
        Fraction(2718, 1000) ** 100 > 2**144 and Fraction(272, 100) ** 100 < 2**145,
    )
    checker.check('maximum at small slope', 86**100 < 2**643)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
