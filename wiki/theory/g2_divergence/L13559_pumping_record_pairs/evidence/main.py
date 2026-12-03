#!/usr/bin/env python3
"""Exact checks of the pumping record pairs of L13559 and of the readers they defeat.

All arithmetic is exact, in integers; the random samples use a fixed seed.

Checks:

1. Clause (a), on the pairs (K, a) = (3, 1), (4, 1), (7, 2), (8, 2), (10, 3),
   (11, 3), (13, 4), (14, 4) and, without --quick, (21, 6): with N the least
   multiple of the order of 2 that the shape needs, x' = T^t(x) along a even
   steps and K odd steps, x' is greater than every earlier term, and
   y' - y = (2^a - 1) 2^N.
2. Clause (b), on the same pairs: each is of the first or of the second
   shape, and the numerals of y and y' are 1 0^n s and 1 0^(n+a) s, or
   1^n 0 r and 1^(n+a) 0 r, with the n of the claim; the least pair is
   x = 1486, x' = 2510.
3. Clause (c), in a range: for the thresholds n_0 = 1, 2, 3 and the periods
   1, 2 and 6, the least K with a pair of each shape, n >= n_0 and the
   period dividing a, found among K <= 400; they are printed.
4. Lemma 4.1, on 300 random max-plus readers of dimension at most 3 with
   finite weights at least 0 (100 with --quick): on random words p and s,
   G(p 0^(k+6) s) >= G(p 0^k s) for k >= 3, and the same for runs of ones,
   reading from the highest digit or from the lowest.
5. Clause (d), on one pair: for 40 random readers of dimension 2 with
   weights at least 0 (10 with --quick) and the pair of (14, 4), which is
   of the second shape with n = 2 and a = 4, G(y') >= G(y); and on the
   pair of (10, 3), of the first shape with a odd, some reader of a
   sample of 200 has G(y') < G(y).
6. Clause (e), on every pair of the first shape of check 1 with n >= 1:
   G(y) = N - 2n and G(y') = max(0, N - 2n - a) < G(y) for
   G(y) = max(0, |y| - 1 - 2 z(y)).

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13559_pumping_record_pairs/evidence/main.py

Runtime: about ten seconds; --quick takes about five.
"""

from __future__ import annotations

import math
import random
import sys
from fractions import Fraction

from sympy import n_order

from tools import Checker, evidence_parser

SEED = 13559
PAIRS = ((3, 1), (4, 1), (7, 2), (8, 2), (10, 3), (11, 3), (13, 4), (14, 4))
MINUS = float('-inf')


def step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def shape(big_k: int, a: int) -> tuple[str, int, int] | None:
    """Return ('zeros' or 'ones', n, least bits N must exceed) for a pair (K, a), or None if it has no shape."""
    t = big_k + a
    big_d = 3**big_k - 2**t
    if big_d <= 0:
        return None
    delta = 2 ** (t + a) - 3**big_k
    if 0 < delta < big_d:
        n = 0
        while Fraction(delta, big_d) < Fraction(1, 2 ** (n + 1)):
            n += 1
        return ('zeros', n, n + a + 2 + big_d.bit_length())
    if delta < 0 and -2 * delta < big_d:
        n = 1
        while Fraction(-delta, big_d) < Fraction(1, 2 ** (n + 1)):
            n += 1
        return ('ones', n, n + a + 1 + big_d.bit_length())
    return None


