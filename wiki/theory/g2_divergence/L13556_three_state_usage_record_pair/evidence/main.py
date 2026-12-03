#!/usr/bin/env python3
"""Exact check of the record pair of L13556 against every automaton with at most three states.

The claim is one pair of positive integers of 25,642,603 binary digits. The
run rebuilds the two integers from their formulas, checks the orbit and the
record by iterating the map on them, and counts the edges that every
automaton uses on the two numerals. All arithmetic is exact.

Checks:

1. The construction: 0 < J < L, 0 < R < D, 0 < S < 2^h and R 2^h - D S = C
   with the printed values of R and C; R = J 2^n - L m - 63 A; both x + 1
   and x' + 1 are odd; and the two numerals are [P] M 111111 [S] and
   [P] 111111 M [S], each of 25,642,603 digits, with M the same word of n
   digits.
2. The orbit: T^84(x) = x' by 84 steps of the map on the integer x, with 53
   odd steps and the printed word; x' is greater than each of the 84
   earlier terms; and every final part of the word has 3^k/2^j at least
   3^53/2^84 > 1.
3. The two insertion states: for each of the 729 tables on three states,
   started in state 0, the state q after [P] and the state z after [P] M
   lie on one cycle of the digit-1 map, of length 1, 2 or 3; the numbers
   of tables for the three lengths are 465, 210 and 54. Every automaton
   with at most three states and any first state is one of these tables
   after renaming its states.
4. The counts, directly (not with --quick): for each of the 729 tables the
   run on the complete numeral of x + 1 and the run on the complete numeral
   of x' + 1 use each of the six edges equally often and end in the same
   state. This check uses neither the split of the numerals nor check 3.
5. The two smaller pairs of the card, beside the claim: each is a strict
   record with odd x + 1; the first is read alike by all 16 tables on two
   states, the second has the same windows of each width up to 4; and the
   numbers of tables on two and three states that read each pair alike.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13556_three_state_usage_record_pair/evidence/main.py

Runtime: about a minute and a half; --quick omits check 4 and takes
about a quarter of a minute.
"""

from __future__ import annotations

import itertools
import sys

import numpy as np

from tools import Checker, evidence_parser

PREFIX = 203
MIDDLE_BITS = 25641332
TAIL_BITS = 1257
STEPS = 84
A = 3**53
B = 2**84
D = A - B
RESIDUE = 23232923391543494210867
OFFSET = 2720281884103957365219556071
WORD = '010101001111101000001111011110111100111000011110111111001100111101101100111010101111'
DIGITS = 25642603
# (x, x', steps) of the two smaller pairs of the card
SMALL_PAIRS = ((18180086, 23009174, 6), (29479926, 33164918, 3))


def build() -> tuple[int, int, int, int, dict[str, bool]]:
    """Return x, x', the middle integer m, the tail S and the checks of the construction."""
    big_l = 64 * A - B
    big_j = 63 * B - 64 * PREFIX * D
    m = (big_j << MIDDLE_BITS) // big_l
    u = 64 * ((PREFIX << MIDDLE_BITS) + m) + 63
    v = ((64 * PREFIX + 63) << MIDDLE_BITS) + m
    big_r = B * v - A * u
    tail = (big_r << TAIL_BITS) // D - 67279
    x = (u << TAIL_BITS) + tail - 1
    y = (v << TAIL_BITS) + tail - 1
    facts = {
        'sizes': 0 < big_j < big_l and 0 <= m < 2**MIDDLE_BITS and 0 < tail < 2**TAIL_BITS,
        'values': big_r == RESIDUE and 0 < big_r < D and (big_r << TAIL_BITS) - D * tail == OFFSET,
        'expansion': big_r == (big_j << MIDDLE_BITS) - big_l * m - 63 * A,
        'scale': B * (y + 1) - A * (x + 1) == OFFSET,
        'odd': (x + 1) & 1 == 1 and (y + 1) & 1 == 1,
    }
    return (x, y, m, tail, facts)


