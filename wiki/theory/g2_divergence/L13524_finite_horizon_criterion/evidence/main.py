#!/usr/bin/env python3
"""Checks for L13524 (a finite-horizon criterion for the conjecture).

C is the ordinary map: n/2 for even n and 3n + 1 for odd n. T is the
shortcut map: n/2 for even n and (3n + 1)/2 for odd n. For kappa > 0,
N'_kappa(X) counts the n <= X that have a time s <= 10.46 log n with
y = C^s(n) >= 3 and C^k(y) >= y for every 1 <= k <= kappa log n; N_kappa(X)
is the same with C^k(y) > y. Logarithms are natural.

Checks:

1. The constants, in ball arithmetic: 3/log(4/3) = 10.42817... < 10.46;
   p = log 2 / log(10/3) = 0.5757... > 1/2 and 1 - H_2(p) > 0;
   3/(2 log 2) = 2.16404...; 3/((2 - log2 3) log 2) = 3/log(4/3);
   eta = 1 - H_2(1/log2 3) = 0.0500444...; z^theta < 2 for
   theta = 1/log2 3 and z = theta/(1 - theta); 10.46 log 2 / 2 < 3.63.
   Two steps of clause (d) on small cases. For every 8 <= n < 2^12 and
   kappa = 1: whenever a time s <= 10.46 log n holds a witness, the least
   value of the orbit up to s is odd and is a witness. For 4 <= h <= 20
   and every q <= h - 1: the odd values of h bits that stay at or above
   themselves for q shortcut steps number at most 2^(h - eta q).
2. The residues modulo 3. For every start below 20000: after the first
   odd term no term of the orbit is divisible by 3. In the cycle 4, 2, 1
   the only term at least 3 is 4, and it falls at once.
3. The bijection of parity words. On each shell [2^m, 2^(m+1)), m from 4
   to 14, the first m shortcut parities take every word of length m
   exactly once.
4. Windows on the shell m = 14. Of the 114,688 windows of eight shortcut
   steps that start at one of the first seven positions, 8,512 start at a
   value y >= 3 and stay at or above it; each of these has b odd inputs
   with 10^b >= 2^8 3^b, so b >= 5; and at each position exactly
   2^6 * 93 = 5,952 starts have a window with at least five odd inputs.
5. The end of the word on the shell m = 14: the parity word of a start
   ends at ordinary time 14 + (its number of odd letters); 6,476 words
   end before time 21, 3,432 at 21 and 6,476 after it.
6. The skipped states. For every odd x below 20000 the ordinary state
   3x + 1 is even, and its next state is smaller.
7. A control on the map with 3n - 1, which has the cycles of 5 and of 17.
   The least term of each of these cycles is at least 3, is not divisible
   by 3 and never goes below itself. For X = 4096 and kappa = 12 the
   weak count of the control map is 2,394, more than X/2, and its strict
   count is 8; for the map with 3n + 1 both counts are 396, less than
   X/10.

8. The floor for the counts. For X = 4096 and kappa = 1 and 2, with
   M = ceil((kappa/2) log X) = 5 and 9: every n = 2^M m - 1 <= X has
   C^(2i)(n) = 3^i 2^(M-i) m - 1 and C^(2i+1)(n) = 3^(i+1) 2^(M-i) m - 2
   for i < M, all above n, and 2M >= kappa log n; there are
   floor((X + 1) / 2^M) = 128 and 8 of them; and the strict count at X is
   at least that number.

What the run cannot show: clauses (a) and (b) rest on a theorem on
predecessors whose density constant is 1/2^(2^(2^163)), and no computation
reaches it; clauses (c) and (d) are asymptotic, and the descent of a typical
path that clause (c) uses is not tested here. The counts of check 7 are data at one
small size. The program reads no input and writes no file. Exit status 0
means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13524_finite_horizon_criterion/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import math
import sys
from math import comb

from flint import arb, ctx

from tools import Checker, evidence_parser


def ordinary(x: int, sign: int = 1) -> int:
    """Return the ordinary map at x, with 3x + sign at odd x."""
    return x // 2 if x % 2 == 0 else 3 * x + sign


def shortcut(x: int) -> int:
    """Return the shortcut map at x."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def check_constants(checker: Checker) -> None:
    """Check the constants of the claim in ball arithmetic."""
    ctx.prec = 200
    ln2 = arb(2).log()
    d = 3 / (arb(4) / 3).log()
    checker.check(
        '3/log(4/3) lies between 10.42817 and 10.42818, below 10.46',
        bool(d > arb('10.42817')) and bool(d < arb('10.42818')),
    )
    p = ln2 / (arb(10) / 3).log()
    entropy = -(p * p.log() + (1 - p) * (1 - p).log()) / ln2
    checker.check(
        'p = log 2 / log(10/3) = 0.5757... > 1/2 and 1 - H_2(p) > 0',
        bool(abs(p - arb('0.5757')) < arb('1e-4')) and bool(entropy < 1),
    )
    checker.check(
        '3/(2 log 2) = 2.16404...',
        bool(abs(3 / (2 * ln2) - arb('2.16404')) < arb('1e-5')),
    )
    nu = 2 - arb(3).log() / ln2
    checker.check(
        'with nu = 2 - log2 3: 3/(nu log 2) = 3/log(4/3), the clock of clause (c)',
        bool(abs(3 / (nu * ln2) - d) < arb('1e-40')),
    )
    theta = ln2 / arb(3).log()
    eta = 1 + (theta * theta.log() + (1 - theta) * (1 - theta).log()) / ln2
    tilt = theta / (1 - theta)
    checker.check(
        'eta = 1 - H_2(1/log2 3) = 0.0500444..., and z^theta < 2 for z = theta/(1 - theta)',
        bool(abs(eta - arb('0.0500444')) < arb('1e-7')) and bool((theta * tilt.log()).exp() < 2),
    )
    checker.check(
        '10.46 log 2 / 2 < 3.63, the bound on the odd clock of clause (d)',
        bool(arb('10.46') * ln2 / 2 < arb('3.63')),
    )


