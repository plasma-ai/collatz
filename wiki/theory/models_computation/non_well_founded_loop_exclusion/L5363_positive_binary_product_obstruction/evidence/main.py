"""Check positive-word examples and finite parity suffix prescriptions.

Exact rational/integer arithmetic. Two matrix pairs, all words of lengths
0..8, and every suffix of length 1..4, both next parities, and 1..8
repetitions. Expected runtime: a few seconds. These finite checks do not
verify the analytic contraction-in-mean or Fourier argument.
"""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import product

from tools import Checker, evidence_parser

Matrix = tuple[tuple[Q, Q], tuple[Q, Q]]
IDENTITY: Matrix = ((Q(1), Q(0)), (Q(0), Q(1)))


def multiply(a: Matrix, b: Matrix) -> Matrix:
    return (
        (a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]),
        (a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]),
    )


def word_matrix(w: tuple[int, ...], pair: tuple[Matrix, Matrix]) -> Matrix:
    result = IDENTITY
    for bit in w:
        result = multiply(pair[bit], result)
    return result


def shortcut(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def parity_residue(parities: list[int]) -> int:
    """Construct the residue using the affine prefix formula."""
    residue, offset, odd_power = 0, 0, 1
    for j, bit in enumerate(parities):
        value = (odd_power * residue + offset) // (2**j)
        residue += ((bit - value) % 2) * 2**j
        if bit:
            odd_power *= 3
            offset = 3 * offset + 2**j
    return residue


def main() -> int:
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    t: Matrix = ((Q(1, 5), Q(2, 5)), (Q(4, 5), Q(3, 5)))
    zero_column: Matrix = ((Q(1), Q(0)), (Q(2), Q(0)))
    pairs = ((IDENTITY, t), (zero_column, t))
    words = 0
    for family, pair in enumerate(pairs):
        for length in range(9):
            for w in product((0, 1), repeat=length):
                p = word_matrix(w, pair)
                checker.check(
                    f'common positive vector {family} {w}',
                    p[0][0] + 2 * p[0][1] == 1 and p[1][0] + 2 * p[1][1] == 2,
                )
                checker.check(
                    f'positive right factor {family} {w}',
                    all(x > 0 for row in multiply(p, t) for x in row),
                )
                words += 1
    checker.check('complete matrix word coverage', words == 1022)
    reverse = multiply(t, zero_column)
    checker.check(
        'cyclic rotation is needed with a zero column',
        reverse[0][1] == reverse[1][1] == 0
        and all(x > 0 for row in multiply(zero_column, t) for x in row),
    )
    checker.check(
        'powers need not become positive',
        multiply(reverse, reverse)[0][1] == multiply(reverse, reverse)[1][1] == 0,
    )
    cases = 0
    for length in range(1, 5):
        for suffix in range(2**length):
            for parity in (0, 1):
                s = length + 1
                low = 2 * suffix + parity
                n_star = 2**s + low
                block = []
                n = n_star
                for _ in range(s):
                    block.append(n % 2)
                    n = shortcut(n)
                for repeats in range(1, 9):
                    prescribed = block * repeats
                    n = parity_residue(prescribed) + 2 ** (s + 2 + len(prescribed))
                    matched = True
                    for j, bit in enumerate(prescribed):
                        matched = matched and n % 2 == bit and n >= 2 ** (s + 2)
                        if j % s == 0:
                            matched = matched and n % 2**s == low
                        n = shortcut(n)
                    checker.check(
                        f'actual finite parity segment {length} {suffix} {parity} {repeats}',
                        matched,
                    )
                    cases += 1
    checker.check('complete parity suffix coverage', cases == 480)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
