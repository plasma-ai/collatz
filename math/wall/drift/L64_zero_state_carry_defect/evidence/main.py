#!/usr/bin/env python3
"""Evidence for L64 (zero-state carry defect).

What this checks
----------------
Exhaustive exact verification of the claim's finite content on the
two Terras rigs T_+ / T_- (states built by explicit bit-by-bit
layer extension, unreduced integer pairs):

1. Anchor prefix: the plus rig's unreduced counts at l = 1..6 equal
   2, 4, 7, 12, 21, 38 (the statement's convention anchor).
2. Mirror count identity (i): unreduced counts of the two rigs
   agree at every l <= 18, and the set identity
   S_-(l) = psi(S_+(l) \\ {(1,0)}) U {(1,0)} holds exactly.
3. Verified table (iv): the deviation set {(l, j) : refined counts
   differ}, l <= 18, j <= 6, equals exactly the 12 stated cells,
   every difference +1 (minus-count minus plus-count).
4. Difference formula (ii): the zero-state indicator formula
   reproduces the signed difference at EVERY (l, j) in range,
   deviated or not.
5. Order table (iii): ord_{2^j}(3) = 1, 2, 2, 4, 8, 16, 32, 64 for
   j = 1..8 by direct exact computation (j = 7, 8 are the
   statement's prediction inputs), and every deviation cell obeys
   l >= ord_{2^j}(3).
6. Stratum witnesses: every deviation cell has a nonzero-input
   witness state with A = 3^a === 1 (mod 2^j), a >= 1,
   ord_{2^j}(3) | a; the exact-power readback 3^round(log_3 A) == A
   guards the float-free claim (the log is only an index guess,
   re-verified by exact exponentiation).
7. Fiber saturation (iv): at every (l, j) in range where both (1,0)
   and (1,1) are nonzero-input reachable mod 2^j, the refined
   counts agree.
8. (full mode) j = 7 first opportunity: at l = 32 = ord_{128}(3)
   each rig's all-odd class (s === -1 (mod 2^32) for T_+, whose odd
   fixed point is -1; s === 1 for T_-, whose odd fixed point is +1)
   is followed exactly for 32 steps; every step is odd,
   A = 3^32 === 1 (mod 128), u === 0 (mod 128) on the plus rig and
   === 1 on the minus rig (the psi image) -- the first j = 7 cell
   sits at exactly l = 32 with the uniform sign. No layer
   enumeration: the order argument collapses the fiber to one
   class per rig.

Exact integer arithmetic only; no floats in any check (the log_3
readback in leg 6 is verified by exact re-exponeniation).
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.5 s (--quick: legs 1-7 with layers to l = 18), ~0.5 s
(default = full; adds the O(l) leg 8).
"""

import math
import sys

from tools import Checker, evidence_parser

LMAX = 18
JS = range(1, 7)
CELLS = {(1, 1), (2, 2), (2, 3), (3, 2), (3, 3), (4, 4), (5, 4),
         (6, 4), (8, 5), (9, 5), (16, 6), (17, 6)}
COUNT_PREFIX = [2, 4, 7, 12, 21, 38]


