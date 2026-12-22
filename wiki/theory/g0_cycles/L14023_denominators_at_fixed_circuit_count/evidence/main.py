"""Check the extremal families and the effect of changing the cut.

Run from the claim folder with uv run --no-sync python evidence/main.py.
Uses the standard library and repository tools. Expect a few seconds or
less. Full checks use A through 128, a through 512, k through 64 and m
through 16. With --quick use 16, 20, 8 and 4 instead. The checks exercise
finite identities only. They do not verify the asymptotic argument.
"""

from __future__ import annotations

from math import gcd

from tools import Checker, evidence_parser

Word = tuple[tuple[int, int], ...]


def affine(word: Word) -> tuple[int, int, int]:
    """Return the conductor, numerator and reduced denominator by iteration."""
    scale, slope, offset = 1, 1, 0
    for odd, even in word:
        for _ in range(odd):
            offset = 3 * offset + scale
            slope *= 3
            scale *= 2
        scale <<= even
    delta = scale - slope
    return delta, offset, abs(delta) // gcd(delta, offset)


def positive(exponent: int) -> bool:
    """Test the positive three-circuit family of Section 6."""
    x = 2**exponent
    gap = exponent - 1
    delta, rho, q = affine(((2, gap), (1, 2 * gap), (1, gap)))
    rest = (x - 3) * (x * x + 9)
    return (
        delta == x**4 - 81 > 0
        and rho == (x + 3) * (x * x - 3 * x + 15)
        and rest % q == 0
        and rest <= 65 * q
    )


def negative(a: int) -> bool:
    """Test the negative three-circuit family of Section 6."""
    u, v = 3 ** (a + 2), 2 ** (a + 6)
    delta, rho, q = affine(((1, 4), (a, 3), (a + 3, 1)))
    return (
        delta == v * v - u * u < 0
        and rho == (u + v) * (11 * u - v // 2)
        and (u - v) % q == 0
        and u - v <= 7 * q
    )


def rotate(word: Word) -> bool:
    """Clear the powers of three in the change of cut from Section 1."""
    delta, rho, q = affine(word)
    other, rotated, denominator = affine(word[1:] + word[:1])
    odd, even = word[0]
    return (
        delta == other
        and q == denominator
        and (rotated << (odd + even)) == 3**odd * rho + (3**odd - 2**odd) * delta
    )


def main() -> int:
    """Run both signs and compare the cuts at all three boundaries."""
    args = evidence_parser(__doc__).parse_args()
    a_max, b_max, k_max, m_max = (16, 20, 8, 4) if args.quick else (128, 512, 64, 16)
    if args.quick:
        print(
            'Quick mode checks A through 16, a through 20, k through 8 and m through 4.'
        )
    chk = Checker()
    chk.check(
        'Positive primitive triples', all(positive(a) for a in range(2, a_max + 1))
    )
    chk.check(
        'Negative primitive triples', all(negative(b) for b in range(5, b_max + 1))
    )
    for first_odd in (True, False):
        label = 'one odd' if first_odd else 'one even'
        chk.check(
            f'Repeated circuits with {label} step',
            all(
                affine(word * m)[2] == abs(affine(word)[0])
                for k in range(2, k_max + 1)
                for word in [((1, k),) if first_odd else ((k, 1),)]
                for m in range(1, m_max + 1)
            ),
        )
    chk.check(
        'All cyclic cuts of the triples',
        all(
            rotate(word[i:] + word[:i])
            for k in range(5, b_max + 1)
            for word in [((2, k), (1, 2 * k), (1, k)), ((1, 4), (k, 3), (k + 3, 1))]
            for i in range(3)
        ),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
