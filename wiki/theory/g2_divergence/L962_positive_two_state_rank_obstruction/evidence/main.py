"""Exact controls for the positive two-state ordinary-matrix obstruction.

From the repository root: uv run --no-sync python <this path>.
Check every periodic multiplier loop at odd lengths 1,3,5,7,9;
its actual positive realization at 0,1,2 repetitions; two literal
matrix-rank increases; and a 64-macro common-eigenvector control.
Integer arithmetic only, standard library and tools. No solver,
eigenvalue approximation or files written. Full and quick scopes
coincide; expected runtime a few seconds. The uniform real-parameter
obstruction is proved in the adjacent prose, not by this finite grid.
"""

from __future__ import annotations

from math import gcd

from tools import Checker, evidence_parser

Matrix = tuple[tuple[int, int], tuple[int, int]]


def bits(value: int, width: int) -> tuple[int, ...]:
    """Keep exactly width low-first bits, including internal zeroes."""
    if width < 1 or not 0 <= value < 1 << width:
        raise ValueError('invalid fixed-width block')
    return tuple((value >> i) & 1 for i in range(width))


def number(word: tuple[int, ...]) -> int:
    """Decode a literal low-first word."""
    if any(bit not in (0, 1) for bit in word):
        raise ValueError('not a binary word')
    return sum(bit << i for i, bit in enumerate(word))


def transduce(carry: int, word: tuple[int, ...]) -> tuple[int, tuple[int, ...]]:
    """Multiply a finite block by nine with the specified incoming carry."""
    output = []
    for bit in word:
        value = 9 * bit + carry
        output.append(value % 2)
        carry = value // 2
    return carry, tuple(output)


def segment(length: int, value: int, repeats: int) -> tuple:
    """Embed one multiplier loop between fixed positive boundaries."""
    divisor = (1 << length) - 1
    if not 0 <= value < divisor or repeats < 0:
        raise ValueError('invalid periodic loop')
    carry = 9 * value // divisor
    reach = bits((16 * carry + 8) // 9, 4)
    middle = (0,) * 4 + reach + bits(value, length) * repeats + (0,) * 4 + (1,) * 4
    final, emitted = transduce(8, middle)
    incoming = bits(251, 8) + middle
    outgoing = bits(27, 5) + emitted + bits(final, final.bit_length())
    return number(incoming), number(outgoing), incoming, outgoing, final


def shortcut(value: int) -> int:
    """Apply the actual positive shortcut map."""
    return (3 * value + 1) // 2 if value % 2 else value // 2


def valid_segment(n: int, y: int, incoming: tuple, outgoing: tuple) -> bool:
    """Check all guards and both canonical positive boundaries independently."""
    if not incoming or not outgoing or incoming[-1] != 1 or outgoing[-1] != 1:
        return False
    if number(incoming) != n or number(outgoing) != y:
        return False
    current = n
    for parity in (1, 1, 0):
        if current <= 1 or current % 2 != parity or current % 8 == 7:
            return False
        current = shortcut(current)
    return (
        current == y == (9 * n + 5) // 8
        and n % 32 == y % 32 == 27
        and len(outgoing) == len(incoming) + 1
        and n.bit_length() == len(incoming)
        and y.bit_length() == len(outgoing)
    )


def product(left: Matrix, right: Matrix) -> Matrix:
    """Multiply two ordinary integer matrices."""
    return (
        (
            left[0][0] * right[0][0] + left[0][1] * right[1][0],
            left[0][0] * right[0][1] + left[0][1] * right[1][1],
        ),
        (
            left[1][0] * right[0][0] + left[1][1] * right[1][0],
            left[1][0] * right[0][1] + left[1][1] * right[1][1],
        ),
    )


def word_product(word: tuple[int, ...], pair: tuple[Matrix, Matrix]) -> Matrix:
    """Read an entire word without omitting its boundary digits."""
    result = ((1, 0), (0, 1))
    for bit in word:
        result = product(result, pair[bit])
    return result


def trace(value: Matrix) -> int:
    """Return the exact trace."""
    return value[0][0] + value[1][1]


def determinant(value: Matrix) -> int:
    """Return the exact determinant."""
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def rank(word: tuple[int, ...], pair: tuple[Matrix, Matrix]) -> int:
    """Use positive unit boundary vectors and the length maximum."""
    return max(len(word), sum(map(sum, word_product(word, pair))))


def main() -> int:
    """Replay finite controls and propagate every failed obligation."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    loops = permutations = boundaries = True
    count = segments = 0
    for length in (1, 3, 5, 7, 9):
        divisor = (1 << length) - 1
        images = set()
        for value in range(divisor):
            carry, emitted = divmod(9 * value, divisor)
            loops &= transduce(carry, bits(value, length)) == (
                carry,
                bits(emitted, length),
            )
            images.add(emitted)
            count += 1
            for repeats in (0, 1, 2):
                n, y, wi, wo, final = segment(length, value, repeats)
                boundaries &= final == 8 and valid_segment(n, y, wi, wo)
                segments += 1
        permutations &= gcd(9, divisor) == 1 and images == set(range(divisor))
    check.check('all 677 exact odd-length multiplier loops', loops and count == 677)
    check.check(
        'multiplication by nine permutes each complete odd-length grid', permutations
    )
    check.check(
        '2031 actual guarded segments retain both boundaries and the full flush',
        boundaries and segments == 2031,
    )

    general = (((2, 1), (1, 2)), ((3, 1), (1, 1)))
    singular = (((1, 1), (1, 1)), ((1, 2), (2, 4)))
    p = word_product(bits(1, 5), general)
    q = word_product(bits(9, 5), general)
    check.check(
        'noncomplementary pair has an exact spectral-growth conflict',
        determinant(general[0]) * trace(general[1]) ** 2
        != determinant(general[1]) * trace(general[0]) ** 2
        and (trace(p), determinant(p), trace(q), determinant(q)) == (244, 162, 256, 108)
        and trace(q) > trace(p)
        and 0 < determinant(q) < determinant(p),
    )
    for label, pair in (('noncomplementary', general), ('both rank one', singular)):
        n, y, wi, wo, _ = segment(5, 1, 64)
        check.check(
            f'{label}: literal positive rank increase at 64 repetitions',
            valid_segment(n, y, wi, wo) and rank(wo, pair) > rank(wi, pair),
        )

    shared = (((2, 1), (1, 2)), ((1, 2), (2, 1)))
    steps, prefix = 64, 8
    first = (1 << (prefix + 3 * steps)) - 5
    current = first
    actual = True
    for j in range(steps):
        actual &= current == 9**j * (1 << (prefix + 3 * (steps - j))) - 5
        for parity in (1, 1, 0):
            actual &= current > 1 and current % 8 != 7 and current % 2 == parity
            current = shortcut(current)
    actual &= current == 9**steps * (1 << prefix) - 5
    wi, wo = bits(first, first.bit_length()), bits(current, current.bit_length())
    check.check(
        'one actual 64-macro segment defeats the common-eigenvector case',
        actual
        and len(wo) - len(wi) == 11
        and rank(wi, shared) == 2 * 3 ** len(wi)
        and rank(wo, shared) == 2 * 3 ** len(wo)
        and rank(wo, shared) > rank(wi, shared),
    )

    n, y, wi, wo, _ = segment(5, 1, 1)
    check.check(
        'omitting the high positive carry bit is rejected',
        not valid_segment(n, number(wo[:-1]), wi, wo[:-1]),
    )
    damaged = (1 - wo[0], *wo[1:])
    check.check(
        'damaging a low output bit is rejected',
        not valid_segment(n, number(damaged), wi, damaged),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
