"""Exact controls for ordered ordinary two-by-two matrix proposals."""

from __future__ import annotations

from fractions import Fraction

from tools import Checker

Matrix = tuple[tuple[Fraction, Fraction], tuple[Fraction, Fraction]]


def matrix(a: int, b: int, c: int, d: int) -> Matrix:
    """Construct a rational two-by-two matrix."""
    return ((Fraction(a), Fraction(b)), (Fraction(c), Fraction(d)))


def product(left: Matrix, right: Matrix) -> Matrix:
    """Multiply with ordinary exact arithmetic, not max-plus arithmetic."""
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


def word_product(word: tuple[int, ...], zero: Matrix, one: Matrix) -> Matrix:
    """Read the complete canonical word through the ordinary matrices."""
    value = matrix(1, 0, 0, 1)
    for bit in word:
        value = product(value, one if bit else zero)
    return value


def trace(value: Matrix) -> Fraction:
    """Return a two-by-two trace."""
    return value[0][0] + value[1][1]


def determinant(value: Matrix) -> Fraction:
    """Return a two-by-two determinant."""
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def norm(value: Matrix) -> Fraction:
    """Evaluate with both positive boundary vectors equal to (1,1)."""
    return sum(sum(row) for row in value)


def transduce(carry: int, word: tuple[int, ...]) -> tuple[int, tuple[int, ...]]:
    """Apply the literal multiplication-by-nine carry recurrence."""
    out = []
    for bit in word:
        out.append((9 * bit + carry) % 2)
        carry = (9 * bit + carry) // 2
    return carry, tuple(out)


def bits(n: int) -> tuple[int, ...]:
    """Return every positive binary digit in low-to-high order."""
    if n < 1:
        raise ValueError('positive word required')
    return tuple(map(int, bin(n)[2:][::-1]))


LOOPS = (
    (0, (1, 0, 0, 0, 0, 0), (1, 0, 0, 1, 0, 0)),
    (2, (1, 1, 1, 0, 0), (1, 0, 0, 0, 0)),
    (0, (1, 0, 0, 0), (1, 0, 0, 1)),
    (1, (1, 1, 1, 0, 0, 0), (0,) * 6),
    (0, tuple((9709 >> i) & 1 for i in range(18)), (1, 0) * 9),
)


def paired_word(which: int, repeats: int, prefix: int = 8) -> tuple:
    """Realize the two complementary carry loops inside an actual 110 segment."""
    if which not in range(len(LOOPS)) or repeats < 0 or prefix < 8:
        raise ValueError('invalid paired-loop parameters')
    carry, incoming, _ = LOOPS[which]
    reach = {
        0: (),
        1: (1, 0, 0),
        2: (1, 0),
        6: (1, 1),
        7: (1, 1, 1),
        8: (1, 1, 1, 1),
    }
    clear = (0,) * 4
    complement = tuple(1 - bit for bit in incoming)
    continuation = (
        clear
        + reach[carry]
        + incoming * repeats
        + clear
        + reach[8 - carry]
        + complement * repeats
        + clear
        + reach[8]
    )
    final, output = transduce(8, continuation)
    if final != 8:
        raise ValueError('incorrect final positive carry')
    wi = bits((1 << prefix) - 5) + continuation
    wo = bits((1 << (prefix - 3)) - 5) + output + bits(final)
    n = int(''.join(map(str, wi[::-1])), 2)
    y = int(''.join(map(str, wo[::-1])), 2)
    x = n
    for parity in (1, 1, 0):
        if x <= 1 or x % 8 == 7 or x % 2 != parity:
            raise ValueError('actual positive guard failed')
        x = (3 * x + 1) // 2 if parity else x // 2
    if x != y or y != (9 * n + 5) // 8 or y.bit_length() != n.bit_length() + 1:
        raise ValueError('complete positive macro projection failed')
    return n, y, wi, wo


def checks(checker: Checker) -> None:
    """Check the three exact loop pairs, trace gaps and literal rank increases."""
    good = True
    for carry, incoming, outgoing in LOOPS:
        good &= transduce(carry, incoming) == (carry, outgoing)
        good &= transduce(8 - carry, tuple(1 - b for b in incoming)) == (
            8 - carry,
            tuple(1 - b for b in outgoing),
        )
    checker.check('five carry loops and their exact complements', good)
    symbolic_grid = True
    for a in range(1, 5):
        for b in range(1, 5):
            zero, one = matrix(1, a, 0, 1), matrix(1, 0, b, 1)
            ui = word_product(LOOPS[0][1], zero, one)
            vo = word_product(LOOPS[0][2], zero, one)
            z = a * b
            symbolic_grid &= trace(ui) == 2 + 5 * z
            symbolic_grid &= trace(vo) == 2 + 8 * z + 4 * z * z
            symbolic_grid &= determinant(ui) == determinant(vo) == 1
    checker.check(
        'exact shear trace identities on the coefficient grid 1,...,4', symbolic_grid
    )
    examples = (
        ('two shears', 0, matrix(1, 1, 0, 1), matrix(1, 0, 1, 1)),
        ('positive determinant', 1, matrix(3, 1, 1, 1), matrix(1, 1, 1, 3)),
        ('negative determinant', 2, matrix(2, 2, 2, 1), matrix(1, 2, 2, 2)),
    )
    for label, which, zero, one in examples:
        incoming = word_product(LOOPS[which][1], zero, one)
        outgoing = word_product(LOOPS[which][2], zero, one)
        checker.check(
            f'{label}: equal core determinants and strictly larger output trace',
            determinant(incoming) == determinant(outgoing)
            and trace(incoming) < trace(outgoing),
        )
        n, y, wi, wo = paired_word(which, 32)
        checker.check(
            f'{label}: explicit positive guarded rank increase at 32 repetitions',
            norm(word_product(wi, zero, one)) < norm(word_product(wo, zero, one))
            and n % 32 == y % 32 == 27,
        )
    positive = (matrix(2, 1, 1, 1), matrix(1, 1, 1, 2))
    negative = (
        ((Fraction(100, 21), Fraction(11, 21)), (Fraction(11, 21), Fraction(1, 21))),
        ((Fraction(1, 21), Fraction(11, 21)), (Fraction(11, 21), Fraction(100, 21))),
    )

    def mixed_rank(word: tuple[int, ...]) -> Fraction:
        """Evaluate the explicit two-mode prototype, including its length path."""
        return max(
            Fraction(len(word)),
            norm(word_product(word, *positive)),
            norm(word_product(word, *negative)),
        )

    checker.check(
        'mixed prototype fails the actual depth-two step 3 to 5',
        mixed_rank(bits(3)) == Fraction(1385, 49)
        and mixed_rank(bits(5)) == 29
        and mixed_rank(bits(3)) < mixed_rank(bits(5)),
    )
    for which in range(3):
        _n, _y, wi, wo = paired_word(which, 32)
        checker.check(
            f'mixed prototype passes paired-loop control {which} at 32 repetitions',
            mixed_rank(wi) >= mixed_rank(wo),
        )
    _n, _y, wi, wo = paired_word(3, 32)
    checker.check(
        'mixed prototype fails the common period-six control at 32 repetitions',
        mixed_rank(wi) < mixed_rank(wo),
    )
