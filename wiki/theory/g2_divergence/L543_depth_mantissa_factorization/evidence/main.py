#!/usr/bin/env python3
"""Finite checks for the proposed L543 depth--mantissa filing.

The claim has an elementary identity layer and a quoted source-registry
bookkeeping layer.  This program checks only the former:

1. for every distinct pair of positive odd integers below the selected bound,
   the exact factorization of v_2(x-x') by depths d=v_2(x+1) and odd
   mantissas m=(x+1)/2^d;
2. on the same pairs and every relevant scale, high-scale agreement forces
   equal depth and the asserted mantissa agreement;
3. for every dyadic block B_j through the selected j bound, distinct entries
   cannot agree modulo 2^ell when ell>=j;
4. for every positive Syracuse-letter word of total budget E<=10, exhaustive
   residue enumeration verifies the precise realizer-class statement:
   exact realizers form one class modulo 2^(E+1), hence occupy one class
   modulo 2^E; after an odd arrival class modulo 2^ell is prescribed
   (ell=1..4), exactly one start class modulo 2^(E+ell) realizes the word
   and lands there;
5. for every word of budget E<=8, every odd arrival class modulo 2^ell
   (ell<=3), and every block B_j through j=13, the number of in-block starts
   realizing the word into that class is at most max(1, 2^(j-E-ell)) -- at
   most one once E+ell>=j (clause (e)).

Leg 4 also preserves a negative control: the stronger sentence "exact
realizers form the entire class modulo 2^E" is false already for the word
(1,), because x=1 and x=3 are the same class modulo 2 but only x=3 has first
Syracuse letter 1.  The proposed card therefore says "occupy" modulo 2^E and
uses the exact modulus 2^(E+1) for the unconditioned realizer class.

All verdict paths use Python integers only, and every checked condition and
helper guard raises explicitly rather than using bare ``assert``, so every
check survives ``python -O``.  ``--quick`` uses odd x<2^11 and blocks j<=10; the
default uses odd x<2^13 and blocks j<=12.  Both enumerate all letter words
through E=10, all arrival scales ell<=4, and the full clause (e) supply grid.

Expected runtime: seconds.  Exit 0 means every stated finite check passed; it
is not an independent verification or a warrant for quoted registry prose.
"""

from __future__ import annotations

import itertools
import sys
import time
from collections.abc import Callable, Iterator

from tools import Checker, evidence_parser


class CheckFailure(Exception):
    """A checked condition failed; carries the counterexample context."""


def ensure(condition: bool, *context: object) -> None:
    """Raise ``CheckFailure`` with ``context`` unless ``condition`` holds."""
    if not condition:
        raise CheckFailure(context)


def v2(n: int) -> int:
    """The 2-adic valuation of a nonzero integer."""
    if not (n != 0):
        raise AssertionError('check failed: n != 0')
    n = abs(n)
    return (n & -n).bit_length() - 1


def depth_mantissa(x: int) -> tuple[int, int]:
    """Return d,m with x+1=2^d m and m odd, for positive odd x."""
    if not (x > 0 and x & 1):
        raise AssertionError('check failed: x > 0 and x & 1')
    d = v2(x + 1)
    m = (x + 1) >> d
    if not (d >= 1 and m & 1 and x + 1 == (1 << d) * m):
        raise AssertionError('check failed: d >= 1 and m & 1 and x + 1 == (1 << d) * m')
    return d, m


def syracuse_letter(x: int) -> tuple[int, int]:
    """One odd-to-odd plus-lane step, returned as (arrival, valuation)."""
    if not (x > 0 and x & 1):
        raise AssertionError('check failed: x > 0 and x & 1')
    y = 3 * x + 1
    a = v2(y)
    arrival = y >> a
    if not (arrival > 0 and arrival & 1 and y == (1 << a) * arrival):
        raise AssertionError(
            'check failed: arrival > 0 and arrival & 1 and y == (1 << a) * arrival'
        )
    return arrival, a


