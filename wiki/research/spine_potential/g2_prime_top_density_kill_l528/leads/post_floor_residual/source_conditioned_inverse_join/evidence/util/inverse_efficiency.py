"""Finite controls for inverse efficiency, using exact integers and Fraction.

Called by the owner's main.py. Exhaustive domain: every binary word of
length at most 10. The shortest-word recursion has a hard 200000-state
limit per source and fails on exhaustion. Further controls are the retained
39-symbol source, (1^d0)^j for 2<=d<=6 and 1<=j<=4, the 1110 rounding
cycle, and one exact positive/negative splice. No infinite source is tested.
"""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from itertools import product

from tools import Checker

SOURCE = '110110110110110110110110101010110110101'
MINIMUM = '1111111111111111111101011000100100'


def data(word: str) -> tuple[int, int, int]:
    """Closed carry sum, separate from the owner's forward composition."""
    positions = [i for i, bit in enumerate(word) if bit == '1']
    count = len(positions)
    carry = sum(2**time * 3 ** (count - j - 1) for j, time in enumerate(positions))
    return len(word), count, carry


def residue(word: str) -> tuple[int, int]:
    """Return the odd count and its least normalized carry residue."""
    length, count, carry = data(word)
    modulus = 3**count
    return count, carry * pow(2**length, -1, modulus) % modulus


def shortest(source: str) -> tuple[str, int]:
    """Exhaust the decreasing-count recursion within the source zero budget."""
    count, target = residue(source)
    powers = [3**i for i in range(count + 1)]
    states = 0

    @lru_cache(None)
    def visit(odd: int, value: int, zeros: int) -> str | None:
        nonlocal states
        states += 1
        if states > 200000:
            raise RuntimeError('shortest-word state limit exhausted')
        if odd == 0:
            return ''
        if value % 3 == 0:
            return None
        best = None
        for trailing in range(zeros + 1):
            numerator = (2 ** (trailing + 1) * value - 1) % powers[odd]
            if numerator % 3:
                continue
            previous = numerator // 3
            if odd > 1 and previous % 3 == 0:
                continue
            prefix = visit(odd - 1, previous, zeros - trailing)
            if prefix is not None:
                candidate = prefix + '1' + '0' * trailing
                if best is None or len(candidate) < len(best):
                    best = candidate
        return best

    answer = visit(count, target, len(source) - count)
    if answer is None:
        raise RuntimeError('the supplied source was lost by the recursion')
    return answer, states


def reduce_periods(word: str) -> str:
    """Wirsching's small-sequence reduction in chronological gap order."""
    gaps = [0]
    for bit in word:
        if bit == '1':
            gaps.append(0)
        else:
            gaps[-1] += 1
    return ''.join(
        '1' + '0' * (gap % (2 * 3 ** (i - 1))) for i, gap in enumerate(gaps[1:], 1)
    )