def check_height(checker: Checker, top: int) -> None:
    """Check two steps of clause (d) on small cases."""
    ctx.prec = 200
    theta = arb(2).log() / arb(3).log()
    eta = 1 + (theta * theta.log() + (1 - theta) * (1 - theta).log()) / arb(2).log()
    # the least value up to a witness time is an odd witness
    good = True
    kappa = 1
    for n in range(8, 1 << 12):
        horizon = int(kappa * math.log(n))
        last = int(10.46 * math.log(n))
        orbit = [n]
        for _ in range(last + horizon):
            orbit.append(ordinary(orbit[-1]))
        least, at = n, 0
        for s in range(last + 1):
            if orbit[s] < least:
                least, at = orbit[s], s
            y = orbit[s]
            if y >= 3 and all(orbit[s + k] >= y for k in range(1, horizon + 1)):
                tail = [least]
                for _ in range(horizon):
                    tail.append(ordinary(tail[-1]))
                good = good and least % 2 == 1 and at <= s and all(value >= least for value in tail)
    checker.check('below 2^12, kappa = 1: the least value up to a witness time is an odd witness', good)
    # the values of h bits that stay at or above themselves for q shortcut steps
    few = True
    for bits in range(4, top + 1):
        stay = [0] * bits
        for m in range((1 << (bits - 1)) + 1, 1 << bits, 2):
            x = m
            for q in range(1, bits):
                x = shortcut(x)
                if x < m:
                    break
                stay[q] += 1
        for q in range(1, bits):
            few = few and bool(arb(stay[q]) <= (arb(2).log() * (bits - eta * q)).exp())
    checker.check(
        f'for 4 <= h <= {top} and q <= h - 1, at most 2^(h - eta q) odd values of h bits stay at or above'
        ' themselves for q shortcut steps',
        few,
    )


def check_residues(checker: Checker) -> None:
    """Check that no term after the first odd term is divisible by 3."""
    good = True
    for n in range(1, 20000):
        x = n
        seen_odd = False
        while x != 1:
            if seen_odd and x % 3 == 0:
                good = False
            if x % 2:
                seen_odd = True
            x = ordinary(x)
    checker.check(
        'below 20000: after the first odd term no term is divisible by 3', good
    )
    checker.check(
        'the cycle of 1 is 4, 2, 1, and 4 falls at once',
        [ordinary(4), ordinary(2), ordinary(1)] == [2, 1, 4] and ordinary(4) < 4,
    )


def check_words(checker: Checker, top: int) -> None:
    """Check the bijection between a shell and the parity words."""
    good = True
    for m in range(4, top + 1):
        words = set()
        for n in range(2**m, 2 ** (m + 1)):
            x = n
            word = 0
            for i in range(m):
                word |= (x % 2) << i
                x = shortcut(x)
            words.add(word)
        good = good and len(words) == 2**m
    checker.check(
        f'on each shell, m = 4 to {top}, every parity word occurs exactly once', good
    )


