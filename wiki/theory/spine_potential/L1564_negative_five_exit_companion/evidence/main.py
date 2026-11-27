"""Exact calibration of L1564, without assuming eventual convergence."""

from __future__ import annotations

from tools import Checker, evidence_parser


def step(n: int, multiplier: int = 3, sign: int = 1) -> int:
    return (multiplier * n + sign) // 2 if n & 1 else n // 2


def depth(n: int) -> int:
    return (n & -n).bit_length() - 1


def height(n: int) -> int:
    d = depth(n + 1)
    return (1 << d) * ((n + 1) >> d) ** 9


def literal(source: int, word: str) -> tuple[int, bool, int]:
    n = source
    valid = n > 0
    minimum = height(n)
    for letter in word:
        valid = valid and (n & 1) == int(letter)
        n = step(n)
        valid = valid and n > 0
        minimum = min(minimum, height(n))
    return n, valid, minimum


def exponent9(target: int, bits: int) -> int:
    r = 0
    for k in range(3, bits):
        if pow(9, r, 1 << (k + 1)) != target % (1 << (k + 1)):
            r += 1 << (k - 3)
    return r


def affine(word: str, multiplier: int = 3, sign: int = 1) -> tuple[int, int, int]:
    odds, carry = 0, 0
    for i, letter in enumerate(word):
        if letter == '1':
            odds += 1
            carry = multiplier * carry + sign * (1 << i)
    return multiplier**odds, carry, 1 << len(word)


def main() -> int:
    evidence_parser(__doc__ or '').parse_args()
    checker = Checker()
    checker.check('integer height constants', 9**8 > 2 * 8**8 and 3**9 > 2**10)
    checker.check(
        'independently composed affine pair',
        affine('10001') == (9, 19, 32) and affine('01100') == (9, 10, 32),
    )
    for r in range(3, 130, 2):
        n, m, z = 8**r - 5, 4**r - 1, (9**r - 5) // 4
        left = literal(n, '110' * r + '00')
        right = literal(m, '1' * (2 * r) + '00')
        checker.check(
            f'paid original companion r={r}',
            left[:2] == (z, True)
            and right[:2] == (z + 1, True)
            and height(m) == 2 ** (2 * r) < height(n)
            and (n + 1) // 4 % 27 in (1, 19, 10),
        )
    for r in (11, 27, 43, 59, 75, 171, 267, 363, 747):
        n, m = 8**r - 5, 4**r - 1
        left = literal(n, '110' * r + '0010001')
        right = literal(m, '1' * (2 * r) + '0001100')
        expected = (9 ** (r + 1) + 31) // 128
        checker.check(
            f'literal complete join r={r}',
            left[:2] == right[:2] == (expected, True) and height(m) < height(n),
        )
        if r >= 75 and (r - 75) % 96 == 0:
            checker.check(
                f'no original saving and old-cell exclusion r={r}',
                left[2] == height(n) and depth(n + 1) == 2 and n % 216 == 75,
            )
    negative_left = {-7, -10, -5}
    negative_right = {-6, -3, -4, -2, -1}
    checker.check(
        'negative template separation',
        {x % 16 for x in negative_left}.isdisjoint(x % 16 for x in negative_right)
        and all(step(x) in negative_left for x in negative_left)
        and all(step(x) in negative_right for x in negative_right),
    )
    for limit in range(33):
        bits = limit + 6
        r = exponent9(-23, bits)
        modulus = 1 << (limit + 4)
        x, y = modulus - 7, modulus - 6
        nx, ny = -7, -6
        valid = r >= 3 and r % 2 == 1 and pow(9, r, 1 << bits) == (-23) % (1 << bits)
        lx, ly = [], []
        for _ in range(limit + 1):
            valid = valid and (x - nx) % 16 == (y - ny) % 16 == 0
            lx.append(x % 16)
            ly.append(y % 16)
            x, y, nx, ny = step(x), step(y), step(nx), step(ny)
        checker.check(
            f'exponent lift and all cross-time shadows L={limit}',
            valid and set(lx).isdisjoint(ly),
        )
    for multiplier, sign in ((3, -1), (5, 1)):
        slope, ca, den = affine('10001', multiplier, sign)
        slope_b, cb, den_b = affine('01100', multiplier, sign)
        checker.check(
            f'native affine pair control a={multiplier}, sign={sign}',
            slope == slope_b and den == den_b and ca != slope_b + cb,
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
