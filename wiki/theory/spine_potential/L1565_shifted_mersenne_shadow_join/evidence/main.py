"""Exact L1565 word, original-height and finite-shadow calibration."""

from __future__ import annotations

from tools import Checker, evidence_parser


def step(n: int) -> int:
    """Apply one shortcut step to a positive integer."""
    return (3 * n + 1) // 2 if n & 1 else n // 2


def height(n: int) -> int:
    """Compute the exact original-budget height J."""
    z = n + 1
    d = (z & -z).bit_length() - 1
    return (1 << d) * (z >> d) ** 9


def follow(n: int, word: str) -> tuple[int, bool, int]:
    """Return endpoint, literal-word validity and minimum visited J."""
    valid = n > 0
    minimum = height(n)
    for bit in word:
        valid = valid and n % 2 == int(bit)
        n = step(n)
        valid = valid and n > 0
        minimum = min(minimum, height(n))
    return n, valid, minimum


def affine(word: str, a: int = 3, b: int = 1) -> tuple[int, int, int]:
    """Compose the word's numerator slope, carry and denominator."""
    slope, carry = 1, 0
    for i, bit in enumerate(word):
        if bit == '1':
            slope *= a
            carry = a * carry + b * (1 << i)
    return slope, carry, 1 << len(word)


def exponent9(target: int, bits: int) -> int:
    """Lift an exponent of nine one binary digit at a time."""
    r = 0
    for j in range(3, bits):
        if pow(9, r, 1 << (j + 1)) != target % (1 << (j + 1)):
            r += 1 << (j - 3)
    return r


def main() -> int:
    """Replay every declared finite calibration without cached inputs."""
    evidence_parser(__doc__ or '').parse_args()
    checker = Checker()
    left_word, right_word = '00101101', '00001100'
    checker.check(
        'suffix affine rows and equal carry',
        affine(left_word) == (81, 476, 256)
        and affine(right_word) == (9, 80, 256)
        and -5 * 81 + 476 == -9 + 80 == 71,
    )
    for p in range(256):
        x, y = p + 256 - 5, 9 * (p + 256) - 1
        left, right = follow(x, left_word), follow(y, right_word)
        checker.check(
            f'complete suffix guard P={p} mod256',
            (left[1] and right[1]) == (p == 233)
            and (not (left[1] and right[1]) or left[0] == right[0]),
        )
    exponents = sorted(
        {13 + 32 * j for j in range(12)} | {13 + 256 * j for j in range(1, 7)}
    )
    for r in exponents:
        n, m, p = 8**r - 5, 2 ** (2 * r + 2) - 1, 9**r
        left = follow(n, '110' * r + left_word)
        right = follow(m, '1' * (2 * r + 2) + right_word)
        checker.check(
            f'complete positive paid words r={r}',
            left[:2] == right[:2] == ((81 * p + 71) // 256, True)
            and (81 * p + 71) % 256 == 0
            and height(m) == 2 ** (2 * r + 2) < height(n),
        )
        if r % 256 == 13 and r >= 80:
            checker.check(f'no original-prefix saving r={r}', left[2] == height(n))
    for bits in range(8, 49):
        r = exponent9(-23, bits)
        checker.check(
            f'long-shadow exponent lies in repaired cylinder bits={bits}',
            r % 32 == 13 and pow(9, r, 1 << bits) == (-23) % (1 << bits),
        )
    checker.check(
        'height constants and stronger exponent cylinder',
        9**8 > 2 * 8**8 and pow(9, 13, 2048) == 2025 and pow(9, 256, 2048) == 1,
    )
    for a, b, constants in ((3, -1, (-881, -89)), (5, 1, (-1937, 87))):
        sl, cl, dl = affine(left_word, a, b)
        sr, cr, dr = affine(right_word, a, b)
        checker.check(
            f'native affine control a={a},b={b}',
            sl == a * a * sr
            and dl == dr == 256
            and (-5 * sl + cl, -sr + cr) == constants
            and constants[0] != constants[1],
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
