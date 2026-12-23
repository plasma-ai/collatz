"""Check the local comparisons for adjacent inverse minima.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14189_direct_steps_between_adjacent_minima/evidence/main.py
Both modes take a few seconds or less and use only Python integers, fractions
and the repository harness. Both check the four replacements, defects through
two, competing paths and residue tests, including the five even input classes.
The proof supplies their use on stabilized lists of arbitrary length. No
instance of an extra cycle or escape is tested.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser

U = (-1,)
L = (-2,)
W = (*L, 4)
V = (*W, 4)


def digits(word: str) -> tuple[int, ...]:
    """Read a word of actual costs."""
    return tuple(map(int, word))


def tokens(word: str) -> tuple[int, ...]:
    """Expand zero and one into signed label increments."""
    return tuple(d for bit in word for d in (V if bit == '0' else U + V))


def price(x: int | Fraction) -> int | Fraction:
    """Evaluate R at a projected site."""
    return 3 * x - 1


def image(x: int | Fraction, word: tuple[int, ...]) -> Fraction:
    """Compose a word using only the two switches with determined offsets."""
    x = Fraction(x)
    for d in word:
        if d == -1:
            x = 6 * x - 1
        elif d == -2:
            x = 12 * x - 3
        else:
            x = (3 * x + (4 ** (d // 2) - 1) // 3) / 2**d
    return x


def pullback(word: tuple[int, ...], residue: int, bits: int) -> tuple[int, int]:
    """Find the full input class for the prescribed final low bits."""
    width = sum(word) + bits
    # The slope is 3^length / 2^sum. The input displacement is odd
    # times 2^width when the output displacement is odd times 2^bits.
    base = (residue - image(0, word)) * Fraction(2) ** sum(word) / 3 ** len(word)
    modulus = 2**width
    return base.numerator * pow(base.denominator, -1, modulus) % modulus, width


def valid_output(y: int | Fraction, bits: int) -> int:
    """Return the bit margin above the valuation, or zero on failure."""
    if y.denominator != 1 or y <= 0:
        return 0
    z = y.numerator
    v = (z & -z).bit_length() - 1
    if (v + (z >> v) // 2) % 2:
        return 0
    return bits - v


def short_paths(check: Checker) -> None:
    """Compare short actual words and list every block of small defect."""
    for actual, rival, k, b, gain in [
        ('444', '113', 7, 39, 10),
        ('445', '142', 6, -89, 330),
        ('4424', '1123', 7, 39, 10),
        ('4425', '2212', 8, -217, 906),
    ]:
        a, c = digits(actual), digits(rival)
        check.check(
            f'{actual} against {rival}',
            len(a) == len(c)
            and sum(a) - sum(c) == k
            and image(0, a) == image(Fraction(b, 2**k), c)
            and 2**k - 1 - 3 * b == gain > 0,
        )

    small = []
    for a, r in product(range(1, 4), range(5)):
        for run in product((1, 2, 4), repeat=r):
            if a == 1 and run[:2] != (2, 1)[:r]:
                continue
            word = ''.join(map(str, run))
            if '444' in word or '4424' in word:
                continue
            defect = 7 * r - 2 * sum(run) + 2 * a - 2
            if defect <= 2:
                small.append((defect, (-a, *run)))
    expected = [
        (0, U),
        (0, V),
        (1, W),
        (2, L),
        (2, (-3, 4, 4)),
        (2, L + digits('4244')),
    ]
    check.check('complete list through defect two', sorted(small) == sorted(expected))


def two_paths(check: Checker) -> None:
    """Replay each competing path that excludes a token pattern."""
    # Each row records a site ax+b at a deficit k in the label.
    start = (1, 0, 0)
    p, q, r, z = (1, 1, 0), (4, 1, 2), (16, -2, 4), (32, -10, 5)
    for before, chosen, costs, after in [
        (start, U + V, '2111', p),
        (p, V, '121', q),
        (q, V, '211', r),
        (r, U, '1', q),
        (r, V, '131', z),
    ]:
        a, b, k = before
        c, d, j = after
        route = digits(costs)
        check.check(
            f'second path with costs {costs}',
            len(route) == len(chosen)
            and j == k + sum(chosen) - sum(route)
            and all(image(a * x + b, route) == c * image(x, chosen) + d for x in (0, 1))
            and all(
                valid_output(c * y + d, 3) >= 2
                for y in ((5,) if after == p else range(1, 9))
            ),
        )

    for word, end, k, x, bits, costs, rival, a, b, y, slope, gain in [
        ('110', 1, 2, 154645, 18, '2111128', '2124242', 2, -13, 5161, 8748, 38),
        ('111', 1, 2, 48149, 17, '21111243', '11322114', 1, -1, 9641, 26244, 3),
        ('110', 0, 1, 89109, 17, '2111128', '2124242', 2, -13, 2974, 4374, 38),
    ]:
        left, right = digits(costs), digits(rival)
        ok = (
            pullback(tokens(word), end, k) == (x, bits)
            and len(left) == len(right)
            and 2 ** sum(right) == a * 2 ** sum(left)
            and a * price(x) - price(a * x + b) == gain > 0
        )
        for t in (0, 1):
            u = x + 2**bits * t
            v = a * u + b
            out = y + slope * t
            ok &= image(u, left) == image(v, right) == out and out % 2**k == end
            if not end:
                ok &= (
                    image(u, (*left[:-1], 9)) == image(v, (*right[:-1], 3)) == out // 2
                )
        check.check(f'{word} with affine end {end} modulo {2**k}', ok)

    chosen = tokens('101010')
    route = digits('21111212111111312137')
    x, bits = pullback(chosen, 5, 3)
    ok = (x, bits) == (49438472469, 36)
    ok &= (len(route), sum(route), sum(chosen[:20])) == (20, 34, 29)
    for t in (0, 1):
        u = x + 2**bits * t
        y = image(u, route)
        ok &= y == 10033911945 + 4 * 3**20 * t and y % 4 == 1
        ok &= price(image(u, chosen[:20])) - 32 * price(y) == 10
    check.check('date twenty inside 101010 with continuation', ok)


def boundaries(check: Checker) -> None:
    """Check the boundary classes and the five comparisons after L."""
    for path, end, bits, x, width in [
        (U + V, 1, 4, 405, 9),
        (U, 61, 8, 53, 7),
        (U, 381, 10, 405, 9),
        (U, 125, 8, 21, 7),
        (W + U + U + V + U, 5, 4, 125, 9),
        (W + U + U + V + U, 29, 5, 381, 10),
        (L + U + U + V, 61, 6, 61, 8),
    ]:
        check.check(
            f'input {x} modulo {2**width} for end {end} modulo {2**bits}',
            pullback(path, end, bits) == (x, width),
        )
    for a in (61, 125):
        check.check(
            f'WUU preserves {a} modulo 256', pullback(W + U + U, a, 8) == (a, 8)
        )
    for x, bits in [(13, 5), (53, 7), (149, 8), (405, 9)]:
        check.check(f'cost three at {x}', valid_output(image(x, (3,)), bits - 3) >= 2)

    for word, x, bits, costs, margin, test in [
        ('010', 164704, 18, '1111128', 3, Fraction(2347, 32768)),
        ('001010', 13265990112, 35, '11111212111111312137', 2, -2684354560),
        ('000101', 28051755488, 35, '111112121112111311', 12, -117440512),
        ('00001', 623628768, 30, '11111212111311', 12, -3670016),
        ('00000', 1663816160, 31, '11111212111311', 13, -1572864),
    ]:
        chosen = L + tokens(word)
        route = digits(costs)
        ok = pullback(chosen, 5, 3) == (x, bits) and len(route) <= len(chosen)
        y, left, least = x, bits, bits
        for d in route:
            y = image(y, (d,))
            left -= d
            least = min(least, valid_output(y, left))
        ok &= least == margin >= 2
        h = sum(route)
        if word == '010':
            offset = price(y) - Fraction(3 ** len(route) * price(x), 2**h)
            ok &= (len(route), h) == (7, 15) and offset == test < Fraction(1, 8)
        else:
            segment = chosen[: len(route)]
            selected = 2 ** sum(segment) * price(image(x, segment))
            ok &= 2**h * price(y) - selected == test < 0
        check.check(f'even input before L then {word}', ok)


def main() -> int:
    """Run the full set of finite checks in either mode."""
    evidence_parser(__doc__ or 'Check affine comparisons for minima.').parse_args()
    check = Checker()
    short_paths(check)
    two_paths(check)
    boundaries(check)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
