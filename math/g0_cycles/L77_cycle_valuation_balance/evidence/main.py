#!/usr/bin/env python3
"""Evidence for L77 (cycle valuation balance, map T).

What this checks
----------------
1. Integer fixtures: the four known T-cycles on Z \\ {0} (through 1,
   -1, -5, -17), each recomputed here by direct T-iteration (the map
   is applied through a claim-local signed step: the shared map
   guards the positive domain, while the claim is stated on all
   nonzero integers). For each cycle: (i) the product identity
   Pi(3y_i + 1) = 2^n Pi(y_i) exactly; (ii) the per-prime valuation
   balance over the FULL joint prime support of {y_i} and
   {3y_i + 1} (complete factorizations via deterministic Miller-Rabin
   + Pollard rho), including Sigma v_2 = n; (iii) support closure in
   both directions; and the p = 3 corollary (no cycle element is
   divisible by 3).
2. Rational word traversals: clause (i) is telescoping algebra valid
   over Q. For EVERY parity word with at least one odd step up to
   length 8 (--quick) or 12 (full), build the exact rational fixed
   point (tools realizer), traverse the word over Fractions,
   confirm the traversal returns to its start, and check (i) exactly
   with "odd elements" read off the word -- then repeat with every
   word doubled (non-minimal traversal, elements with multiplicity
   2). The identity never uses minimality, positivity, or
   integrality, and these legs would catch any smuggled use.
3. Mutation falsifiability: perturbed balances (2^(n+1) in place of
   2^n; one factor dropped) must FAIL on every integer fixture --
   the harness can detect a false identity.

Exact arithmetic only (integers and Fractions; no floats).
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.7 s (default = full).
"""

import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

from tools import Checker, evidence_parser, realizer, vp

sys.path.insert(0, str(Path(__file__).parent))
from util.factor import factorize  # noqa: E402  (claim-local util)

CYCLE_SEEDS = (1, -1, -5, -17)


def t_signed(x: int) -> int:
    """The shortcut map T on Z \\ {0} (both signs; exact division)."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def t_cycle(seed: int) -> list[int]:
    """The T-cycle through ``seed`` (all four seeds lie ON a cycle)."""
    cycle, x = [seed], t_signed(seed)
    while x != seed:
        cycle.append(x)
        x = t_signed(x)
    return cycle


def check_integer_fixture(checker: Checker, seed: int) -> None:
    cycle = t_cycle(seed)
    n = len(cycle)
    odds = [y for y in cycle if y % 2 != 0]
    k = len(odds)
    checker.check(f'cycle({seed}): k >= 1', k >= 1)
    # (i) product identity, integer form
    lhs = 1
    rhs = 2**n
    for y in odds:
        lhs *= 3 * y + 1
        rhs *= y
    checker.check(f'cycle({seed}): (i) product identity', lhs == rhs)
    # (ii) valuation balance over the full joint support
    support: set[int] = set()
    for y in odds:
        support |= set(factorize(3 * y + 1))
        support |= set(factorize(y))
    odd_support = sorted(support - {2})
    v2_sum = sum(vp(abs(3 * y + 1), 2) for y in odds)
    checker.check(f'cycle({seed}): (ii) v_2 sum = n', v2_sum == n)
    balanced = all(
        sum(vp(abs(3 * y + 1), p) for y in odds)
        == sum(vp(abs(y), p) for y in odds)
        for p in odd_support
    )
    checker.check(
        f'cycle({seed}): (ii) odd-prime balance over {len(odd_support)} '
        'support primes', balanced)
    # (iii) support closure, both directions
    left = set().union(*(set(factorize(3 * y + 1)) for y in odds)) - {2}
    right = set().union(*(set(factorize(y)) for y in odds)) - {2}
    checker.check(f'cycle({seed}): (iii) support closure', left == right)
    # p = 3 corollary: no cycle element divisible by 3
    checker.check(f'cycle({seed}): p = 3 corollary',
                  all(x % 3 != 0 for x in cycle))
    # mutation legs: perturbed balances must fail
    checker.check(f'cycle({seed}): mutation 2^(n+1) fails',
                  lhs != 2 * rhs)
    checker.check(f'cycle({seed}): mutation dropped factor fails',
                  lhs // (3 * odds[0] + 1) != rhs)


def check_word_traversals(checker: Checker, max_length: int) -> None:
    words = failures = 0
    for length in range(1, max_length + 1):
        for bits in product((0, 1), repeat=length):
            if 1 not in bits:
                continue  # no odd step: no odd elements, rho = 0
            for word in (bits, bits + bits):  # minimal + doubled
                x0 = realizer(word)
                x, odds = x0, []
                for bit in word:
                    if bit:
                        odds.append(x)
                        x = (3 * x + 1) / 2
                    else:
                        x = x / 2
                words += 1
                lhs = Fraction(1)
                rhs = Fraction(2) ** len(word)
                for y in odds:
                    lhs *= 3 * y + 1
                    rhs *= y
                if x != x0 or lhs != rhs:
                    failures += 1
    checker.check(
        f'(i) exact on {words} rational word traversals '
        f'(all words to length {max_length}, plus doubled)', failures == 0)


def main() -> int:
    arguments = evidence_parser(
        'Verify L77 (cycle valuation balance, map T): product identity, '
        'per-prime valuation balance, and support closure on the four '
        'known T-cycles over Z \\ {0}; the product identity exactly on '
        'the rational fixed-point traversal of every short parity word; '
        'mutation falsifiability.').parse_args()
    checker = Checker()
    for seed in CYCLE_SEEDS:
        check_integer_fixture(checker, seed)
    check_word_traversals(checker, 8 if arguments.quick else 12)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