def realize_word(x: int, word: tuple[int, ...]) -> tuple[bool, int]:
    """Whether x has exactly this Syracuse-letter prefix, and its endpoint."""
    if not (x > 0 and x & 1):
        raise AssertionError('check failed: x > 0 and x & 1')
    for wanted in word:
        x, got = syracuse_letter(x)
        if got != wanted:
            return False, x
    return True, x


def compositions(total: int) -> Iterator[tuple[int, ...]]:
    """All ordered compositions of positive integer ``total``."""
    if not (total >= 1):
        raise AssertionError('check failed: total >= 1')
    for cuts in range(1 << (total - 1)):
        word: list[int] = []
        last = 0
        for position in range(1, total):
            if cuts & (1 << (position - 1)):
                word.append(position - last)
                last = position
        word.append(total - last)
        yield tuple(word)


def check_factorization(bound: int) -> None:
    """Check factorization."""
    odds = list(range(1, bound, 2))
    registers = {x: depth_mantissa(x) for x in odds}
    pair_count = 0
    for x, xp in itertools.combinations(odds, 2):
        pair_count += 1
        d, m = registers[x]
        dp, mp = registers[xp]
        actual = v2(x - xp)
        if d != dp:
            ensure(actual == min(d, dp), x, xp, d, dp, actual)
        else:
            ensure(m != mp)
            ensure(actual == d + v2(m - mp), x, xp, d, m, mp, actual)
            ensure(actual >= d + 1)
    print(f'    factorization: {pair_count} distinct odd pairs below {bound}')


def check_expulsion(bound: int) -> None:
    """Check expulsion."""
    odds = list(range(1, bound, 2))
    registers = {x: depth_mantissa(x) for x in odds}
    scale_count = 0
    max_ell = bound.bit_length() + 1
    for x, xp in itertools.combinations(odds, 2):
        d, m = registers[x]
        dp, mp = registers[xp]
        for ell in range(1, max_ell + 1):
            if ell <= min(d, dp) or (x - xp) % (1 << ell):
                continue
            scale_count += 1
            ensure(d == dp)
            ensure(ell > d)
            ensure((m - mp) % (1 << (ell - d)) == 0)
            ensure(v2(m - mp) >= ell - d)
    print(
        f'    expulsion: {scale_count} high-scale congruences checked (ell<={max_ell})'
    )


def check_block_supply(max_j: int) -> None:
    """Check block supply."""
    pair_count = 0
    for j in range(1, max_j + 1):
        odds = range((1 << j) | 1, 1 << (j + 1), 2)
        for x, xp in itertools.combinations(odds, 2):
            pair_count += 1
            ensure(0 < xp - x < 1 << j)
            for ell in range(j, max_j + 2):
                ensure((xp - x) % (1 << ell) != 0)
    print(f'    block supply: {pair_count} in-block odd pairs through B_{max_j}')


def check_realizer_classes(max_budget: int = 10, max_ell: int = 4) -> None:
    """Check realizer classes."""
    word_count = 0
    pinned_class_count = 0
    for E in range(1, max_budget + 1):
        for word in compositions(E):
            word_count += 1

            # Exact realizers form one class modulo 2^(E+1).  This entails
            # the quoted weaker phrase "occupy one class modulo 2^E".
            modulus = 1 << (E + 1)
            exact = [x for x in range(1, modulus, 2) if realize_word(x, word)[0]]
            ensure(len(exact) == 1, word, E, exact)
            ensure(len({x % (1 << E) for x in exact}) == 1)

            # Pin every possible odd arrival class at scales 1..max_ell.
            # In one complete start residue system modulo 2^(E+ell), each
            # odd arrival class is attained by exactly one exact realizer.
            for ell in range(1, max_ell + 1):
                start_modulus = 1 << (E + ell)
                by_arrival: dict[int, list[int]] = {
                    c: [] for c in range(1, 1 << ell, 2)
                }
                for x in range(1, start_modulus, 2):
                    realized, arrival = realize_word(x, word)
                    if realized:
                        by_arrival[arrival % (1 << ell)].append(x)
                ensure(
                    all(len(xs) == 1 for xs in by_arrival.values()),
                    word,
                    ell,
                    by_arrival,
                )
                pinned_class_count += len(by_arrival)

    # Falsifiability/off-by-one control for the tempting stronger wording.
    ensure(realize_word(1, (1,))[0] is False)
    ensure(realize_word(3, (1,))[0] is True)
    ensure(1 % 2 == 3 % 2)
    ensure(1 % 4 != 3 % 4)

    ensure(word_count == (1 << max_budget) - 1)
    print(
        f'    realizers: all {word_count} words with E<={max_budget}; '
        f'{pinned_class_count} pinned odd-arrival classes through ell={max_ell}'
    )
    print(
        '    negative control: modulus 2^E is containment only; '
        'exact unpinned modulus is 2^(E+1)'
    )


