#!/usr/bin/env python3
"""Evidence for L169 (index-fixed record identity).

What this checks
----------------
1. Order sanity: ord(2 mod p^j) = (p-1) p^{j-1} for p = 3
   (j <= 8 quick / 20 full) and p = 5 (j <= 6 quick / 12 full) --
   the display fact behind "2 is invertible with large order";
   the claim itself only needs invertibility.
2. Window identity (a): on full orbits of all three drivers
   (3x+1 from 27, 41 odd steps; 3n-1 from 17, into its cycle;
   5x+1 from 7, 120 steps quick / 500 full), at EVERY position
   k >= j-1 and every depth j in the grid, the window sum
   d sum_{m<j} q^m 2^{-(A_k - A_{k-m})} mod p^j equals the
   directly computed (q n_k + d) mod p^j.
3. Cocycle recursion (b): at every k, the recursion value from the
   true seed equals the direct record.
4. Seed washout (c): the recursion run from WRONG seeds (0 and the
   abstract convention seed d) disagrees with the direct record
   somewhere before index j for at least one wrong seed at the
   deepest tabled depth (can-fail sanity that washout is not
   vacuous) and agrees identically from index j on.
5. Window exactness: whenever two positions of a run share the
   same (j-1)-letter window, their records agree (the functional
   claim of (a), checked pairwise on real repeats), the repeat
   groups at j = 3 include pairs with DIFFERENT following letter
   a_k (a_k provably absent from the window), and at j = 3 some
   pair of positions with equal 1-letter suffix has different
   records (the window is minimal: a_{k-2} is load-bearing).
6. Excluded atom (_proof.md remark): at every position k >= 1 of every
   run, R_{k,2} != d mod p^2, while some run's SEED (27 under
   3x+1 has n_0 = 27 divisible by 3) does hit it at k = 0.

Exact integer arithmetic throughout (records as Python ints mod
p^j; inverses via pow(2, -1, p^j)). Deterministic. Exit 0 = green.

Runtime: ~0.05 s (--quick), ~0.1 s (full; the cost is the 500-step
5x+1 orbit at growing bit-size and the j <= 20 order table).
"""

from __future__ import annotations

import sys
from typing import Any

from tools import Checker, evidence_parser

arguments = evidence_parser(
    'Verify L169: the index-fixed window identity, the O(1) cocycle '
    'recursion, seed washout, and the excluded depth-2 atom, fresh '
    'on all three drivers.'
).parse_args()
checker = Checker()

# Drivers: (name, q, d, p, seed, odd-step count; None = run to 1).
five_steps = 120 if arguments.quick else 500
DRIVERS = [
    ('3x+1', 3, 1, 3, 27, None),
    ('3n-1', 3, -1, 3, 17, 60),
    ('5x+1', 5, 1, 5, 7, five_steps),
]
DEPTHS = {3: [2, 3, 4, 5, 6, 8, 10, 12], 5: [2, 3, 4, 5, 6]}


def orbit_letters(q: Any, d: Any, n0: Any, steps: Any) -> Any:
    """Odd points and letters of the odd-step map from odd n0."""
    points, letters = [n0], []
    n = n0
    while steps is None or len(letters) < steps:
        value = q * n + d
        a = (value & -value).bit_length() - 1
        n = value >> a
        letters.append(a)
        points.append(n)
        if steps is None and n == 1:
            break
    return points, letters


