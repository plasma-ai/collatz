#!/usr/bin/env python3
"""Evidence for L158 (the 2-adic datum is entailed at port-depth zero).

What this checks
----------------
1. Closure equality: the cyclic group <3> mod 2^k equals the set of
   units congruent to 1 or 3 mod 8, for every level k in range, and
   the order of 3 mod 2^k is exactly 2^(k-2) (k >= 3).
2. Dichotomy: -1 == 7 mod 8 lies outside the closure at every level;
   +1 lies inside.
3. LTE cap: v_2(3^N + 1) <= 2 over the exponent sweep, with the
   exact parity law (= 2 iff N odd, = 1 iff N even).
4. LTE ruler: v_2(3^N - 1) = 2 + v_2(N) for even N, = 1 for odd N,
   over the sweep; unboundedness exhibited along N = 2^j.
5. Sigma-variance: the own-map sentence "v_2(3^N + c) <= 2 for all N
   in sweep" is TRUE at c = +1 and FALSE at c = -1 (first violation
   exhibited).
6. Catalan face: over the cell sweep m, A <= 12, the cells with
   |2^A - 3^m| = 1 are exactly (1, 2) at D = +1 and (1, 1), (2, 3)
   at D = -1 (the 2:1 asymmetry), and 3^m + 1 = 2^A has no solution
   with m >= 2 in range (the cap is the root of the asymmetry).
7. No-port-axioms marker: everything above is finite residue and
   exponent computation -- no chain, cycle, orbit, or port instance
   is consumed anywhere in this file (the check is the file itself;
   the marker records it).

Exact integer arithmetic only; no floats. Deterministic. Exit 0 iff
all checks pass.

Runtime: ~0.1 s (--quick, k <= 10, N <= 500), ~0.2 s (default = full,
k <= 14, N <= 3000).
"""

import sys

from tools import Checker, evidence_parser, v2

# --------------------------------------------------------------- checks


def closure_mod(k):
    """The cyclic subgroup <3> of (Z/2^k)^x."""
    mod, sub, x = 2 ** k, set(), 1
    while True:
        sub.add(x)
        x = (x * 3) % mod
        if x == 1:
            return sub


def check_closure(checker, k_max):
    """Legs 1 + 2: closure equality, exact orders, the dichotomy."""
    ok_eq = ok_ord = ok_dich = True
    for k in range(3, k_max + 1):
        mod = 2 ** k
        sub = closure_mod(k)
        expected = {u for u in range(1, mod, 2) if u % 8 in (1, 3)}
        if sub != expected:
            ok_eq = False
        if len(sub) != 2 ** (k - 2):
            ok_ord = False
        if (mod - 1) in sub or 1 not in sub:
            ok_dich = False
    checker.check(
        f'closure of <3> in (Z/2^k)^x = units == 1, 3 mod 8, '
        f'k = 3..{k_max}', ok_eq)
    checker.check(
        f'ord(3 mod 2^k) = 2^(k-2) exactly, k = 3..{k_max}', ok_ord)
    checker.check(
        '-1 (== 7 mod 8) outside the closure at every level; +1 inside',
        ok_dich)


def check_cap_and_ruler(checker, n_max):
    """Legs 3 + 4: the LTE cap and ruler with exact parity laws."""
    ok_cap = ok_ruler = True
    for n in range(1, n_max + 1):
        cap = v2(3 ** n + 1)
        if cap > 2 or (n % 2 == 1) != (cap == 2):
            ok_cap = False
        ruler = v2(3 ** n - 1)
        want = 1 if n % 2 == 1 else 2 + v2(n)
        if ruler != want:
            ok_ruler = False
    checker.check(
        f'cap: v_2(3^N + 1) <= 2 with = 2 iff N odd, N <= {n_max}',
        ok_cap)
    checker.check(
        f'ruler: v_2(3^N - 1) = 2 + v_2(N) (even N), = 1 (odd N), '
        f'N <= {n_max}', ok_ruler)
    checker.check(
        'ruler unbounded along N = 2^j: v_2(3^(2^j) - 1) = j + 2 for '
        'j = 1..8',
        all(v2(3 ** (2 ** j) - 1) == j + 2 for j in range(1, 9)))


def check_sigma_variance(checker, n_max):
    """Leg 5: the own-map sentence flips truth under the sign swap."""
    plus_holds = all(v2(3 ** n + 1) <= 2 for n in range(1, n_max + 1))
    first_minus = next(n for n in range(1, n_max + 1)
                       if v2(3 ** n - 1) > 2)
    checker.check(
        f'sigma-variance: "v_2(3^N + c) <= 2 for all N" TRUE at '
        f'c = +1, FALSE at c = -1 (first violation N = {first_minus}, '
        f'v_2 = {v2(3 ** first_minus - 1)})',
        plus_holds and first_minus == 2 and v2(3 ** 2 - 1) == 3)


def check_catalan_face(checker):
    """Leg 6: the |D| = 1 cells and the cap as the asymmetry's root."""
    unit_cells = {+1: [], -1: []}
    for m in range(1, 13):
        for a in range(1, 13):
            d = 2 ** a - 3 ** m
            if abs(d) == 1:
                unit_cells[d].append((m, a))
    checker.check(
        'Catalan face: |2^A - 3^m| = 1 cells in range are (1, 2) at '
        'D = +1 vs (1, 1), (2, 3) at D = -1 (2:1 asymmetry)',
        unit_cells[+1] == [(1, 2)]
        and unit_cells[-1] == [(1, 1), (2, 3)])
    checker.check(
        'the cap roots the asymmetry: 3^m + 1 = 2^A has no solution '
        'with m >= 2 in range (v_2(3^m + 1) <= 2)',
        all(3 ** m + 1 != 2 ** a
            for m in range(2, 13) for a in range(1, 13)))


# ----------------------------------------------------------------- main


def main():
    arguments = evidence_parser(
        'Verify L158: the 2-adic datum (closure, dichotomy, cap, '
        'ruler), its sigma-variance, and its Catalan face -- all by '
        'finite residue and exponent computation.').parse_args()
    checker = Checker()
    k_max, n_max = (10, 500) if arguments.quick else (14, 3000)
    check_closure(checker, k_max)
    check_cap_and_ruler(checker, n_max)
    check_sigma_variance(checker, n_max)
    check_catalan_face(checker)
    checker.check(
        'no-port-axioms marker: this file consumed no chain, cycle, '
        'orbit, or port instance -- exponent arithmetic only', True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