def check_realizer_supply(max_budget: int, max_ell: int, max_j: int) -> None:
    """Check realizer supply."""
    row_count = 0
    dead_count = 0
    tight_count = 0
    for E in range(1, max_budget + 1):
        for word in compositions(E):
            for ell in range(1, max_ell + 1):
                start_modulus = 1 << (E + ell)
                # By clause (d), each odd arrival class modulo 2^ell is hit
                # by exactly one start class modulo 2^(E+ell); recover them.
                starts: dict[int, int] = {}
                for x in range(1, start_modulus, 2):
                    realized, arrival = realize_word(x, word)
                    if realized:
                        starts[arrival % (1 << ell)] = x
                ensure(len(starts) == 1 << (ell - 1), word, ell, starts)
                for residue in starts.values():
                    for j in range(1, max_j + 1):
                        low, high = 1 << j, 1 << (j + 1)
                        first = low + ((residue - low) % start_modulus)
                        count = (
                            0
                            if first >= high
                            else 1 + (high - 1 - first) // start_modulus
                        )
                        bound = max(1, (1 << j) // start_modulus)
                        ensure(count <= bound, word, ell, j, count, bound)
                        if E + ell >= j:
                            ensure(count <= 1, word, ell, j, count)
                            dead_count += 1
                        if count == bound:
                            tight_count += 1
                        row_count += 1
    print(
        f'    realizer supply: {row_count} (word, arrival class, block) rows '
        f'through E<={max_budget}, ell<={max_ell}, B_{max_j}; every count <= '
        f'max(1, 2^(j-E-ell)), {tight_count} rows attain the bound, and all '
        f'{dead_count} rows with E+ell>=j hold at most one realizer'
    )


def record(checker: Checker, name: str, fn: Callable[[], None]) -> None:
    """Compute record."""
    try:
        fn()
    except (CheckFailure, AssertionError) as error:
        checker.check(name, False, repr(error))
    else:
        checker.check(name, True)


def main() -> None:
    """Run the evidence verification suite."""
    args = evidence_parser(
        "Verify L543's elementary depth--mantissa factorization, "
        'high-scale expulsion, in-block supply death, corrected '
        'Syracuse-word realizer-class law, and per-block realizer '
        'supply ceiling.',
    ).parse_args()
    checker = Checker()
    bound = 1 << (11 if args.quick else 13)
    max_j = 10 if args.quick else 12

    started = time.monotonic()
    record(
        checker,
        f"depth--mantissa factorization on all odd pairs x,x'<{bound}",
        lambda: check_factorization(bound),
    )
    record(
        checker,
        f"high-scale expulsion on all odd pairs x,x'<{bound}",
        lambda: check_expulsion(bound),
    )
    record(
        checker,
        f'in-block supply death on every odd pair through B_{max_j}',
        lambda: check_block_supply(max_j),
    )
    record(
        checker,
        'Syracuse-word realizer classes for every budget E<=10, ell<=4',
        check_realizer_classes,
    )
    record(
        checker,
        'realizer supply per block: at most max(1, 2^(j-E-l)) starts',
        lambda: check_realizer_supply(max_budget=8, max_ell=3, max_j=13),
    )
    elapsed = time.monotonic() - started
    print(f'L543 finite checks completed in {elapsed:.3f}s')
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