def check_windows(checker: Checker) -> None:
    """Check the windows of eight shortcut steps and the ends of the words on one shell."""
    m, length = 14, 8
    total = 0
    surviving = 0
    weight = True
    at_position = [0] * (m - length + 1)
    ends = {}
    for n in range(2**m, 2 ** (m + 1)):
        xs = [n]
        for _ in range(m + length):
            xs.append(shortcut(xs[-1]))
        word = [x % 2 for x in xs[:m]]
        end = m + sum(word)
        ends[end] = ends.get(end, 0) + 1
        for i in range(m - length + 1):
            total += 1
            ones = sum(word[i : i + length])
            if ones >= 5:
                at_position[i] += 1
            y = xs[i]
            if y >= 3 and all(xs[i + k] >= y for k in range(1, length + 1)):
                surviving += 1
                weight = weight and 10**ones >= 2**length * 3**ones and ones >= 5
    checker.check(
        '114,688 windows, of which 8,512 start at y >= 3 and stay at or above it',
        total == 114688 and surviving == 8512,
    )
    checker.check('each of them has 10^b >= 2^8 3^b, so b >= 5 odd inputs', weight)
    expected = 2 ** (m - length) * sum(comb(length, j) for j in range(5, length + 1))
    checker.check(
        'at each position exactly 5,952 starts have a window with at least five odd inputs',
        expected == 5952 and all(count == expected for count in at_position),
    )
    before = sum(count for end, count in ends.items() if end < 21)
    after = sum(count for end, count in ends.items() if end > 21)
    checker.check(
        'the words end before, at and after ordinary time 21 in 6,476, 3,432 and 6,476 cases',
        (before, ends.get(21, 0), after) == (6476, 3432, 6476) and comb(14, 7) == 3432,
    )


def check_skipped(checker: Checker) -> None:
    """Check that the state skipped by a shortcut step falls at once."""
    good = all(
        (3 * x + 1) % 2 == 0 and ordinary(3 * x + 1) < 3 * x + 1
        for x in range(1, 20000, 2)
    )
    checker.check(
        'for odd x below 20000, 3x + 1 is even and its next state is smaller', good
    )


def count(bound: int, kappa: int, sign: int, strict: bool) -> int:
    """Return the weak or strict count up to bound, for the map with 3n + sign."""
    hits = 0
    for n in range(2, bound + 1):
        horizon = math.floor(10.46 * math.log(n))
        tests = math.floor(kappa * math.log(n))
        xs = [n]
        for _ in range(horizon + tests):
            xs.append(ordinary(xs[-1], sign))
        for s in range(horizon + 1):
            y = xs[s]
            if y < 3:
                continue
            later = xs[s + 1 : s + tests + 1]
            if all(x > y for x in later) if strict else all(x >= y for x in later):
                hits += 1
                break
    return hits


def check_control(checker: Checker) -> None:
    """Check the cycles of the control map and compare the counts of the two maps."""
    good = True
    for least, period in ((5, 5), (17, 18)):
        x = least
        cycle = []
        for _ in range(period):
            cycle.append(x)
            x = ordinary(x, -1)
        good = (
            good
            and x == least
            and min(cycle) == least
            and least >= 3
            and least % 3 != 0
        )
    checker.check(
        'the map with 3n - 1 has the cycles of 5 and 17, with least terms 5 and 17',
        good,
    )
    bound = 4096
    counts = (
        count(bound, 12, 1, False),
        count(bound, 12, 1, True),
        count(bound, 12, -1, False),
        count(bound, 12, -1, True),
    )
    checker.check(
        'X = 4096, kappa = 12: weak and strict counts 396 and 396 for 3n + 1,'
        ' 2,394 and 8 for 3n - 1',
        counts == (396, 396, 2394, 8),
    )


def check_floor(checker: Checker) -> None:
    """Check the floor for the counts given by the starts 2^M m - 1."""
    bound = 4096
    good = True
    numbers = []
    for kappa in (1, 2):
        rises = math.ceil(kappa / 2 * math.log(bound))
        starts = [
            2**rises * m - 1 for m in range(1, bound) if 2**rises * m - 1 <= bound
        ]
        numbers.append((rises, len(starts)))
        good = good and len(starts) == (bound + 1) // 2**rises
        for n in starts:
            m = (n + 1) // 2**rises
            x = n
            for i in range(rises):
                good = good and x == 3**i * 2 ** (rises - i) * m - 1
                x = ordinary(x)
                good = good and x == 3 ** (i + 1) * 2 ** (rises - i) * m - 2 and x > n
                x = ordinary(x)
                good = good and x > n
            good = good and x == 3**rises * m - 1 and 2 * rises >= kappa * math.log(n)
        good = good and count(bound, kappa, 1, True) >= len(starts)
    checker.check(
        'X = 4096, kappa = 1 and 2: the 128 and 8 starts 2^M m - 1 (M = 5 and 9) rise for'
        ' 2M steps, and the strict count is at least their number',
        good and numbers == [(5, 128), (9, 8)],
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_constants(checker)
    check_height(checker, 14 if args.quick else 20)
    check_residues(checker)
    check_words(checker, 12 if args.quick else 14)
    check_windows(checker)
    check_skipped(checker)
    check_control(checker)
    check_floor(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
