"""Check the dispersion exponents and the change of variables at an odd floor.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14195_dispersion_for_the_odd_floor_test/evidence/main.py
Allow a few seconds. Use exact integers and fractions with no input files.
Take 5 <= m <= 8, H_m <= 12 and a uniform real tail on (0, B) for B = 2, 512.
Use --quick for m = 5 only. These checks do not evaluate the real density,
verify the integer vectors of L14098 or test the limiting law on a miss.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import accumulate, combinations

from tools import Checker, evidence_parser


def phase(a: int, b: int) -> F:
    """Evaluate g(log2(a/b)) by reducing the ratio to [1, 2)."""
    u = F(a, b) * F(2) ** (b.bit_length() - a.bit_length())
    if u < 1:
        u *= 2
    if not 1 <= u < 2:
        raise ValueError('Mantissa outside [1, 2)')
    return u + 2 / u - 2


def check_masses(checker: Checker, m: int, bound: int, count: int) -> None:
    """Compare the positive masses indexed by partial gap sums and floor."""
    n = 3**m
    w = F(6, 7) ** m
    direct = {}
    for times in combinations(range(1, 13), m):
        h = times[-1]
        a = sum(3**i * 2 ** (h - t) for i, t in enumerate(times))
        left, right = F(a, 2**h), F(a + n * bound, 2**h)
        # The first positive odd representative determines the floor list.
        y0 = a * pow(2, -h, n) % n
        if y0 % 2 == 0:
            y0 += n
        for y in range(y0, int(right) + 1, 2 * n):
            end = y + w * (phase(y, 1) + phase(y, n))
            length = min(right, end) - max(left, y)
            if length > 0:
                # The prefix probability cancels the factor 2^h in the density.
                direct[times, y] = F(7, 2) ** m * length / (n * bound)

    inverse = {}
    clipped = []
    for x in range(1, bound, 2):
        gaps = []
        y = x
        for _ in range(m):
            z = 3 * y + 1
            g = (z & -z).bit_length() - 1
            gaps.append(g)
            y = z >> g
        times = tuple(accumulate(reversed(gaps)))
        if times[-1] > 12:
            continue
        scale = 2 ** times[-1] * F(2, 7) ** m
        width = phase(y, 1) + phase(y, n)
        limit = (bound - x) / scale
        if limit < width:
            clipped.append(x)
        if (times, y) in inverse:
            checker.check(f'Duplicate at m={m}, B={bound}, x={x}', False)
            return
        inverse[times, y] = min(width, limit) / bound

    checker.check(
        f'Positive masses at m={m}, B={bound} ({count})',
        direct == inverse and len(direct) == count,
    )
    checker.check(
        f'Clipped sources at m={m}, B={bound}',
        clipped == ([1] if bound == 2 and m <= 6 else []),
    )
    if m == 5:
        # The same prefix from 1 is clipped at 2 and uncut at 512.
        width = F(256, 243) + F(243, 128) - 1
        mass = F(7, 8) ** 5 / 2 if bound == 2 else width / 512
        checker.check(
            f'Five gaps of two ending at 1 for B={bound}',
            direct.get(((2, 4, 6, 8, 10), 1)) == mass,
        )


def main() -> int:
    """Check the exponents and compare both interval calculations."""
    args = evidence_parser('Check the odd floor substitution.').parse_args()
    checker = Checker()
    p = F('0.4531555')
    checker.check(
        'Exponent from the equal return classes',
        2 * p == F('0.906311') and (1 - p) / 2 == F('0.27342225'),
    )
    checker.check(
        'Entropy comparison for the elementary alternative',
        3**147 < 2**233
        and 233 ** (20 * 233) < 2 ** (19 * 233) * 147 ** (20 * 147) * 86 ** (20 * 86)
        and (1 - F(19, 40)) / 2 == F('0.2625'),
    )
    checker.check('The floor interval stays below one', 2 * F(6, 7) ** 5 < 1)
    counts = ((1, 207), (1, 158), (0, 105), (0, 58))
    for m, (small, large) in enumerate(counts[:1] if args.quick else counts, 5):
        check_masses(checker, m, 2, small)
        check_masses(checker, m, 512, large)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