def check_numerals(checker: Checker, x: int, y: int, m: int, tail: int, facts: dict[str, bool]) -> tuple[str, str, str]:
    """Check the construction and the split of the two numerals; return the middle word and the numerals."""
    middle = format(m, f'0{MIDDLE_BITS}b')
    head = format(PREFIX, 'b')
    last = format(tail, f'0{TAIL_BITS}b')
    first = format(x + 1, 'b')
    second = format(y + 1, 'b')
    checker.check(
        'the construction: 0 < J < L, 0 <= m < 2^n, 0 < S < 2^h, R = B v - A u has the printed value and'
        ' 0 < R < D, R 2^h - D S = C = B (x\' + 1) - A (x + 1), and x + 1 and x\' + 1 are odd',
        all(facts.values()),
    )
    checker.check(
        f'the numerals: x + 1 is [P] M 111111 [S] and x\' + 1 is [P] 111111 M [S], each of {DIGITS} digits,'
        ' with [P] = 11001011',
        head == '11001011'
        and first == head + middle + '111111' + last
        and second == head + '111111' + middle + last
        and len(first) == len(second) == DIGITS,
    )
    return (middle, first, second)


def check_orbit(checker: Checker, x: int, y: int) -> None:
    """Check T^84(x) = x' and that x' exceeds every earlier term."""
    value = x
    letters = []
    record = True
    for _ in range(STEPS):
        record = record and value < y
        if value & 1:
            letters.append('1')
            value = (3 * value + 1) >> 1
        else:
            letters.append('0')
            value >>= 1
    word = ''.join(letters)
    checker.check(
        'T^84(x) = x\' by 84 steps on the integer; the parity word, 1 for an odd term, is the printed word,'
        ' with 53 letters 1; and x\' is greater than each of the 84 earlier terms',
        value == y and word == WORD and word.count('1') == 53 and record,
    )
    slopes = True
    odd = 0
    for length, letter in enumerate(reversed(word), 1):
        odd += int(letter)
        slopes = slopes and B * 3**odd >= A * 2**length and (length == STEPS or B * 3**odd > A * 2**length)
    checker.check(
        'every final part of the word, of length j with k odd letters, has 3^k/2^j >= 3^53/2^84 > 1, with'
        ' equality only at j = 84; and 31/84 < 1 - log_3 2, that is 3^53 > 2^84',
        slopes and A > B,
    )


def tables() -> np.ndarray:
    """Return the 729 transition tables on three states, shape (729, 3, 2)."""
    rows = [list(choice) for choice in itertools.product(range(3), repeat=6)]
    return np.array(rows, dtype=np.uint8).reshape(729, 3, 2)


def byte_maps(table: np.ndarray) -> np.ndarray:
    """Return the exit state for each table, entry state and byte, read from its highest bit."""
    lanes = np.arange(729)[:, None, None]
    state = np.broadcast_to(np.arange(3, dtype=np.uint8)[None, :, None], (729, 3, 256)).copy()
    values = np.arange(256)[None, None, :]
    for shift in range(7, -1, -1):
        state = table[lanes, state, (values >> shift) & 1]
    return state


def run_bits(table: np.ndarray, state: np.ndarray, bits: str) -> np.ndarray:
    """Return the states of all tables after reading a short string of bits."""
    lanes = np.arange(729)
    for bit in bits:
        state = table[lanes, state, int(bit)]
    return state


def run_bytes(maps: np.ndarray, state: np.ndarray, data: bytes) -> np.ndarray:
    """Return the states of all tables after reading whole bytes."""
    lanes = np.arange(729)
    for byte in data:
        state = maps[lanes, state, byte]
    return state