# --- 1. order sanity ----------------------------------------------
order_cap = {3: 8, 5: 6} if arguments.quick else {3: 20, 5: 12}
orders_ok = True
for p in (3, 5):
    for j in range(1, order_cap[p] + 1):
        modulus, order = p**j, (p - 1) * p ** (j - 1)
        if pow(2, order, modulus) != 1:
            orders_ok = False
        # Maximality: 2^(order/r) != 1 for the prime divisors of order.
        for r in {2, p}:
            if order % r == 0 and pow(2, order // r, modulus) == 1:
                orders_ok = False
checker.check('ord(2 mod p^j) = (p-1) p^(j-1) on the tabled grid', orders_ok)

# --- 2-5. per-driver runs -----------------------------------------
identity_ok = recursion_ok = True
washout_ok = window_exact_ok = True
excluded_ok = True
seed_atom_hits = 0
for _name, q, d, p, n0, steps in DRIVERS:
    points, letters = orbit_letters(q, d, n0, steps)
    count = len(letters)
    prefix = [0]
    for a in letters:
        prefix.append(prefix[-1] + a)
    for j in DEPTHS[p]:
        modulus = p**j
        inv2 = pow(2, -1, modulus)
        direct = [(q * points[k] + d) % modulus for k in range(count)]

        # (a) window identity at every k >= j-1.
        for k in range(j - 1, count):
            total = 0
            for m in range(j):
                gap = prefix[k] - prefix[k - m] if m <= k else None
                # k >= j-1 >= m guarantees m <= k; keep the guard
                # to make index errors loud rather than wrapped.
                if not (gap is not None):
                    raise AssertionError('check failed: gap is not None')
                total += pow(q, m, modulus) * pow(inv2, gap, modulus)
            if d * total % modulus != direct[k]:
                identity_ok = False

        # (b) recursion from the true seed.
        value = direct[0]
        for k in range(count - 1):
            value = (d + q * pow(inv2, letters[k], modulus) * value) % modulus
            if value != direct[k + 1]:
                recursion_ok = False
            value = direct[k + 1]

        # (c) washout: wrong seeds agree from index j on.
        disagreed_early = False
        for wrong in (0, d % modulus):
            value = wrong
            for k in range(count - 1):
                value = (d + q * pow(inv2, letters[k], modulus) * value) % modulus
                if k + 1 >= j and value != direct[k + 1]:
                    washout_ok = False
                if k + 1 < j and value != direct[k + 1]:
                    disagreed_early = True
        if j == max(DEPTHS[p]) and not disagreed_early:
            washout_ok = False  # can-fail leg: washout must be real

        # Window exactness: equal (j-1)-letter windows force equal
        # records; at j = 3 the repeat groups must include pairs
        # with different following letter a_k (a_k absent from the
        # window) and some equal-1-letter-suffix pair must have
        # different records (minimality: a_{k-2} load-bearing).
        groups = {}
        for k in range(j - 1, count):
            window = tuple(letters[k - j + 1 : k])
            groups.setdefault(window, []).append(k)
        saw_ak_variation = False
        for members in groups.values():
            records = {direct[k] for k in members}
            if len(records) != 1:
                window_exact_ok = False
            if len({letters[k] for k in members if k < count}) > 1:
                saw_ak_variation = True
        if j == 3:
            if not saw_ak_variation:
                window_exact_ok = False
            suffix_records = {}
            for k in range(j - 1, count):
                suffix_records.setdefault(letters[k - 1], set()).add(direct[k])
            if not any(len(s) > 1 for s in suffix_records.values()):
                window_exact_ok = False

    # (remark) excluded atom at depth 2, from index 1 on.
    modulus = p * p
    for k in range(1, count):
        if (q * points[k] + d) % modulus == d % modulus:
            excluded_ok = False
    if (q * points[0] + d) % modulus == d % modulus:
        seed_atom_hits += 1

checker.check('window identity (a) exact at every (k, j) tabled', identity_ok)
checker.check('cocycle recursion (b) exact at every step', recursion_ok)
checker.check(
    'seed washout (c): wrong seeds converge by index j, not before',
    washout_ok,
)
checker.check(
    'window exactness: equal windows force equal records; a_k '
    'varies inside repeat groups; 1-letter suffixes do not suffice',
    window_exact_ok,
)
checker.check(
    'excluded atom d mod p^2 never hit at k >= 1; hit by the 3|n_0 seed at k = 0',
    excluded_ok and seed_atom_hits == 1,
)

sys.exit(checker.finish())