def member(big_k: int, a: int) -> tuple[int, int, int, str, int]:
    """Return (x, x', N, kind, n) for the least admissible N."""
    made = shape(big_k, a)
    if made is None:
        raise ValueError('no shape')
    kind, n, floor = made
    big_d = 3**big_k - 2 ** (big_k + a)
    modulus = big_d // math.gcd(big_d, 2**a - 1)
    order = 1 if modulus == 1 else int(n_order(2, modulus))
    big_n = order * -(-floor // order)
    big_m = (2**a - 1) * (2**big_n - 1) // big_d
    return (2**a * (2**big_k * big_m - 1), 3**big_k * big_m - 1, big_n, kind, n)


def reader_value(reader: tuple, word: str, from_top: bool) -> float:
    """Return the value of a max-plus reader on a word."""
    start, end, zero, one = reader
    size = len(start)
    best = list(start)
    for letter in word if from_top else reversed(word):
        matrix = one if letter == '1' else zero
        best = [max(best[i] + matrix[i][j] for i in range(size)) for j in range(size)]
    return max(best[j] + end[j] for j in range(size))


def random_reader(rng: random.Random, size: int) -> tuple:
    """Return a random max-plus reader with finite weights in {0, 1, 2, 3}."""
    def entry() -> float:
        return MINUS if rng.random() < 0.3 else float(rng.randint(0, 3))

    def matrix() -> list[list[float]]:
        return [[entry() for _ in range(size)] for _ in range(size)]

    start = [float(rng.randint(0, 3)) for _ in range(size)]
    end = [float(rng.randint(0, 3)) for _ in range(size)]
    return (start, end, matrix(), matrix())


def falling(y: int) -> int:
    """Return max(0, |y| - 1 - 2 z(y)) for the reader of clause (e)."""
    word = format(y, 'b')
    rest = word.lstrip('1')
    zeros = len(rest) - len(rest.lstrip('0'))
    return max(0, len(word) - 1 - 2 * zeros)


def check_pairs(checker: Checker, pairs: tuple[tuple[int, int], ...]) -> list[tuple[int, int, int, int, str, int]]:
    """Check clauses (a), (b) and (e) on the listed pairs; return their members."""
    members = []
    orbit = True
    shapes = True
    falls = True
    for big_k, a in pairs:
        x, target, big_n, kind, n = member(big_k, a)
        members.append((big_k, a, x, target, kind, n))
        value = x
        record = True
        letters = []
        for _ in range(big_k + a):
            record = record and value < target
            letters.append(value & 1)
            value = step(value)
        orbit = orbit and value == target and record and letters == [0] * a + [1] * big_k
        orbit = orbit and target - x == (2**a - 1) * 2**big_n
        first, second = (format(x + 1, 'b'), format(target + 1, 'b'))
        if kind == 'zeros':
            tail = first[1 + n :]
            shapes = shapes and first == '1' + '0' * n + tail and tail[0] == '1' and len(tail) == big_n - n
            shapes = shapes and second == '1' + '0' * (n + a) + tail
            if n >= 1:
                falls = falls and falling(x + 1) == big_n - 2 * n > max(0, big_n - 2 * n - a) == falling(target + 1)
        else:
            tail = first[n + 1 :]
            shapes = shapes and first == '1' * n + '0' + tail and len(tail) == big_n - n - 1
            shapes = shapes and second == '1' * (n + a) + '0' + tail
        print(f'  (K, a) = ({big_k}, {a}): {kind}, n = {n}, N = {big_n}')
    checker.check(
        f'on {len(pairs)} pairs (K, a): x\' = T^t(x) along 0^a 1^K, x\' is greater than every earlier term,'
        ' and y\' - y = (2^a - 1) 2^N',
        orbit,
    )
    checker.check(
        'on the same pairs: the numerals of y and y\' are 1 0^n s and 1 0^(n+a) s, or 1^n 0 r and'
        ' 1^(n+a) 0 r, with the n of the claim; the least pair is 1486, 2510',
        shapes and (members[0][2], members[0][3]) == (1486, 2510),
    )
    checker.check(
        'on the pairs of the first shape with n >= 1: G(y) = N - 2n and G(y\') = max(0, N - 2n - a) < G(y)'
        ' for G(y) = max(0, |y| - 1 - 2 z(y))',
        falls,
    )
    return members


def check_existence(checker: Checker) -> None:
    """Exhibit pairs of each shape for small thresholds and periods."""
    good = True
    for kind in ('zeros', 'ones'):
        for threshold in (1, 2, 3):
            for period in (1, 2, 6):
                found = None
                for big_k in range(1, 401):
                    low = math.floor(big_k * Fraction(58496, 100000) / 2) - 1
                    for a in range(max(1, low), low + 4):
                        made = shape(big_k, a) if a % period == 0 else None
                        if made is not None and made[0] == kind and made[1] >= threshold:
                            found = (big_k, a, made[1])
                            break
                    if found:
                        break
                good = good and found is not None
                print(f'  {kind}, n >= {threshold}, {period} | a: least (K, a, n) = {found}')
    checker.check(
        'for n_0 = 1, 2, 3 and the periods 1, 2, 6 there is a pair (K, a) of each shape with n >= n_0 and the'
        ' period dividing a, among K <= 400',
        good,
    )


def check_lemma(checker: Checker, readers: int) -> None:
    """Check Lemma 4.1 on random readers with nonnegative weights."""
    rng = random.Random(SEED)
    good = True
    for _ in range(readers):
        size = rng.randint(1, 3)
        reader = random_reader(rng, size)
        for _ in range(6):
            before = ''.join(rng.choice('01') for _ in range(rng.randint(0, 5)))
            after = ''.join(rng.choice('01') for _ in range(rng.randint(0, 5)))
            run = rng.randint(3, 7)
            for digit in '01':
                for from_top in (True, False):
                    short = reader_value(reader, before + digit * run + after, from_top)
                    longer = reader_value(reader, before + digit * (run + 6) + after, from_top)
                    good = good and longer >= short
    checker.check(
        f'on {readers} random max-plus readers of dimension at most 3 with weights at least 0: a run of at least'
        ' 3 equal digits made longer by 6 does not lower the value, in either reading order',
        good,
    )


def check_barrier(checker: Checker, members: list[tuple[int, int, int, int, str, int]], readers: int) -> None:
    """Check clause (d) on the pair of (14, 4), and that an odd a does not suffice."""
    rng = random.Random(SEED + 1)
    by_pair = {(big_k, a): (x, target, kind, n) for big_k, a, x, target, kind, n in members}
    x, target, _, n = by_pair[(14, 4)]
    first, second = (format(x + 1, 'b'), format(target + 1, 'b'))
    good = n >= 2
    for _ in range(readers):
        reader = random_reader(rng, 2)
        good = good and reader_value(reader, second, True) >= reader_value(reader, first, True)
    x, target, _, _ = by_pair[(10, 3)]
    first, second = (format(x + 1, 'b'), format(target + 1, 'b'))
    lower = 0
    for _ in range(200):
        reader = random_reader(rng, 2)
        if reader_value(reader, second, True) < reader_value(reader, first, True):
            lower += 1
    print(f'  readers of the control that fall on the pair of (10, 3): {lower} of 200')
    checker.check(
        f'on {readers} random readers of dimension 2 with weights at least 0 and the pair of (14, 4), n = 2 and'
        ' a = 4: G(y\') >= G(y); and on the pair of (10, 3), a odd, some reader of 200 has G(y\') < G(y)',
        good and lower >= 1,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    pairs = PAIRS if args.quick else (*PAIRS, (21, 6))
    members = check_pairs(checker, pairs)
    check_existence(checker)
    check_lemma(checker, 100 if args.quick else 300)
    check_barrier(checker, members, 10 if args.quick else 40)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
