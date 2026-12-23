"""Check the finite offset counts for spreads 8 and 24/5.

From the repository root, run
uv run --no-sync python wiki/theory/g2_divergence/div/L14350_short_rises_and_falls_at_polynomial_heights/evidence/main.py

Both modes take a few seconds or less. They use only the standard library
and the repository harness. All comparisons use integers or fractions.
The default enumerates every binary word for the four baselines of the
proof and bounds both exponents. Quick mode checks only the short blocks
for spread 24/5. Neither mode tests the asymptotic assertions.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def offsets(baseline: str) -> list[int]:
    """Compute the affine numerator for every permitted word."""
    result = []
    for bits in product((0, 1), repeat=len(baseline)):
        excess = 0
        for bit, expected in zip(bits, baseline, strict=True):
            excess += bit - int(expected)
            if excess not in (0, 1):
                break
        else:
            if excess == 0:
                ones = [i for i, bit in enumerate(bits) if bit]
                result.append(sum(2**i * 3**j for j, i in enumerate(reversed(ones))))
    return result


def cubic(values: list[int], modulus: int) -> int:
    """Sum cubes of ordered difference counts, including the diagonal."""
    counts = Counter((x - y) % modulus for x in values for y in values)
    return sum(count**3 for count in counts.values())


def check_short(chk: Checker) -> None:
    """Use ternary differences at the last block for spread 24/5."""
    for baseline, expected, moment in (('01', [1, 2], 10), ('011', [5, 7, 10], 33)):
        values = offsets(baseline)
        modulus = 3 ** baseline.count('1')
        differences = {x - y for x in values for y in values}
        chk.check(f'Offsets for {baseline}', sorted(values) == expected)
        chk.check(
            f'Distinct differences stay distinct modulo {modulus}',
            len({d % modulus for d in differences}) == len(differences),
        )
        chk.check(f'Cubic sum {moment} modulo {modulus}', cubic(values, modulus) == moment)
    chk.check('Modulo eight gives 45 for 011', cubic(offsets('011'), 8) == 45)

    # The coefficient of gamma after substitution is positive.
    chk.check('Width enclosure', 3**142 * 5**100 < 24**100 < 3**143 * 5**100)
    chk.check('Rotation enclosure', 3**630929 < 2**1000000 < 3**630930)
    chk.check('Logarithm bounds', 10**10000 < 2**33220 and 33**10000 < 2**50445)
    gamma = Fraction(369071, 1000000)
    delta = Fraction(43, 100)
    pairs = delta - gamma
    bound = ((delta - 2 * pairs) * 33220 + pairs * 50445) / 40000
    chk.check('Cubic height exponent', bound < Fraction(332752, 1000000))


def check_long(chk: Checker) -> None:
    """Read the two open phase cells at rotation increment 7/19."""
    chk.check('Rotation between the Farey neighbors', 3**7 > 2**11 and 3**5 < 2**8)
    for phase, baseline, count, moment in (
        (37, '01011011', 30, 64962),
        (35, '01011011011', 112, 4122796),
    ):
        # Units of 1/38. The forced interval is (34,38).
        word = ''
        for _ in range(11):
            wrap, phase = divmod(phase + 14, 38)
            word += str(1 - wrap)
            if phase > 34:
                break
        chk.check(f'First return with baseline {baseline}', word == baseline and phase > 34)
        values = offsets(baseline)
        length = len(baseline)
        chk.check(f'{count} words for {baseline}', len(values) == count)
        observed = cubic(values, 2**length)
        chk.check(f'Binary cubic sum for {baseline}', observed == moment, str(observed))
        chk.check(
            f'Quadratic height exponent for {baseline}',
            observed**2500 < 2 ** (4997 * length),
        )


def main() -> int:
    """Verify the short blocks and, in the full run, the long blocks."""
    args = evidence_parser(__doc__).parse_args()
    chk = Checker()
    check_short(chk)
    if not args.quick:
        check_long(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
