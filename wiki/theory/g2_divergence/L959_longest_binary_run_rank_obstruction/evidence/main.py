"""Exact block and positive-integer controls for L959.

Run from the repository root with uv run --no-sync python <this path>.
Full and quick modes have the same scope: run bounds 8,...,40 and
600 actual macro words with residue widths 1,...,24. The uniform
theorem is analytic. Standard library and tools, no writes or solver.
"""

from __future__ import annotations

from itertools import groupby

from tools import Checker, evidence_parser


def bits(n: int) -> tuple[int, ...]:
    """Return the complete positive binary word in reading order."""
    if n < 1:
        raise ValueError('positive canonical word required')
    return tuple(int(bit) for bit in bin(n)[2:][::-1])


def transduce(carry: int, word: tuple[int, ...]) -> tuple[int, tuple[int, ...]]:
    """Emit all paired bits of the multiplication-by-nine continuation."""
    out = []
    for bit in word:
        out.append((9 * bit + carry) % 2)
        carry = (9 * bit + carry) // 2
    return carry, tuple(out)


def forced(carry: int, output: int, length: int) -> tuple[int, tuple[int, ...]]:
    """Choose the unique input bits that emit the prescribed constant run."""
    word = []
    for _ in range(length):
        bit = (output - carry) % 2
        word.append(bit)
        carry = (9 * bit + carry) // 2
    return carry, tuple(word)


def blocks(bound: int) -> tuple[tuple[int, ...], ...]:
    """Construct the four displayed blocks, with their exact clearing suffixes."""
    if bound < 8:
        raise ValueError('the uniform suffix estimate needs bound at least eight')
    input_zero = (1,) + (0,) * bound + (1, 1, 0)
    input_one = (1,) * bound + (0, 1, 0)
    carry, zeros = forced(1, 0, bound)
    output_zero = (0,) + zeros + ((1 - carry) % 2,) + (0,) * 4 + (1, 1, 0)
    carry, ones = forced(3, 1, bound)
    output_one = ones + (carry % 2,) + (0,) * 4 + (1, 1, 0)
    return input_zero, input_one, output_zero, output_one


def runs(word: tuple[int, ...]) -> tuple[int, int]:
    """Return the longest zero and one runs, using zero for absent symbols."""
    longest = [0, 0]
    for bit, group in groupby(word):
        longest[bit] = max(longest[bit], sum(1 for _ in group))
    return longest[0], longest[1]


def construct(residue_bits: int, a: int, b: int) -> tuple[int, int, int]:
    """Return one exact positive macro pair and its common run maximum."""
    if residue_bits < 1 or min(a, b) < 0:
        raise ValueError('invalid family parameters')
    prefix_length = max(residue_bits + 3, 10)
    bound = prefix_length - 2
    low = bits((1 << prefix_length) - 5)
    continuation = (
        (0, 1, 0)
        + sum(blocks(bound), ())
        + (1, 1, 0) * a
        + (0, 1, 1, 0) * b
        + (1, 1, 1)
    )
    carry, emitted = transduce(8, continuation)
    outgoing = bits((1 << (prefix_length - 3)) - 5) + emitted + bits(carry)
    incoming = low + continuation
    n = int(''.join(map(str, incoming[::-1])), 2)
    y = int(''.join(map(str, outgoing[::-1])), 2)
    return n, y, bound


def actual_segment(n: int, y: int) -> bool:
    """Check every positive step, guard, parity and exact macro endpoint."""
    x = n
    for parity in (1, 1, 0):
        if x <= 1 or x % 8 == 7 or x % 2 != parity:
            return False
        x = (3 * x + 1) // 2 if parity else x // 2
    return x == y == (9 * n + 5) // 8


def main() -> int:
    """Run the declared finite controls without optimized-away assertions."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    exact = True
    for bound in range(8, 41):
        for i, block in enumerate(blocks(bound)):
            carry, emitted = transduce(3, block)
            exact &= carry == 3 and block[-2:] == emitted[-2:] == (1, 0)
            exact &= max(runs((0, *block))) <= bound
            exact &= max(runs((0, *emitted))) <= bound
            exact &= (runs(block), runs(emitted))[0 if i < 2 else 1][i % 2] == bound
        exact &= sum(map(len, blocks(bound))) == 4 * bound + 24
    check.check('all four block boundaries and maxima for r=8,...,40', exact)
    check.check('length-three carry loop', transduce(3, (1, 1, 0)) == (3, (0, 1, 1)))
    check.check(
        'length-four carry loop', transduce(3, (0, 1, 1, 0)) == (3, (1, 0, 0, 1))
    )
    check.check(
        'positive final carry and full flush',
        transduce(3, (1, 1, 1)) == (8, (0, 1, 0)) and bits(8) == (0, 0, 0, 1),
    )
    all_words = True
    count = 0
    for s in range(1, 25):
        prefix_length = max(s + 3, 10)
        for a in range(5):
            for b in range(5):
                n, y, bound = construct(s, a, b)
                all_words &= n.bit_length() == 5 * prefix_length + 22 + 3 * a + 4 * b
                all_words &= y.bit_length() == n.bit_length() + 1
                all_words &= runs(bits(n)) == runs(bits(y)) == (bound, bound)
                all_words &= n % (1 << s) == y % (1 << s) == (-5) % (1 << s)
                all_words &= actual_segment(n, y)
                count += 1
    check.check(
        '600 literal positive macro segments, lengths, runs and residues',
        all_words and count == 600,
    )
    residues = {6: (2, 0), 7: (1, 1), 8: (0, 2)}
    check.check(
        'cofinite loop-length construction on 6,...,256',
        all(
            3 * (residues[6 + (j - 6) % 3][0] + (j - 6) // 3)
            + 4 * residues[6 + (j - 6) % 3][1]
            == j
            for j in range(6, 257)
        ),
    )
    n, y, bound = construct(1, 0, 0)
    check.check(
        'displayed boundary instance',
        (n, y, bound) == (4353687208050408041467, 4897898109056709046651, 8),
    )
    check.check(
        'forbidden low-prefix mutation is rejected', not actual_segment(n | 4, y)
    )
    check.check(
        'omitting the most significant flush bit is rejected',
        not actual_segment(n, y - (1 << (y.bit_length() - 1))),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
