"""Check finite inverse gap words and the incoming cycle gap in L14202.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14202_rational_poles_of_the_inverse_gap_potential/evidence/main.py
Allow a few seconds. Check all words on gaps 1 to 4 through length 5
(3 with --quick), all ternary residues at those depths, and the stated
terminal and denominator cases. Use exact integers and fractions with
no external data. The summability and classification need the proof.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser


def inverse(a: F, word: tuple[int, ...]) -> F | None:
    """Read inverse gaps until the first illegal step or the end of the word."""
    for g in word:
        a = (2**g * a - 1) / 3
        if a.denominator % 3 == 0:
            return None
    return a


def check_words(checker: Checker, depth: int) -> None:
    """Compare the trit test, forward odd returns and shifted incoming gaps."""
    count = 0
    for n in range(1, depth + 1):
        modulus = 3**n
        for word in product(range(1, 5), repeat=n):
            total = 2 ** sum(word)
            offset = 0
            for i, g in enumerate(word):
                offset = 2**g * offset + 3**i

            # Test the cylinder even when its last inverse site cannot continue.
            roots = [r for r in range(modulus) if inverse(F(r), word) is not None]
            residue = offset * pow(total, -1, modulus) % modulus
            if roots != [residue] or inverse(F(offset, total), word) != 0:
                checker.check(f'Ternary cylinder and terminal zero for {word}', False)
                return

            # Read the cycle forwards from the fixed point, measuring each gap.
            z = F(offset, total - modulus)
            x = z
            for g in reversed(word):
                previous = x
                y = 3 * x + 1
                power = y.numerator & -y.numerator
                if power != 2**g or y.denominator % 2 == 0:
                    checker.check(f'Forward odd gap for {word} at {x}', False)
                    return
                x = y / power
            if x != z or (z < 0) != (modulus > total) or inverse(z, word) != z:
                checker.check(f'Cycle closure and sign for {word}', False)
                return

            # At equality we would need a gap of zero to reach this predecessor.
            for e in range(word[0] + 2):
                gaps = [k for k in range(1, 5) if inverse(2**e * z, (k,)) == previous]
                expected = [word[0] - e] if e < word[0] else []
                if gaps != expected:
                    checker.check(f'Incoming gap for {word} shifted by {e}', False)
                    return
            count += 1
    checker.check(
        f'All {count} words through length {depth}', count == (4 ** (depth + 1) - 4) // 3
    )


def check_denominators(checker: Checker) -> None:
    """Compare long first gaps and test all legal short gaps on a signed grid."""
    count = 0
    for m, d, h, g in product(range(-31, 32, 2), (1, 5, 7), range(1, 5), range(1, 9)):
        z = F(m, d)
        x = inverse(z / 2**h, (g,))
        if g > h:
            valid = x == inverse(z, (g - h,))
        elif x is None:
            valid = (m - d * 2 ** (h - g)) % 3 != 0
        elif x == 0:
            valid = g == h and z == 1
        else:
            valid = (x.denominator & -x.denominator) == 2 ** (h - g)
        if not valid:
            checker.check(f'Denominator reduction for {(m, d, h, g)}', False)
            return
        count += 1
    checker.check('Signed first gaps at even denominators', count == 3072)
    checker.check(
        'Negative predecessor at a positive root', inverse(F(1, 5), (1,)) == F(-1, 5)
    )
    checker.check(
        'Positive dyadic prefix and negative fixed point',
        inverse(F(1, 8), (1,)) == F(-1, 4)
        and inverse(F(-1, 4), (3,)) == -1
        and inverse(F(-1), (1,)) == -1,
    )
    checker.check(
        'A legal last step can end at zero or a nonzero multiple of three',
        inverse(F(1, 2), (1,)) == 0
        and inverse(F(-2), (2,)) == -3
        and all(inverse(F(x), (g,)) is None for x in (0, -3) for g in range(1, 9)),
    )


def main() -> int:
    """Run the cylinder, cycle and denominator checks."""
    args = evidence_parser('Check rational inverse gaps.').parse_args()
    checker = Checker()
    check_words(checker, 3 if args.quick else 5)
    check_denominators(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