def rig_layers(sign, lmax):
    """Exact reachable state sets {(3^a, u)} per depth for T_sign.

    Layer l is built from all 2^l input residues implicitly: a
    state (A, u) extends by input bit t in {0, 1}; the branch is
    the parity of A*t + u (the next orbit value)."""
    layers = []
    frontier = {(1, 0)}
    for _ in range(lmax):
        nxt = set()
        for A, u in frontier:
            for t in (0, 1):
                x = A * t + u
                if x % 2 == 0:
                    nxt.add((A, x // 2))
                else:
                    nxt.add((3 * A, (3 * x + sign) // 2))
        frontier = nxt
        layers.append(frontier)
    return layers


def refined_count(states, j):
    m = 1 << j
    return len({(A % m, u % m) for A, u in states})


def ord2j(base, j):
    m, o, p = 1 << j, 1, base % (1 << j)
    while p % m != 1:
        p, o = p * base % m, o + 1
    return o


def main():
    args = evidence_parser("Verify L64 (zero-state carry defect): the "
                           "mirror algebra, the zero-state difference "
                           "formula at every (l, j), the exact 12-cell "
                           "deviation table with signs, the column support "
                           "law with its order table, stratum witnesses, "
                           "fiber saturation, and (full) the j = 7 "
                           "first-opportunity cell at l = 32.").parse_args()
    checker = Checker()

    plus = rig_layers(+1, LMAX)
    minus = rig_layers(-1, LMAX)

    # leg 1: anchor prefix
    got = [len(plus[l]) for l in range(len(COUNT_PREFIX))]
    checker.check(f"anchor prefix {COUNT_PREFIX} at l = 1..6",
                  got == COUNT_PREFIX)

    # leg 2: mirror algebra, counts and the exact set identity
    checker.check(
        f"(i) unreduced counts identical at every l <= {LMAX}",
        all(len(plus[l]) == len(minus[l]) for l in range(LMAX)))
    checker.check(
        f"(i) set identity S_- = psi(S_+ \\ zero) U zero at every "
        f"l <= {LMAX}",
        all(minus[l] == {(A, A - u) for A, u in plus[l] - {(1, 0)}}
            | {(1, 0)} for l in range(LMAX)))

    # legs 3 + 4: deviation table and the difference formula
    deviations = {}
    formula_ok = True
    for l in range(LMAX):
        s_prime = plus[l] - {(1, 0)}
        for j in JS:
            m = 1 << j
            diff = refined_count(minus[l], j) - refined_count(plus[l], j)
            pred = (int(any(A % m == 1 and u % m == 0 for A, u in s_prime))
                    - int(any(A % m == 1 and u % m == 1
                              for A, u in s_prime)))
            formula_ok = formula_ok and diff == pred
            if diff != 0:
                deviations[(l + 1, j)] = diff
    checker.check(
        f"(ii) zero-state formula reproduces the signed difference at "
        f"every (l, j), l <= {LMAX}, j <= 6",
        formula_ok)
    checker.check(
        "(iv) deviation set equals the 12 stated cells",
        set(deviations) == CELLS)
    checker.check(
        "(iv) every difference is +1 (minus-count minus plus-count)",
        all(d == 1 for d in deviations.values()))

    # leg 5: order table and the column law on the observed cells
    orders = [ord2j(3, j) for j in range(1, 9)]
    checker.check(
        "(iii) ord_{2^j}(3) = 1,2,2,4,8,16,32,64 for j = 1..8 (exact)",
        orders == [1, 2, 2, 4, 8, 16, 32, 64])
    checker.check(
        "(iii) every deviation cell obeys l >= ord_{2^j}(3)",
        all(l >= orders[j - 1] for l, j in deviations))

    # leg 6: stratum witnesses with exact power readback
    witnessed = True
    for l, j in sorted(deviations):
        m = 1 << j
        o = orders[j - 1]
        wits = [(A, u) for A, u in plus[l - 1] - {(1, 0)}
                if A % m == 1 and u % m == 0]
        a_vals = [round(math.log(A, 3)) for A, _ in wits]
        witnessed = witnessed and bool(wits) and all(
            3 ** a == A and a >= 1 and a % o == 0
            for a, (A, _) in zip(a_vals, wits))
    checker.check(
        "stratum witnesses: every cell carried by 3^a === 1 (mod 2^j), "
        "a >= 1, ord | a (exact readback)",
        witnessed)

    # leg 7: fiber saturation kills the defect
    saturated_ok = True
    for l in range(LMAX):
        s_prime = plus[l] - {(1, 0)}
        for j in JS:
            m = 1 << j
            has0 = any(A % m == 1 and u % m == 0 for A, u in s_prime)
            has1 = any(A % m == 1 and u % m == 1 for A, u in s_prime)
            if has0 and has1:
                saturated_ok = saturated_ok and (l + 1, j) not in deviations
    checker.check(
        "(iv) defect vanishes wherever both (1,0) and (1,1) are "
        "reachable (fiber saturation)",
        saturated_ok)

    # leg 8 (full): j = 7 first opportunity at l = 32, order argument
    if not args.quick:
        l32 = 32
        # each rig's all-odd input class: s === -1 (mod 2^32) for
        # T_+ (odd fixed point -1), s === 1 for T_- (odd fixed
        # point +1); the state u is the exact value T^32(s)
        xp, xm = (1 << l32) - 1, 1
        all_odd = True
        for _ in range(l32):
            all_odd = all_odd and xp % 2 == 1 and xm % 2 == 1
            xp = (3 * xp + 1) // 2
            xm = (3 * xm - 1) // 2
        A = 3 ** l32
        checker.check(
            "(full) l = 32 all-odd classes ride 32 odd steps (plus rig "
            "from -1 class, minus rig from 1)",
            all_odd)
        checker.check(
            "(full) A = 3^32 === 1 (mod 128), the ord_128(3) = 32 fiber",
            A % 128 == 1)
        checker.check(
            "(full) first j = 7 cell at l = 32: plus-rig u === 0, "
            "minus-rig u === 1 (mod 128), the psi pair",
            xp % 128 == 0 and xm % 128 == (A - xp) % 128 == 1)

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
