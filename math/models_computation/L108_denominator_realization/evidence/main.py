#!/usr/bin/env python3
"""Evidence for L108 (denominator realization).

What this checks
----------------
1. Admissible set (statement (ii)): for every M up to the bound
   (24 quick / 48 full), the brute-force enumeration of
   d(j, a) mod M over two full (P2, P3) periods past the floors
   equals the P2 x P3 formula set, a larger window (four periods,
   floors + 7) adds nothing, and the hand examples A(8) = {5, 7},
   A(3) = {1, 2} hold. Realization: for sample moduli, every
   admissible residue is hit by four valid pairs with the same
   residue and strictly increasing d-values.
2. Rigidity (statement (i)): for M in {8, 9, 12, 24, 35, 48},
   d(j, a) mod M is constant on ((j mod P2), (a mod P3)) cells over
   a three-period window past the floors, and the cell values are
   exactly the formula set.
3. Lattice orbits (statement (iii)): for four case lattices
   (compatible single period, degenerate 3-part, incompatible +
   compatible pair, ones-block growth) and M in {5, 7, 8, 9, 16,
   24}: pure periodicity along each period from floor-respecting
   starts with the (iii-b) divisor L(pi); pump returns along
   compatible periods hit the same residue with strictly increasing
   d from a valid start; and the valid-point residue set on a
   finite grid equals the floor-passing residue set on that grid.
4. Floor witnesses (the scope carve-outs are load-bearing):
   (a) purity BREAKS from a below-floor start — at M = 3 along
   period (1, 0) from (a, j) = (0, 2), the divisor L = 1 is not a
   period of the residue sequence; (b) the (iii-c) past-floor
   restriction is necessary — the lattice with base (a, j) = (0, 2)
   and period (1, 2) at M = 3 meets class 0 exactly once, at its
   single below-floor point.
5. Coverage forcing (statement (iv)): for K up to the bound
   (8 quick / 12 full) and every n = -1 (mod 2^(K+1)) with
   n < 2^(K+1) * 64, the T-parity word begins 1^K; and for sampled
   class members the shortest valid prefix has length > K and ones
   count >= K.
6. Mutation falsifiability: (a) the sign-corrupted denominator
   2^j + 3^a produces a DIFFERENT admissible set at M = 8 (the
   check of leg 1 has teeth against the sign); (b) the claimed
   period 2 is REJECTED where the true divisor is 4 (M = 5, period
   (1, 2)); (c) skipping the floor lift in the formula set changes
   A(8) (the lift is load-bearing).

Exact integer arithmetic only; deterministic. Built on the shared
``tools`` harness; the denominator machinery lives in
util/denoms.py. Exit 0 iff all checks pass.

Runtime: ~0.08 s (--quick), ~0.1 s (default = full).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser
from util.denoms import (d_mod, d_of, formula_set, is_compatible,
                         is_valid, lattice_points, ord_mod,
                         period_divisor, periods, split_modulus,
                         t_shortcut)

LATTICE_CASES = [
    # (base (a0, j0), periods [(alpha, beta), ...])
    ((0, 1), [(1, 2)]),          # compatible single period
    ((2, 4), [(0, 3)]),          # degenerate 3-part
    ((1, 3), [(1, 1), (0, 5)]),  # incompatible + compatible pair
    ((3, 5), [(2, 4)]),          # ones-block style growth
]


def check_admissible(checker, m_max):
    """Leg 1: A(M) formula vs brute enumeration + realization."""
    stable = True
    for M in range(1, m_max + 1):
        s, t, _u = split_modulus(M)
        P2, P3 = periods(M)
        formula = formula_set(M)
        brute = {d_mod(j, a, M)
                 for j in range(s, s + 2 * P2)
                 for a in range(t, t + 2 * P3)}
        brute_big = {d_mod(j, a, M)
                     for j in range(s, s + 7 + 4 * P2)
                     for a in range(t, t + 7 + 4 * P3)}
        if brute != formula or brute_big != formula:
            stable = False
            break
    checker.check(f"(ii) A(M) == P2 x P3 formula set, two windows, "
                  f"M <= {m_max}", stable)
    checker.check("(ii) hand examples A(8) = {5, 7}, A(3) = {1, 2}",
                  formula_set(8) == {5, 7} and formula_set(3) == {1, 2})
    realized = True
    for M in (3, 8, 9, 24, 35):
        s, t, _u = split_modulus(M)
        P2, P3 = periods(M)
        for r in formula_set(M):
            # find a representative valid pair past the floors, then
            # pump j by P2 (fixed a): same residue, increasing d
            found = False
            for a in range(t, t + P3):
                for j in range(s, s + P2):
                    if d_mod(j, a, M) != r:
                        continue
                    jj = j
                    while not is_valid(a, jj):
                        jj += P2
                    vals = [d_of(jj + n * P2, a) for n in range(4)]
                    same = all(v % M == r for v in vals)
                    grow = all(x < y for x, y in zip(vals, vals[1:]))
                    if same and grow:
                        found = True
                        break
                if found:
                    break
            if not found:
                realized = False
    checker.check("(ii) every admissible residue realized by 4 valid "
                  "pairs, same residue, strictly increasing d",
                  realized)


def check_rigidity(checker):
    """Leg 2: d mod M constant on (j mod P2, a mod P3) cells."""
    ok = True
    for M in (8, 9, 12, 24, 35, 48):
        s, t, _u = split_modulus(M)
        P2, P3 = periods(M)
        cells = {}
        for j in range(s, s + 3 * P2):
            for a in range(t, t + 3 * P3):
                key = (j % P2, a % P3)
                r = d_mod(j, a, M)
                if cells.setdefault(key, r) != r:
                    ok = False
        if set(cells.values()) != formula_set(M):
            ok = False
    checker.check("(i) rigidity: d mod M constant on cells, cells "
                  "realize A(M), M in {8, 9, 12, 24, 35, 48}", ok)


def check_lattices(checker):
    """Leg 3: purity + divisor, pump returns, orbit-set equality."""
    purity = pump = orbit = True
    for M in (5, 7, 8, 9, 16, 24):
        s, t, _u = split_modulus(M)
        P2, P3 = periods(M)
        for base, plist in LATTICE_CASES:
            for (al, be) in plist:
                # (iii-b): purity from a floor-respecting start; a
                # direction that never reaches the floors from this
                # base has no (iii-b) instance -- skip it
                a0, j0 = base
                if (al == 0 and a0 < t) or (be == 0 and j0 < s):
                    continue
                n0 = 0
                while not (a0 + n0 * al >= t and j0 + n0 * be >= s):
                    n0 += 1
                L = period_divisor(al, be, P2, P3)
                seq = [d_mod(j0 + (n0 + n) * be, a0 + (n0 + n) * al, M)
                       for n in range(3 * L)]
                if any(seq[n] != seq[n + L] for n in range(2 * L)):
                    purity = False
                # (iii-c): pump along COMPATIBLE periods from a
                # valid start (incompatible periods carry no claim)
                if not is_compatible(al, be):
                    continue
                while not is_valid(a0 + n0 * al, j0 + n0 * be):
                    n0 += 1
                vals = [d_of(j0 + (n0 + m * L) * be,
                             a0 + (n0 + m * L) * al) for m in range(4)]
                if not (all(v % M == vals[0] % M for v in vals)
                        and all(x < y for x, y in zip(vals, vals[1:]))):
                    pump = False
            # A_Lambda on a finite grid: valid-point residues equal
            # floor-passing residues (window-empirical equality)
            pts = lattice_points(base, plist, [12] * len(plist))
            direct = {d_mod(j, a, M) for (a, j) in pts
                      if a >= t and j >= s and is_valid(a, j)}
            walk = {d_mod(j, a, M) for (a, j) in pts
                    if a >= t and j >= s}
            if direct != walk:
                orbit = False
    checker.check("(iii-b) pure periodicity with divisor L(pi) from "
                  "floor-respecting starts, 4 cases x 6 moduli", purity)
    checker.check("(iii-c) pump returns: same residue, strictly "
                  "increasing d, every compatible period", pump)
    checker.check("(iii) A_Lambda: valid-point residues == "
                  "floor-passing residues on the grid", orbit)


def check_floor_witnesses(checker):
    """Leg 4: the floor hypotheses are load-bearing."""
    # (a) below-floor purity break: M = 3 (s = 0, t = 1, P2 = 2,
    # P3 = 1); period (1, 0) has divisor L = 1, but from the
    # below-floor start (a, j) = (0, 2) the sequence begins 0, 1
    M = 3
    P2, P3 = periods(M)
    L = period_divisor(1, 0, P2, P3)
    seq = [d_mod(2, n, M) for n in range(4)]
    checker.check("(floor) below-floor start breaks purity at M = 3 "
                  "(divisor 1, sequence starts 0, 1)",
                  L == 1 and seq[0] != seq[1] and seq[1] == seq[2])
    # (b) the (iii-c) past-floor scope witness: base (a, j) = (0, 2),
    # period (1, 2), M = 3 -- every point valid, class 0 met exactly
    # once (at the below-floor point n = 0)
    pts = [(0 + n, 2 + 2 * n) for n in range(40)]
    all_valid = all(is_valid(a, j) for (a, j) in pts)
    zero_hits = sum(1 for (a, j) in pts if d_mod(j, a, M) == 0)
    below_floor = [d_mod(j, a, M) for (a, j) in pts if a < 1]
    checker.check("(iii-c scope) base (0, 2), period (1, 2), M = 3: "
                  "class 0 met exactly once, only below the floor",
                  all_valid and zero_hits == 1 and below_floor == [0])


def check_coverage(checker, k_max):
    """Leg 5: 1^K prefixes on -1 mod 2^(K+1); valid-prefix bounds."""
    prefix = bounds = True
    for K in range(1, k_max + 1):
        mod = 2 ** (K + 1)
        for m in range(1, 65):
            x = mod * m - 1
            for _ in range(K):
                if x % 2 != 1:
                    prefix = False
                x = t_shortcut(x)
        if K <= min(k_max, 10):
            for m in (1, 2, 3, 5, 8):
                x, j, ones = mod * m - 1, 0, 0
                while True:
                    j += 1
                    if x % 2 == 1:
                        ones += 1
                    x = t_shortcut(x)
                    if is_valid(ones, j):
                        break
                    if j > 4000:
                        bounds = False
                        break
                if not (j > K and ones >= K):
                    bounds = False
    checker.check(f"(iv-a) parity word of n = -1 mod 2^(K+1) begins "
                  f"1^K, K <= {k_max}, 64 members each", prefix)
    checker.check("(iv-b) shortest valid prefix has length > K and "
                  "ones >= K on sampled members", bounds)


def check_mutations(checker):
    """Leg 6: the checks have teeth."""
    # (a) sign-corrupted denominator changes A(8): 2^j + 3^a mod 8
    # over j >= 3 gives {1, 3}, disjoint from A(8) = {5, 7}
    plus = {(pow(2, j, 8) + pow(3, a, 8)) % 8
            for j in range(3, 5) for a in range(0, 4)}
    checker.check("(mut) sign-corrupted d = 2^j + 3^a yields a "
                  "different admissible set at M = 8",
                  plus != formula_set(8) and plus == {1, 3})
    # (b) a false claimed period is rejected: M = 5, period (1, 2)
    # has divisor L = 4; period 2 must fail
    P2, P3 = periods(5)
    L = period_divisor(1, 2, P2, P3)
    seq = [d_mod(1 + 2 * n, 0 + n, 5) for n in range(12)]
    false_period = all(seq[n] == seq[n + 2] for n in range(8))
    true_period = all(seq[n] == seq[n + L] for n in range(8))
    checker.check("(mut) claimed period 2 rejected where the divisor "
                  "is 4 (M = 5, period (1, 2))",
                  L == 4 and not false_period and true_period)
    # (c) skipping the floor lift corrupts the formula: at M = 8 the
    # unlifted representative j* = 0 injects wrong residues
    unlifted = {(pow(2, jstar, 8) - pow(3, astar, 8)) % 8
                for jstar in range(ord_mod(2, 1))
                for astar in range(ord_mod(3, 8))}
    checker.check("(mut) dropping the floor lift changes A(8) (the "
                  "lift is load-bearing)",
                  unlifted != formula_set(8))


def main():
    arguments = evidence_parser("Verify L108: exact admissible set "
                                "A(M) for d = 2^j - 3^a, rigidity past "
                                "the floors, lattice orbit realization, "
                                "and coverage forcing.").parse_args()
    full = not arguments.quick
    checker = Checker()
    check_admissible(checker, 48 if full else 24)
    check_rigidity(checker)
    check_lattices(checker)
    check_floor_witnesses(checker)
    check_coverage(checker, 12 if full else 8)
    check_mutations(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
