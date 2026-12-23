"""Check the finite bounds for first contact after repeated 110.

From the repository root run
uv run --no-sync python wiki/theory/g2_divergence/L14433_first_contact_after_repeated_110/evidence/main.py
Allow a few seconds. Both modes sum the 76-return charges for all 512
odd sources below 1024 and check the entropy comparisons exactly.
The full run tests the meeting on the first and last lifts in selected
octaves for k from 2 to 36. Use --quick to retain only k=2 and k=36.
Only tools and integer or rational arithmetic are needed. These tests
do not check unrestricted avoidance or the asymptotic fraction.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser, syr_step, t_step


def check_charge(checker: Checker) -> None:
    """Sum the squared slopes at the enlarged set of levels in the proof."""
    total = F(0)
    for y in range(1, 1024, 2):
        v = y
        duration = 0
        for _ in range(76):
            v, gap = syr_step(v)
            duration += gap
        for h in range(v.bit_length()):
            allowed = v == 1 if h == 0 else (1 << h) < v and 2 * v < (17 << h)
            if allowed:
                total += F(9**76, 4 ** (duration + h))

    coefficient = F(17, 2) ** 2 * sum(F(1, 4**i) for i in range(4))
    checker.check('Four-level coefficient', coefficient == F(24565, 256))
    checker.check(
        'Cut sum over 512 odd sources plus the integral tail',
        0 < total < total + coefficient / 2048 < F(468541, 10**7) < F(1, 20),
    )


def check_pair(d: int, k: int) -> bool:
    """Compare both paths at the cut and the first common date."""
    x, y = d, d - 9
    for i in range(3 * k):
        if x % 2 != int(i % 3 != 2):
            return False
        x, y = t_step(x), t_step(y)

    q = 3 ** (2 * k - 1) * ((d + 5) >> (3 * k))
    v, residue = divmod(q, 64)
    if residue != 15 or (x, y) != (3 * q - 5, q - 5):
        return False
    for _ in range(5):
        x, y = t_step(x), t_step(y)
    return (x, y) == (4 + 18 * v, 1 + 6 * v) and t_step(x) == t_step(y) == 2 + 9 * v


def check_octave(k: int) -> bool:
    """Take the two extreme solutions of the joint congruences."""
    p = 3 * k
    lower = 1 << max(180, 60 * k)
    binary = 1 << (p + 6)
    ternary = 3**76
    m = 15 * pow(3 ** (2 * k - 1), -1, 64) % 64
    base = (m << p) - 5
    residue = base + binary * ((1 - base) * pow(binary, -1, ternary) % ternary)
    stride = binary * ternary
    first = lower + (residue - lower) % stride
    last = 2 * lower - 1 - (2 * lower - 1 - residue) % stride
    return lower <= first < last < 2 * lower and all(
        d % ternary == 1 and d % binary == base and check_pair(d, k)
        for d in (first, last)
    )


def main() -> int:
    """Check the numerical inequalities and the two paths."""
    args = evidence_parser('Check first contact after repeated 110.').parse_args()
    checker = Checker()
    checker.check('Odd count threshold', 3**6309 < 2**10000)
    checker.check(
        'Strict entropy bound', 10000**10000 < 2**9500 * 6309**6309 * 3691**3691
    )
    checker.check('Growth through six further halvings', 9**36 > 64 * 8**36)
    check_charge(checker)
    checker.check('Binary example outside the ternary class', check_pair(5947, 2))
    indices = (2, 36) if args.quick else range(2, 37)
    checker.check(
        f'First and last in each of {len(indices)} progressions',
        all(check_octave(k) for k in indices),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
