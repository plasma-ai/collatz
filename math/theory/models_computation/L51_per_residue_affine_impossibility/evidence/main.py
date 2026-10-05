#!/usr/bin/env python3
"""Evidence for L51 (per-residue affine impossibility).

Corroboration, not proof-bearing (the claim's proof is prose and
self-contained): this script exercises the proof's arithmetic
objects and the corollary (K1) machine instances.

What this checks
----------------
1. Chain-family arithmetic (the Step 3 object): for
   n_i = 3^i 2^(K+1-i) m - 1, T(n_i) = n_(i+1), every n_i is odd
   (with n_i = -1 mod 4 for i < K), and the AP-image identity
   {2 3^K m - 1 mod P : m in Z} = {x mod P : x = -1 mod
   gcd(2 3^K, P)} for P = 2^(K+2) M over the modulus grid.
2. The flood group facts (the Step 4 object): -1 in <2> inside
   (Z/3^B)* by direct enumeration, and the halving-closure
   identity: the union over j >= 0 of U_j = {-2^(-j) mod 3^B}
   equals <2> = (-1) <2>.
3. Corollary (K1) instance grid, trajectory form: for each modulus
   M in the grid and threshold offset N0, the exact rational system
   "t(n) = lambda_(n mod M) n + c_(n mod M), t nonnegative on the
   window, t(n) - t(image) >= 1 across every odd (n >= 3) and even
   (n >= 2) segment in the window" is infeasible, certified by a
   Farkas dual found by exact phase-1 simplex and re-verified by an
   independent checker (nonnegative multipliers, zero combination,
   positive value).  Margins lose no generality: the forms are
   homogeneous in (lambda, c), so strict feasibility rescales to
   margin-1 feasibility.  The same grid runs on the mirror system
   D' of L42 (odd image (3n-1)/2; rows only where the mirror
   segment facts apply, n >= 3 odd and n >= 4 even).
4. Mutation falsifiability: (a) with the odd-segment rows deleted
   (halving only), the explicit witness t(n) = n satisfies every
   remaining row and the dual search reports feasible (returns
   None) -- the pipeline can see SAT; (b) a corrupted dual (one
   multiplier bumped) is rejected by the independent verifier.

Exact Fraction/integer arithmetic only; deterministic, no sampling.
Built on the shared ``tools`` harness (Checker transcript, standard
--quick flag); the Farkas machinery is claim-local in util/lp.py.

Runtime: ~0.1 s (--quick), ~2 s (default = full).
"""

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

from util.lp import (find_farkas_dual, satisfies, verify_farkas_dual)

ZERO = Fraction(0)
ONE = Fraction(1)


def shortcut(n, mirror=False):
    """The shortcut map T (or the L42 mirror T') on Z_{>=1}."""
    if n % 2 == 0:
        return n // 2
    return (3 * n - 1) // 2 if mirror else (3 * n + 1) // 2


def check_chain_arithmetic(checker, k_max, moduli):
    """Step 3 objects: chain identity, oddness, AP-image identity."""
    ok_chain = True
    for k in range(1, k_max + 1):
        for m in range(1, 41):
            chain = [3 ** i * 2 ** (k + 1 - i) * m - 1
                     for i in range(k + 1)]
            for i in range(k):
                ok_chain &= chain[i] % 2 == 1
                ok_chain &= chain[i] % 4 == 3
                ok_chain &= shortcut(chain[i]) == chain[i + 1]
            ok_chain &= chain[k] % 2 == 1
    checker.check(f'chain families: n_(i+1) = T(n_i), all n_i odd '
                  f'(n_i = -1 mod 4 below the top), K <= {k_max}, '
                  f'm <= 40', ok_chain)
    ok_ap = True
    for modulus in moduli:
        for k in range(max(1, _v3(modulus)), k_max + 1):
            big = 2 ** (k + 2) * modulus
            realized = {(2 * 3 ** k * m - 1) % big
                        for m in range(1, big + 1)}
            step = math.gcd(2 * 3 ** k, big)
            expected = {x for x in range(big) if x % step == step - 1}
            ok_ap &= realized == expected
    checker.check(f'AP-image identity: bottoms 2 3^K m - 1 realize '
                  f'exactly the classes -1 mod gcd(2 3^K, P), '
                  f'P = 2^(K+2) M over the grid, K <= {k_max}', ok_ap)


def check_flood_group_facts(checker, b_max):
    """Step 4 objects: -1 in <2> mod 3^B; halving closure = <2>."""
    ok_member = True
    ok_closure = True
    for b in range(1, b_max + 1):
        modulus = 3 ** b
        powers = set()
        value = 1
        while value not in powers:
            powers.add(value)
            value = value * 2 % modulus
        ok_member &= (modulus - 1) in powers
        inv2 = pow(2, -1, modulus)
        flood = set()
        element = modulus - 1  # -1 = U_0
        while element not in flood:
            flood.add(element)
            element = element * inv2 % modulus
        ok_closure &= flood == powers
    checker.check(f'-1 in <2> mod 3^B for B <= {b_max} (direct '
                  f'enumeration)', ok_member)
    checker.check(f'flood closure: union of U_j = -2^(-j) mod 3^B '
                  f'equals <2>, B <= {b_max}', ok_closure)


