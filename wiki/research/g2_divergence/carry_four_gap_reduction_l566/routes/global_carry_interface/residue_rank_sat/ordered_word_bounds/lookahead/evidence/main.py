"""Exact fixed-window anticipatory path controls on positive canonical words.

From the repository root: uv run --no-sync python <this path>.
For every 1<=n<4096, reconstruct the one-bit-lookahead path, compare its
edge-count features with the three-bit profile and low residue, and check
its weight against an independent max-plus row product. Use one explicit
signed rational family and the constant-slope family with rank 2*length-1.
Check the depth-one constant-state calibration on every allowed input in
the same finite range. Check the carry-one zero/one continuations of
lengths 1,...,64 with canonical positive ends and full output carry.
These finite checks validate the construction and its boundaries. The
all-window obstruction uses the author-tier L958 argument, whose own
evidence is separate. Integer/Fraction arithmetic; tools and standard
library; no files written or solver used. Full and quick modes coincide;
expected runtime a few seconds. No depth-two or all-B rank is supplied.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q

from tools import Checker, evidence_parser


def bits(n: int) -> tuple[int, ...]:
    """Read a canonical positive binary word from low bit to high bit."""
    if n <= 0:
        raise ValueError('positive canonical word required')
    return tuple(map(int, bin(n)[2:][::-1]))


def selected_features(n: int) -> tuple[tuple[tuple, int], ...]:
    """Literal valid path features, including the short-word boundary."""
    word = bits(n)
    endpoint = lambda bit: 2 * bit
    if len(word) == 1:
        return ((('u', word[0], 2), 1),)
    state = endpoint(word[1])
    result = Counter({('u', word[0], state): 1})
    for index in range(1, len(word)):
        bit = word[index]
        following = (
            endpoint(word[index + 1]) if index + 1 < len(word) else endpoint(bit)
        )
        if (bit == 0 and following < state) or (bit == 1 and following > state):
            raise ValueError('anticipatory path leaves the triangular support')
        result[('a', word[index - 1], bit, state, following)] += 1
        state = following
    return tuple(sorted(result.items()))


def window_features(n: int) -> tuple[tuple[tuple, int], ...]:
    """The displayed initial/triple/terminal formula, independently of path traversal."""
    word = bits(n)
    if len(word) == 1:
        return ((('u', word[0], 2), 1),)
    result = Counter({('u', word[0], 2 * word[1]): 1})
    for index in range(1, len(word) - 1):
        previous, current, following = word[index - 1 : index + 2]
        result[('a', previous, current, 2 * current, 2 * following)] += 1
    result[('a', word[-2], word[-1], 2 * word[-1], 2 * word[-1])] += 1
    return tuple(sorted(result.items()))


def profile(n: int) -> tuple:
    """Record three bits of memory, transition counts and the low residue."""
    word = bits(n)
    q = word[0]
    counts = [0] * 16
    for bit in word[1:]:
        counts[2 * q + bit] += 1
        q = (2 * q + bit) % 8
    return word[0], tuple(counts), q, n % 8


def family(kind: str) -> tuple[dict, list]:
    """Build the three declared rational triangular families with exact boundaries."""
    matrix = {}
    initial = [[Q(1)] * 3, [Q(1)] * 3]
    for q in (0, 1):
        for bit in (0, 1):
            rows = []
            for i in range(3):
                row = []
                for j in range(3):
                    if (bit == 0 and i > j) or (bit == 1 and i < j):
                        value = None
                    elif kind == 'unit':
                        value = Q(1)
                    elif i == j:
                        value = Q(
                            2 if (bit == 0 and i == 0) or (bit == 1 and i == 2) else 1
                        )
                    elif kind == 'constant':
                        value = Q(2)
                    else:
                        value = Q((q + 1) * (i + 2) - 3 * j - 2 * bit, 3)
                    row.append(value)
                rows.append(row)
            matrix[q, bit] = rows
    if kind == 'unit':
        initial[1] = [Q(1), Q(2), Q(2)]
    return matrix, initial


def rank(n: int, matrix: dict, initial: list) -> Q:
    """Evaluate the full row product without choosing a particular path."""
    word = bits(n)
    row = initial[word[0]]
    previous = word[0]
    for bit in word[1:]:
        a = matrix[previous, bit]
        row = [
            max(row[i] + a[i][j] for i in range(3) if a[i][j] is not None)
            for j in range(3)
        ]
        previous = bit
    return max(row)


def selected(n: int, matrix: dict, initial: list) -> Q:
    """Evaluate the selected path from its integer edge-count features."""
    total = Q(0)
    for key, count in selected_features(n):
        if key[0] == 'u':
            total += initial[key[1]][key[2]] * count
        else:
            total += matrix[key[1], key[2]][key[3]][key[4]] * count
    return total


def main() -> int:
    """Check the complete finite domains, calibration and boundary controls."""
    evidence_parser(__doc__).parse_args()
    check = Checker()
    classes = {}
    valid, matched, collisions = True, True, 0
    for n in range(1, 4096):
        features = selected_features(n)
        valid &= features == window_features(n)
        key = profile(n)
        if key in classes:
            matched &= classes[key] == features
            collisions += 1
        else:
            classes[key] = features
    check.check(
        '4095 positive words have the stated allowed path and boundary formula', valid
    )
    check.check(
        'all repeated three-bit profiles retain the exact selected edge counts',
        matched and collisions > 0 and len(classes) + collisions == 4095,
    )
    matrix, initial = family('signed')
    check.check(
        'signed selected weights stay below the independent whole-word maximum',
        all(
            selected(n, matrix, initial) <= rank(n, matrix, initial)
            for n in range(1, 4096)
        ),
    )
    matrix, initial = family('constant')
    check.check(
        'one-bit anticipation attains 2*length-1 on every declared positive word',
        all(
            selected(n, matrix, initial)
            == rank(n, matrix, initial)
            == 2 * n.bit_length() - 1
            for n in range(1, 4096)
        ),
    )
    check.check(
        'the support repair still fails the actual guarded odd step 3 to 5',
        (3 * 3 + 1) // 2 == 5
        and 3 % 8 != 7
        and selected(3, matrix, initial) == 3 < 5 == rank(5, matrix, initial),
    )
    matrix, initial = family('unit')
    calibration = True
    for n in range(1, 4096):
        value = n.bit_length() + n % 2
        # The constant-state-two path uses the diagonal at every later digit.
        calibration &= (
            initial[n % 2][2] + n.bit_length() - 1 == rank(n, matrix, initial) == value
        )
        if n > 1 and n % 4 != 3:
            y = (3 * n + 1) // 2 if n % 2 else n // 2
            calibration &= rank(y, matrix, initial) <= value
    check.check(
        'the constant-state depth-one calibration covers every allowed test input',
        calibration,
    )

    tails = True
    for length in range(1, 65):
        for bit in (0, 1):
            word = (bit,) * length + (1,)
            high = sum(digit << i for i, digit in enumerate(word))
            n = 3 + 8 * high
            carry, output = 1, [1, 0]
            for digit in word:
                value = 3 * digit + carry
                output.append(value % 2)
                carry = value // 2
            while carry:
                output.append(carry % 2)
                carry //= 2
            tails &= tuple(output[2 : 2 + length]) == (1 - bit,) + (bit,) * (length - 1)
            tails &= output[-1] == 1 and n % 8 == 3
            tails &= (
                sum(digit << i for i, digit in enumerate(output)) == (3 * n + 1) // 2
            )
            tails &= selected_features(n) == window_features(n)
    check.check(
        '128 carry-one continuations retain positive boundaries and the full carry flush',
        tails,
    )
    try:
        selected_features(-5)
        negative_rejected = False
    except ValueError:
        negative_rejected = True
    check.check(
        'the negative conjugate cycle is outside the selected-path language',
        negative_rejected,
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
