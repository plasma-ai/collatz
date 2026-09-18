#!/usr/bin/env python3
"""Evidence for L12 (preimage characterization).

What this checks
----------------
1. Exhaustive preimage sets: the preimage relation of the charter
   map C on Z_{>=1} is rebuilt by forward scan (C(n) for n <= 2N),
   and for every m <= N the resulting preimage set equals the
   closed form {2m}, plus (m-1)/3 exactly when m == 4 (mod 6).
2. Odd-preimage properties: whenever the odd preimage exists it is
   odd, positive, and distinct from 2m.
3. Branching classification (Corollary A): #preimages == 2 iff
   m == 4 (mod 6); odd m and multiples of 3 never branch.
4. Residue transition (Corollary B): for every m == 4 (mod 6) up to
   the bound, the odd preimage's residue mod 6 follows the mod-18
   table 4 -> 1, 10 -> 3, 16 -> 5.
5. Cousin blocks (sign-blindness): the same four checks for the
   cousin map Cm (3n-1 charter-style) with the mirrored closed form
   {2m} + (m+1)/3 iff m == 2 (mod 6), branching exactly at
   2 mod 6, and the mirrored mod-18 table 2 -> 1, 8 -> 3, 14 -> 5.

Exact integer arithmetic only. Deterministic.
Runtime: ~0.1 s (--quick, N = 10^4), ~2 s (default, N = 10^6).
Exit 0 iff all checks pass.
"""

import sys
from collections import defaultdict

from tools import Checker, c_step, evidence_parser


def formula_preimages(m, b):
    """Closed-form preimage set of m under the (3n+b)-charter map:
    {2m}, plus (m-b)/3 exactly when m == 3+b (mod 6)."""
    preimages = {2 * m}
    if m % 6 == (3 + b) % 6:
        preimages.add((m - b) // 3)
    return preimages


def check_map(checker, label, b, bound):
    """Run checks 1-4 for the b = +1 charter map or the b = -1 cousin."""
    # rebuild the preimage relation by forward scan; n <= 2*bound
    # covers every preimage of every m <= bound (preimages are 2m or
    # smaller than m)
    scanned = defaultdict(set)
    for n in range(1, 2 * bound + 1):
        image = c_step(n, b=b)
        if image <= bound and n % 2 == 0:
            scanned[image].add(n)

    branch_residue = (3 + b) % 6  # 4 for C, 2 for Cm
    # mod-18 transition table: residues r with r == branch_residue
    # (mod 6), mapped to the odd preimage's residue mod 6
    table = {branch_residue: 1, branch_residue + 6: 3, branch_residue + 12: 5}

    sets_ok = props_ok = branch_ok = transition_ok = True
    for m in range(1, bound + 1):
        expected = formula_preimages(m, b)
        if scanned[m] != expected:
            sets_ok = False
            break
        if m % 6 == branch_residue:
            odd_preimage = (m - b) // 3
            props_ok &= (odd_preimage % 2 == 1 and odd_preimage >= 1
                         and odd_preimage != 2 * m)
            transition_ok &= odd_preimage % 6 == table[m % 18]
        branch_ok &= (len(expected) == 2) == (m % 6 == branch_residue)
        if m % 2 == 1 or m % 3 == 0:
            branch_ok &= len(expected) == 1

    checker.check(f'{label}: preimage sets match closed form (m <= {bound})',
                  sets_ok)
    checker.check(f'{label}: odd preimage odd, positive, distinct', props_ok)
    checker.check(f'{label}: branching exactly at {branch_residue} mod 6; '
                  'odd nodes and 3-multiples never branch', branch_ok)
    checker.check(f'{label}: mod-18 residue transition table', transition_ok)


def main():
    arguments = evidence_parser(
        'Verify L12: exact C-preimages, branching at 4 mod 6, mod-18 '
        'odd-preimage transition, and the mirrored cousin blocks.'
    ).parse_args()
    bound = 10 ** 4 if arguments.quick else 10 ** 6
    checker = Checker()
    check_map(checker, 'C (3n+1)', 1, bound)
    check_map(checker, 'Cm (3n-1) cousin', -1, bound)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
