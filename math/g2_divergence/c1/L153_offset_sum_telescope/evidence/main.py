#!/usr/bin/env python3
"""Evidence for L153 (offset sum telescope).

What this checks
----------------
1. [A] Telescoping identity: on every enumerated backward chain
   (both signs; all chains from the seed set with branch exponents
   m <= M_MAX and length <= L_MAX, every step's integrality and
   oddness verified), the product of (1 - eps 2^(-m_i)/u_i) equals
   3^L u_end / (2^A u_start) as exact Fractions.
2. [B] Lattice dichotomy: on the same enumeration, the product is of
   the form 3^a 2^s (integers a, s) iff u_end = 3^v3(u_end) u_start
   -- the two sides tested independently (strip factors 2 and 3 from
   the product versus endpoint comparison), plus a >= 0 and the
   fertile/tail split of the on-lattice chains.
3. [C] Explicit -1 relations: the root 1 -> 1 (m = 1), the {5, 7}
   cycle (product exactly 9/8), the 17-cycle (product exactly
   2187/2048), the +1 root 1 -> 1 (m = 2) -- every step's
   integrality verified, offset sums checked in the exact form
   (#log2 3 terms, integer part).
4. [D] 3-power tails: +1 chains 1 -> 5 -> 3 (27/32) and
   5 -> 53 -> 35 -> 23 -> 15 (243/256), -1 chain 1 -> 3 (9/8) --
   each verified on-lattice and non-closed, and 9/8 equals the
   {5, 7} closed value (lattice values do not separate closed
   relations from tails).
5. [E] Cycle boxes for claim (d): the +1 forward odd map
   w -> (3w + 1)/2^v2(3w + 1) has NO odd n in [3, BOX] returning to
   itself within 40 odd steps (a hit would be a nontrivial 3n+1
   cycle -- a freeze-and-escalate event); the -1 control box on the
   same range returns exactly the known cycle member sets {1},
   {5, 7}, {17, 25, 37, 41, 55, 61, 91} -- the search has teeth.

Exact integer / Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: --quick (seeds {1, 5, 7}, length <= 4, m <= 6, box 10^4)
well under 1 s; default (seeds {1, 5, 7, 11, 13}, length <= 6,
m <= 8, box 10^6; 8,448 chains) about five seconds, dominated by
the cycle boxes.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

KNOWN_NEG_CYCLES = ({1}, {5, 7}, {17, 25, 37, 41, 55, 61, 91})


# ------------------------------------------------------------------ chains

def child(u, m, eps):
    """The backward step (2^m u - eps)/3, or None if not an odd
    positive integer."""
    numerator = (u << m) - eps
    if numerator <= 0 or numerator % 3:
        return None
    v = numerator // 3
    return v if v % 2 else None


def enumerate_chains(seed, eps, l_max, m_max):
    """All backward chains u_1 = seed, ..., u_{L+1}, 1 <= L <= l_max,
    m_i <= m_max, as (members, exponents) pairs, depth-first."""
    chains = []
    stack = [((seed,), ())]
    while stack:
        members, exponents = stack.pop()
        if len(exponents) == l_max:
            continue
        for m in range(1, m_max + 1):
            v = child(members[-1], m, eps)
            if v is not None:
                extended = (members + (v,), exponents + (m,))
                chains.append(extended)
                stack.append(extended)
    return chains


def chain_product(members, exponents, eps):
    """prod (1 - eps 2^(-m_i)/u_i), exactly."""
    product = Fraction(1)
    for u, m in zip(members, exponents):
        product *= Fraction((u << m) - eps, u << m)
    return product


def strip_23(n):
    """Remove all factors 2 and 3."""
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    return n


def v3(n):
    a = 0
    while n % 3 == 0:
        n //= 3
        a += 1
    return a


# -------------------------------------------------------------- cycle boxes

def forward_odd(w, eps):
    """f_eps(w) = (3w + eps)/2^v2(3w + eps) for odd w."""
    n = 3 * w + eps
    while n % 2 == 0:
        n //= 2
    return n


def returning_members(box, eps, steps=40):
    """Odd n in [1, box] whose forward orbit returns to n within
    `steps` odd steps."""
    hits = set()
    for n in range(1, box + 1, 2):
        w = n
        for _ in range(steps):
            w = forward_odd(w, eps)
            if w == n:
                hits.add(n)
                break
    return hits


# --------------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L153: the offset sum telescope, the 2-3 lattice '
        'dichotomy (closed or 3-power tail), the explicit relations '
        'of both signs, and the cycle boxes.').parse_args()
    if arguments.quick:
        seeds, l_max, m_max, box = (1, 5, 7), 4, 6, 10**4
    else:
        seeds, l_max, m_max, box = (1, 5, 7, 11, 13), 6, 8, 10**6
    checker = Checker()

    # [A] + [B] on the full enumeration
    for eps in (+1, -1):
        chains = [chain for seed in seeds
                  for chain in enumerate_chains(seed, eps, l_max, m_max)]
        identity = dichotomy = fertile_split = True
        on_lattice_count = closed_count = tail_count = 0
        for members, exponents in chains:
            length = len(exponents)
            height = sum(exponents)
            start, end = members[0], members[-1]
            product = chain_product(members, exponents, eps)
            identity &= product == Fraction(3**length * end,
                                            2**height * start)
            on_lattice = (strip_23(product.numerator) == 1
                          and strip_23(product.denominator) == 1)
            endpoint_form = end == 3**v3(end) * start
            dichotomy &= on_lattice == endpoint_form
            if on_lattice:
                on_lattice_count += 1
                closed = end == start
                tail = end % 3 == 0 and v3(end) >= 1 and endpoint_form
                fertile_split &= closed != tail  # exactly one case
                closed_count += closed
                tail_count += tail
        sign = f'eps = {eps:+d}'
        checker.check(f'[A] telescoping identity on all {len(chains)} '
                      f'enumerated chains ({sign})', identity)
        checker.check(f'[B] on-lattice iff endpoint = 3^a * start, '
                      f'a = v3(endpoint) ({sign})', dichotomy)
        checker.check(f'[B] every on-lattice chain is closed XOR a '
                      f'3-power tail ({sign}: {on_lattice_count} '
                      f'on-lattice = {closed_count} closed + '
                      f'{tail_count} tails)', fertile_split)

    # [C] explicit relations, step integrality via child()
    def verified_chain(seed, exponents, eps):
        members = (seed,)
        for m in exponents:
            v = child(members[-1], m, eps)
            if v is None:
                return None
            members += (v,)
        return members

    root_neg = verified_chain(1, (1,), -1)
    checker.check('[C] -1 root 1 -> 1 (m = 1), offset log2 3 - 1',
                  root_neg == (1, 1)
                  and chain_product(root_neg, (1,), -1) == Fraction(3, 2))
    root_pos = verified_chain(1, (2,), +1)
    checker.check('[C] +1 root 1 -> 1 (m = 2), offset log2 3 - 2',
                  root_pos == (1, 1)
                  and chain_product(root_pos, (2,), +1) == Fraction(3, 4))
    five_seven = verified_chain(5, (2, 1), -1)
    checker.check('[C] -1 cycle 5 -> 7 -> 5, product 9/8 '
                  '(offset sum 2 log2 3 - 3)',
                  five_seven == (5, 7, 5)
                  and chain_product(five_seven, (2, 1), -1)
                  == Fraction(9, 8))
    heights17 = (4, 1, 1, 2, 1, 1, 1)
    seventeen = verified_chain(17, heights17, -1)
    checker.check('[C] -1 17-cycle (members 17, 91, 61, 41, 55, 37, '
                  '25), product 2187/2048 (offset sum 7 log2 3 - 11)',
                  seventeen == (17, 91, 61, 41, 55, 37, 25, 17)
                  and chain_product(seventeen, heights17, -1)
                  == Fraction(2187, 2048))

    # [D] 3-power tails, both signs
    tail_a = verified_chain(1, (4, 1), +1)
    checker.check('[D] +1 tail 1 -> 5 -> 3, product 27/32, '
                  'on-lattice non-closed',
                  tail_a == (1, 5, 3)
                  and chain_product(tail_a, (4, 1), +1)
                  == Fraction(27, 32))
    tail_b = verified_chain(5, (5, 1, 1, 1), +1)
    checker.check('[D] +1 root-free tail 5 -> 53 -> 35 -> 23 -> 15, '
                  'product 243/256, endpoint 3 * 5',
                  tail_b == (5, 53, 35, 23, 15)
                  and chain_product(tail_b, (5, 1, 1, 1), +1)
                  == Fraction(243, 256))
    tail_c = verified_chain(1, (3,), -1)
    checker.check('[D] -1 tail 1 -> 3, product 9/8 = the {5, 7} '
                  'closed value (values do not separate)',
                  tail_c == (1, 3)
                  and chain_product(tail_c, (3,), -1) == Fraction(9, 8))

    # [E] cycle boxes for (d)
    pos_hits = returning_members(box, +1)
    checker.check(f'[E] +1 box: no non-root closed relation with '
                  f'least odd member <= {box} within 40 odd steps '
                  f'(returning set exactly {{1}})', pos_hits == {1})
    neg_hits = returning_members(box, -1)
    expected_neg = set().union(*KNOWN_NEG_CYCLES)
    checker.check(f'[E] -1 control box <= {box}: returning set is '
                  f'exactly the known cycle members {{1}} + {{5, 7}} '
                  f'+ the 17-cycle', neg_hits == expected_neg)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
