"""Replay the exact dual zero-run transport and its next non-one events.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L8611_dual_zero_run_return/evidence/main.py
Runtime is a few seconds or less in the repository Python environment.
All inputs and witnesses are constructed here by exact arithmetic. The finite
ordinary-prefix sample calibrates, but does not replace, the symbolic proof.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser

OFFSETS = (0, 1, 5)
ORBIT_101 = (4, 1, 3, 1, 2, 3, 4)
VIRTUAL_Z1 = (5, 1, 1, 1, 2, 1, 1, 1)


def valuation(x: F) -> int:
    """Dyadic valuation on a nonzero rational."""
    if not x:
        raise ValueError('zero has no finite valuation')
    n, d = abs(x.numerator), x.denominator
    return (n & -n).bit_length() - (d & -d).bit_length()


def rho(word: tuple[int, ...]) -> int:
    """Complete affine numerator of a prescribed target word."""
    n = a = 0
    for e in word:
        n = 3 * n + 2**a
        a += e
    return n


def source_data(labels: tuple[int, ...]) -> tuple[int, int, int]:
    """Compose the one actual source word."""
    k = a = d = 0
    for s in labels:
        d = 3 ** (s + 2) * d + 2**a * OFFSETS[s]
        k += s + 2
        a += s + 4
    return k, a, d


def source_value(w: F, labels: tuple[int, ...]) -> F:
    """Forward source composition, without rounding."""
    k, a, d = source_data(labels)
    return (3**k * w + d) / 2**a


def branch(y: F, word: tuple[int, ...]) -> F:
    """Apply the formal affine word."""
    return (3 ** len(word) * y + rho(word)) / 2 ** sum(word)


def native_path(y: F, word: tuple[int, ...], check: Checker) -> F:
    """Check every native exponent before following the prescribed word."""
    for e in word:
        check.check('positive native target row', y > 0 and valuation(3 * y + 1) == e)
        y = (3 * y + 1) / 2**e
    return y


def output(a: int, c: int) -> tuple[int, ...]:
    """The explicit target prefix, including its final non-one event."""
    va = (1, 6, 1, 1, 1) if a == 1 else (1, 4, 2) + (2,) * (2 * a - 4) + (4, 1, 1, 1)
    return va + (1,) * 12 + (3,) + ORBIT_101 + (2, 3, 2, 1, 2 + 4 * c)


def main() -> int:
    """Check complete identities, source-integral realizations and controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    check.check('finite intercept path', native_path(F(101), ORBIT_101, check) == 1)
    check.check('finite intercept counts', (len(ORBIT_101), sum(ORBIT_101)) == (7, 18))

    for a in range(1, 5):
        for c in range(1, 65):
            prefix = (0,) * a + (2,) * 3 + (0,) * 6 + (2,) + (0,) * c
            word = output(a, c)
            k, divisions, d = source_data(prefix)
            check.check(
                'complete source and target counts',
                (k, divisions) == (2 * a + 28 + 2 * c, 4 * a + 48 + 4 * c)
                and (len(word), sum(word)) == (k - 2 * c, divisions + 1),
            )
            for w in (F(0), F(1)):
                check.check(
                    'complete affine identity',
                    branch(34 * w + 3, word) == 17 * source_value(w, prefix) / 9**c,
                )
            check.check('absorbing-row numerator', rho((2, 3, 2, 1, 2 + 4 * c)) == 1117)
            check.check(
                'complete prefix numerator',
                rho(word) == -(3 ** (k - 2 * c)) * 3 + 34 * F(d, 9**c),
            )

            for nxt in (1, 2):
                labels = (*prefix, nxt, 1, 2, 0, 1, 1, 2, 2, 0, 1, 2, 1)
                kk, aa, dd = source_data(labels)
                modulus = 2**aa
                w0 = (-dd * pow(3**kk, -1, modulus)) % modulus + modulus
                w = F(w0)
                for s in prefix:
                    w = (3 ** (s + 2) * w + OFFSETS[s]) / 2 ** (s + 4)
                    check.check(
                        'one ordinary positive source boundary',
                        w.denominator == 1 and w > 0,
                    )
                y = native_path(F(34 * w0 + 3), word, check)
                check.check(
                    'actual source divisor and target endpoint',
                    int(w) % 9**c == 0
                    and int(w) % 2 == 1
                    and y == 17 * w / 9**c
                    and y.denominator == 1
                    and int(y) % 2 == 1,
                )
                ell = valuation(y + 1)
                e = 1 + valuation(3**ell * (y + 1) / 2**ell - 1)
                yn = native_path(y, (1,) * (ell - 1) + (e,), check)
                if nxt == 1:
                    check.check(
                        'source-one exact event',
                        ell == 1 and e == valuation(51 * w + 9**c),
                    )
                    expected = (
                        e == 3 if c % 2 == 0 else e == 4 if c % 4 == 3 else e >= 5
                    )
                    wp = (3 * w + F(1, 9)) / 2
                    bp = (1 - F(17, 9 ** (c + 1))) / 2**e
                else:
                    check.check(
                        'source-two exact event',
                        ell == 2 and e == valuation(153 * w + 5 * 9**c) - 1,
                    )
                    expected = (
                        e == 2
                        if c % 2 == 0
                        else e == 3
                        if c % 4 == 3
                        else e == 4
                        if c % 8 == 5
                        else e >= 5
                    )
                    wp = (9 * w + F(5, 9)) / 4
                    bp = 5 * (1 - F(17, 9 ** (c + 1))) / 2 ** (e + 1)
                check.check('next-event residue domain', expected)
                pp = 17 * F(2) ** (1 - e) / 9**c
                check.check(
                    'internal source cut and complete intercept', yn == pp * wp + bp
                )

    check.check(
        'Z1 virtual fixed-point path',
        native_path(F(17, 45), VIRTUAL_Z1, check) == F(49, 5)
        and (len(VIRTUAL_Z1), sum(VIRTUAL_Z1)) == (8, 13),
    )
    check.check('virtual period', native_path(F(49, 5), (3, 1, 1), check) == F(49, 5))
    check.check('unpaid one-run phase', -10 + 5 * 8 - 3 * 13 == -9 and -9 != 3)

    for multiplier, forcing, initial in (
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
    ):
        value = F(initial)
        seen: set[F] = set()
        for _ in range(100):
            if value in seen:
                break
            seen.add(value)
            numerator = multiplier * value + forcing
            value = numerator / 2 ** valuation(numerator)
        check.check('native control closes', value == initial)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