def _v3(n):
    count = 0
    while n % 3 == 0:
        n //= 3
        count += 1
    return count


def build_system(modulus, n_start, width, mirror=False,
                 include_odd=True):
    """Rows A x >= b for the per-residue affine trajectory instance.

    Variables x = (lambda_0, .., lambda_(M-1), c_0, .., c_(M-1)).
    t(n) contributes n to column (n mod M) and 1 to column
    M + (n mod M).  Rows: value nonnegativity t(n) >= 0 for every n
    in the window, and margin-1 strict decrease across each segment
    whose facts apply (D: odd n >= 3, even n >= 2; mirror D': odd
    n >= 3, even n >= 4).
    """
    def t_row(n, sign, row):
        row[n % modulus] += sign * n
        row[modulus + n % modulus] += sign

    rows, rhs = [], []
    for n in range(n_start, n_start + width):
        row = [ZERO] * (2 * modulus)
        t_row(n, ONE, row)
        rows.append(row)
        rhs.append(ZERO)
        odd = n % 2 == 1
        if odd and (n < 3 or not include_odd):
            continue
        if not odd and n < (4 if mirror else 2):
            continue
        row = [ZERO] * (2 * modulus)
        t_row(n, ONE, row)
        t_row(shortcut(n, mirror), -ONE, row)
        rows.append(row)
        rhs.append(ONE)
    return rows, rhs


def check_instance_grid(checker, moduli, offsets, mirrors):
    """Corollary (K1) grid: UNSAT with verified Farkas duals."""
    for mirror in mirrors:
        system = "D'" if mirror else 'D'
        results = {}
        ok = True
        for modulus in moduli:
            for n_start in offsets:
                dual = None
                for width in (16 * modulus, 64 * modulus,
                              256 * modulus):
                    rows, rhs = build_system(modulus, n_start, width,
                                             mirror=mirror)
                    dual = find_farkas_dual(rows, rhs)
                    if dual is not None:
                        ok &= verify_farkas_dual(rows, rhs, dual)
                        break
                results[(modulus, n_start)] = dual is not None
                ok &= dual is not None
        checker.check(f'{system}: per-residue affine instances UNSAT '
                      f'with verified Farkas duals, M in '
                      f'{sorted(moduli)}, N0 in {sorted(offsets)} '
                      f'({sum(results.values())}/{len(results)})', ok)


def check_mutation_controls(checker, modulus):
    """Falsifiability: the pipeline distinguishes SAT from UNSAT."""
    rows, rhs = build_system(modulus, 1, 32 * modulus,
                             include_odd=False)
    witness = ([ONE] * modulus) + ([ZERO] * modulus)  # t(n) = n
    ok_sat = satisfies(rows, rhs, witness)
    ok_none = find_farkas_dual(rows, rhs) is None
    checker.check(f'mutation control: halving-only system (M = '
                  f'{modulus}) is SAT -- witness t(n) = n satisfies '
                  f'every row and the dual search reports feasible',
                  ok_sat and ok_none)
    rows, rhs = build_system(modulus, 1, 16 * modulus)
    dual = find_farkas_dual(rows, rhs)
    ok_dual = dual is not None and verify_farkas_dual(rows, rhs, dual)
    corrupted = list(dual) if dual is not None else [ONE]
    bump = next(i for i, y in enumerate(corrupted) if y > 0)
    corrupted[bump] += ONE
    checker.check('mutation control: a corrupted dual (one '
                  'multiplier bumped) is rejected by the '
                  'independent verifier',
                  ok_dual and not verify_farkas_dual(rows, rhs,
                                                     corrupted))


def main():
    arguments = evidence_parser('Evidence for L51 (per-residue '
                                'affine impossibility): chain-family '
                                'and flood-group arithmetic, the '
                                'corollary (K1) instance grid UNSAT '
                                'with independently verified Farkas '
                                'duals on both systems, and mutation '
                                'controls.').parse_args()
    quick = arguments.quick
    checker = Checker()

    if quick:
        check_chain_arithmetic(checker, k_max=5, moduli=(2, 3))
        check_flood_group_facts(checker, b_max=4)
        check_instance_grid(checker, moduli=(1, 2, 3), offsets=(1,),
                            mirrors=(False,))
        check_mutation_controls(checker, modulus=2)
    else:
        check_chain_arithmetic(checker, k_max=8,
                               moduli=(2, 3, 4, 6, 8, 12))
        check_flood_group_facts(checker, b_max=6)
        check_instance_grid(checker, moduli=(1, 2, 3, 4, 6, 8, 12),
                            offsets=(1, 65),
                            mirrors=(False, True))
        check_mutation_controls(checker, modulus=2)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