def path(seed: int, word: str) -> list[int] | None:
    """Iterate actual integer branches and reject a single parity mismatch."""
    values = [seed]
    for bit in word:
        if values[-1] % 2 != int(bit):
            return None
        values.append((3 * values[-1] + 1) // 2 if bit == '1' else values[-1] // 2)
    return values


def predecessor(word: str, endpoint: int) -> int | None:
    """Require divisibility by the entire endpoint conductor."""
    length, count, carry = data(word)
    numerator = 2**length * endpoint - carry
    return None if numerator % 3**count else numerator // 3**count


def exhaustive_words(checker: Checker) -> None:
    """Compare finite optimization with exhaustive enumeration, not itself."""
    words = [
        ''.join(bits) for length in range(11) for bits in product('01', repeat=length)
    ]
    minima: dict[tuple[int, int], int] = {}
    for word in words:
        key = residue(word)
        minima[key] = min(minima.get(key, len(word)), len(word))
    failures = []
    savings = {}
    for word in words:
        answer, _ = shortest(word)
        key = residue(word)
        if len(answer) != minima[key] or residue(answer) != key:
            failures.append(('minimum', word, answer))
        reduced = reduce_periods(word)
        if residue(reduced) != key or len(reduced) > len(word):
            failures.append(('period reduction', word, reduced))
        savings[word] = len(word) - len(answer)
        if word and savings[word] < savings[word[:-1]]:
            failures.append(('monotonicity', word, answer))
    checker.check(
        'all 2047 small words: exact minimum, full residue, reduction and extension',
        len(words) == 2047 and not failures,
        str(failures[:1]),
    )


def witness_and_prefix(checker: Checker) -> None:
    """Check the exact improved word and a failed incoming-prefix guard."""
    optimum, states = shortest(SOURCE)
    length, count, carry = data(SOURCE)
    ml, mc, mv = data(MINIMUM)
    checker.check(
        '39-symbol exact minimum is 34 with the retained complete carry',
        (length, count, carry) == (39, 25, 4340294014255)
        and (ml, mc, mv) == (34, 25, 850533952163)
        and len(optimum) == 34
        and residue(optimum) == residue(MINIMUM) == residue(SOURCE)
        and carry - 32 * mv == -27 * 3**count,
    )
    seed, joined, endpoint = 1065252552699, 33289142271, 1641776823974
    left, right = path(seed, SOURCE), path(joined, MINIMUM)
    checker.check(
        'minimum word gives the actual positive smaller join',
        left is not None
        and right is not None
        and left[-1] == right[-1] == endpoint
        and predecessor(MINIMUM, endpoint) == joined
        and 32 * joined == seed - 27
        and 0 < joined < seed,
    )
    checker.check(
        'period reduction fixes a word which is not geodesic',
        reduce_periods(SOURCE) == SOURCE and len(optimum) < len(SOURCE),
    )
    checker.check(
        'changing the carried deficit by one rejects the full conductor',
        (carry - 32 * (mv + 1)) % 3**count != 0,
    )

    local = 515496738811 + 2 * 2**39
    parent = (2 * local - 1) // 3
    local_join = (local - 27) // 32
    original = path(parent, '1' + SOURCE)
    local_path = path(local_join, MINIMUM)
    checker.check(
        'a valid local shortening fails after the actual incoming odd prefix',
        local % 3 == 2
        and path(parent, '1') == [parent, local]
        and original is not None
        and local_path is not None
        and original[-1] == local_path[-1]
        and predecessor('1' + MINIMUM, original[-1]) is None
        and ((1 - 32) + 2 * (-27)) % 3 != 0,
    )
    print(f'  shortest-word witness: {states} states, exact saving 5')


def periodic_controls(checker: Checker) -> None:
    """Recheck named geodesic members and every rounded-shadow correction."""
    failures = []
    for depth in range(2, 7):
        for repeats in range(1, 5):
            word = ('1' * depth + '0') * repeats
            answer, _ = shortest(word)
            if len(answer) != len(word) or residue(answer) != residue(word):
                failures.append((depth, repeats, answer))
    checker.check(
        'one-even geodesic controls d=2..6 and j=1..4',
        not failures,
        str(failures[:1]),
    )
    for word in ('110' * 5 + '10', '110' * 6 + '10'):
        checker.check(
            'isolated-zero block is fixed by period reduction',
            reduce_periods(word) == word,
        )
    remainders = [
        Fraction(19, 11),
        Fraction(23, 11),
        Fraction(29, 11),
        Fraction(38, 11),
    ]
    corrections = []
    for bit, error in zip('1110', remainders, strict=True):
        following = (3 ** int(bit) * error - int(bit)) / 2
        current = error.numerator // error.denominator
        after = following.numerator // following.denominator
        minus_step = (3 * -current + 1) // 2 if current % 2 else -current // 2
        defect = 2 * after - 3 ** int(bit) * current + int(bit)
        corrections.append((int(bit), defect, current, after, -after - minus_step))
    checker.check(
        'rounded-shadow actual branch corrections on 1110',
        corrections
        == [(1, 2, 1, 2, -1), (1, -1, 2, 2, -1), (1, 1, 2, 3, -2), (0, -1, 3, 1, 3)]
        and Fraction(58, 11) / 2 == Fraction(29, 11),
    )


def splice_control(checker: Checker) -> None:
    """Actual positive and negative paths, with a wrong guard rejected."""
    checker.check(
        'genuine whole-head splice and efficiency four',
        path(13, '100') == [13, 20, 10, 5]
        and path(-1, '1') == [-1, -1]
        and path(3, '1') == [3, 5]
        and (5 + 1) % 3 == 0
        and 2 * (5 + 1) // 3 - 1 == 3
        and predecessor('1', 6) is None,
    )
    checker.check(
        'negative connectivity controls are complete cycles and tails',
        path(-1, '1') == [-1, -1]
        and path(-5, '110') == [-5, -7, -10, -5]
        and path(-2, '01') == [-2, -1, -1],
    )


def check_inverse_efficiency(checker: Checker) -> None:
    """Run every finite obligation added by the efficiency attempt."""
    exhaustive_words(checker)
    witness_and_prefix(checker)
    periodic_controls(checker)
    splice_control(checker)