def to_bytes(bits: str) -> tuple[str, bytes]:
    """Split a bit string into a short head and whole bytes."""
    extra = len(bits) % 8
    body = bits[extra:]
    return (bits[:extra], int(body, 2).to_bytes(len(body) // 8, 'big') if body else b'')


def check_insertion(checker: Checker, table: np.ndarray, maps: np.ndarray, middle: str) -> None:
    """Check that the two insertion states lie on one cycle of the digit-1 map."""
    lanes = np.arange(729)
    start = np.zeros(729, dtype=np.uint8)
    q = run_bits(table, start, format(PREFIX, 'b'))
    head, body = to_bytes(middle)
    z = run_bytes(maps, run_bits(table, q, head), body)
    lengths = np.zeros(729, dtype=np.int64)
    meets = np.zeros(729, dtype=bool)
    state = q.copy()
    for step in range(1, 7):
        state = table[lanes, state, 1]
        meets |= state == z
        lengths[(lengths == 0) & (state == q)] = step
    back = run_bits(table, z, '111111')
    same = meets & (state == q) & (back == z)
    counts = [int((lengths == size).sum()) for size in (1, 2, 3)]
    print(f'  tables whose two insertion states lie on a cycle of length 1, 2, 3: {counts}')
    checker.check(
        'for each of the 729 tables the states after [P] and after [P] M lie on one cycle of the digit-1 map,'
        ' and six ones return each to itself; the cycle lengths 1, 2, 3 occur 465, 210 and 54 times',
        bool(same.all()) and counts == [465, 210, 54],
    )


def usage(table: np.ndarray, maps: np.ndarray, bits: str) -> tuple[np.ndarray, np.ndarray]:
    """Return the edge counts (729, 3, 2) and the last states of all tables on a bit string."""
    lanes = np.arange(729)
    state = np.zeros(729, dtype=np.uint8)
    edges = np.zeros((729, 3, 2), dtype=np.int64)
    head, body = to_bytes(bits)
    for bit in head:
        edges[lanes, state, int(bit)] += 1
        state = table[lanes, state, int(bit)]
    pairs = np.zeros((729, 3, 256), dtype=np.int64)
    for byte in body:
        pairs[lanes, state, byte] += 1
        state = maps[lanes, state, byte]
    grid = np.arange(729)[:, None, None]
    inner = np.broadcast_to(np.arange(3, dtype=np.uint8)[None, :, None], (729, 3, 256)).copy()
    values = np.arange(256)[None, None, :]
    for shift in range(7, -1, -1):
        bit = np.broadcast_to((values >> shift) & 1, (729, 3, 256))
        for source in range(3):
            for digit in range(2):
                mask = (inner == source) & (bit == digit)
                edges[:, source, digit] += (pairs * mask).sum(axis=(1, 2))
        inner = table[grid, inner, bit]
    return (edges, state)


def check_usage(checker: Checker, table: np.ndarray, maps: np.ndarray, first: str, second: str) -> None:
    """Count the edges on the two complete numerals and compare."""
    edges_first, last_first = usage(table, maps, first)
    edges_second, last_second = usage(table, maps, second)
    checker.check(
        'for each of the 729 tables the complete numerals of x + 1 and x\' + 1 use each of the six edges'
        ' equally often and end in the same state; each count adds up to the number of digits',
        bool((edges_first == edges_second).all())
        and bool((last_first == last_second).all())
        and bool((edges_first.sum(axis=(1, 2)) == DIGITS).all()),
    )


def small_usage(table: tuple[int, ...], states: int, word: str) -> tuple[tuple[int, ...], int]:
    """Return the edge counts and the last state of one small table on a word, from state 0."""
    counts = [0] * (2 * states)
    state = 0
    for letter in word:
        digit = int(letter)
        counts[2 * state + digit] += 1
        state = table[2 * state + digit]
    return (tuple(counts), state)


def check_small_pairs(checker: Checker) -> None:
    """Check the two smaller pairs of the card: two states, and words of at most four digits."""
    good = True
    alike = []
    for x, target, steps in SMALL_PAIRS:
        value = x
        for _ in range(steps):
            good = good and value < target
            value = (3 * value + 1) // 2 if value & 1 else value // 2
        first, second = (format(x + 1, 'b'), format(target + 1, 'b'))
        good = good and value == target and first[-1] == second[-1] == '1' and len(first) == len(second) == 25
        alike.append([
            sum(
                1
                for table in itertools.product(range(states), repeat=2 * states)
                if small_usage(table, states, first) == small_usage(table, states, second)
            )
            for states in (2, 3)
        ])
    first, second = (format(SMALL_PAIRS[1][0] + 1, 'b'), format(SMALL_PAIRS[1][1] + 1, 'b'))
    windows = [
        sorted(first[i : i + width] for i in range(len(first) - width + 1))
        == sorted(second[i : i + width] for i in range(len(second) - width + 1))
        for width in (1, 2, 3, 4, 5)
    ]
    checker.check(
        '18180086 -> 23009174 in 6 steps and 29479926 -> 33164918 in 3 steps are strict records with odd'
        ' x + 1 and numerals of 25 digits; the tables with two and three states that read the two numerals'
        ' alike number 16 and 565 for the first pair and 11 and 407 for the second; the second pair has the'
        ' same windows of each width up to 4, and not of width 5',
        good and alike == [[16, 565], [11, 407]] and windows == [True, True, True, True, False],
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_small_pairs(checker)
    x, y, m, tail, facts = build()
    middle, first, second = check_numerals(checker, x, y, m, tail, facts)
    check_orbit(checker, x, y)
    table = tables()
    maps = byte_maps(table)
    check_insertion(checker, table, maps, middle)
    if not args.quick:
        check_usage(checker, table, maps, first, second)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
