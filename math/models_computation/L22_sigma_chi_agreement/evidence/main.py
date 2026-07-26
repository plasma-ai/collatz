#!/usr/bin/env python3
"""Evidence for L22 (sigma/chi agreement through level 30).

What this checks
----------------
1. The audit (_proof.md Step 3), re-run from scratch: a survivor-tree
   DFS with exact (a, rho, residue) state enumerates every residue
   class first dipping at a level j <= 18 (quick) / j <= 30 (full);
   the realized levels are exactly the Beatty dip levels in range,
   the per-level counts equal the independent survivor DP's
   prediction f_{j-1}(a_j) at every level, and in full mode the
   total is exactly 1,166,059.
2. Margins: for EVERY enumerated class, d_p = 2^j - 3^{a_p} > 0 and
   the margin n_min d_p - rho_p at the least member exceeding 1 is
   strictly positive — zero violations — with per-level minima
   matching the anchors (2 at j = 1, 4 at j = 2, 43,253,760 at
   j = 18; full mode adds 24,159,191,040 at j = 29).
3. Unique tight point (_proof.md): auditing instead at the literal
   least member (n = 1 permitted) fails the strict inequality
   EXACTLY once across all classes — the class 1 mod 4 at level 2,
   margin exactly 0, which is n = 1.
4. Whole-number scan (independent of the class machinery): for
   every 1 < n <= 2^14 (quick) / 2^20 (full), sigma(n) = chi(n),
   computed by the shared ``tools`` orbit functions.
5. Mutation falsifiability: (a) auditing one member BELOW the least
   member exceeding 1 (margin n_min d - rho - 2^j d) MUST produce a
   violation (the n = 1 class); (b) an enumeration that drops dip
   level 2 MUST break the per-level DP identity.

Exact integer arithmetic only. Deterministic (no sampling). Built
on the shared ``tools`` harness. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~6 s (default = full; the
13.9-million-node enumeration and the 2^20 scan dominate).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import (Checker, coefficient_stopping_time, evidence_parser,
                   stopping_time)

TOTAL_AT_30 = 1166059
MIN_MARGIN_ANCHORS = {1: 2, 2: 4, 18: 43253760, 29: 24159191040}


def survivor_dp(kmax):
    """f_j(a) tables of the survivor DP (see L21), exact integers."""
    tables = [{0: 1}]
    for j in range(1, kmax + 1):
        nxt = {}
        for a, count in tables[j - 1].items():
            for bit in (0, 1):
                a2 = a + bit
                if 3 ** a2 > 2 ** j:
                    nxt[a2] = nxt.get(a2, 0) + count
        tables.append(nxt)
    return tables


def audit(jmax, drop_level=None):
    """Enumerate first-dip classes to jmax and audit every margin.

    Returns (per_level_counts, per_level_min_margin, violations,
    tight_points) where violations counts classes whose margin at
    the least member exceeding 1 is nonpositive, and tight_points
    lists (level, residue) for classes whose margin at the LITERAL
    least member is nonpositive. drop_level omits one dip level
    from the enumeration (mutation leg).
    """
    pow3 = [1]
    for _ in range(jmax + 2):
        pow3.append(pow3[-1] * 3)
    counts, minima, violations, tight = {}, {}, 0, []
    stack = [(0, 0, 0, 0)]  # (j, residue, a, rho)
    while stack:
        j, residue, a, rho = stack.pop()
        if j == jmax:
            continue
        value = pow3[a] * residue + rho
        parity = (value >> j) & 1
        two_j = 1 << j
        for bit in (0, 1):
            res2 = residue if parity == bit else residue + two_j
            if bit == 0:
                a2, rho2 = a, rho
            else:
                a2, rho2 = a + 1, 3 * rho + two_j
            if pow3[a2] > (two_j << 1):
                stack.append((j + 1, res2, a2, rho2))
            elif bit == 0:
                level = j + 1
                if level == drop_level:
                    continue
                counts[level] = counts.get(level, 0) + 1
                d = (two_j << 1) - pow3[a2]
                least = res2 if res2 > 1 else res2 + (two_j << 1)
                margin = least * d - rho2
                if margin <= 0:
                    violations += 1
                if margin < minima.get(level, margin + 1):
                    minima[level] = margin
                literal = res2 if res2 >= 1 else res2 + (two_j << 1)
                if literal * d - rho2 <= 0:
                    tight.append((level, res2))
    return counts, minima, violations, tight


def check_audit(checker, jmax):
    counts, minima, violations, tight = audit(jmax)
    tables = survivor_dp(jmax)
    predicted = {}
    for j in range(1, jmax + 1):
        dipping = [a for a in range(j + 1)
                   if 2 ** (j - 1) <= 3 ** a < 2 ** j]
        if dipping and tables[j - 1].get(dipping[0], 0):
            predicted[j] = tables[j - 1][dipping[0]]
    checker.check(f'per-level first-dip counts to {jmax} equal the '
                  'DP prediction f_(j-1)(a_j) at every level',
                  counts == predicted)
    beatty = {(3 ** a).bit_length() for a in range(jmax + 1)}
    checker.check('realized dip levels are exactly the Beatty levels '
                  f'in range (19 levels at jmax = 30; here {len(counts)})',
                  set(counts) == {j for j in beatty if j <= jmax})
    if jmax >= 30:
        checker.check(f'total classes at 30 = {TOTAL_AT_30}',
                      sum(counts.values()) == TOTAL_AT_30)
    checker.check('every margin at the least member exceeding 1 is '
                  f'strictly positive ({sum(counts.values())} classes, '
                  'zero violations)', violations == 0)
    for level, margin in MIN_MARGIN_ANCHORS.items():
        if level > jmax:
            continue
        checker.check(f'minimum margin at level {level} = {margin}',
                      minima.get(level) == margin)
    checker.check('unique tight point: the literal least member fails '
                  'the strict inequality exactly once — class 1 mod 4 '
                  'at level 2 (n = 1)', tight == [(2, 1)])


def check_scan(checker, nmax):
    agree = True
    for n in range(2, nmax + 1):
        chi = coefficient_stopping_time(n, max_steps=1000)
        if chi != stopping_time(n, max_steps=1000):
            agree = False
            break
    checker.check(f'whole-number scan: sigma(n) = chi(n) for every '
                  f'1 < n <= {nmax}', agree)


def check_mutations(checker, jmax):
    _, minima, _, _ = audit(jmax)
    shifted_violation = any(
        margin - (1 << level) * ((1 << level) - 3 ** a) <= 0
        for level, margin in minima.items()
        for a in range(level + 1)
        if 2 ** (level - 1) <= 3 ** a < 2 ** level)
    checker.check('mutation: auditing one member below the least '
                  'member exceeding 1 produces a violation',
                  shifted_violation)
    dropped, _, _, _ = audit(jmax, drop_level=2)
    tables = survivor_dp(jmax)
    predicted = {}
    for j in range(1, jmax + 1):
        dipping = [a for a in range(j + 1)
                   if 2 ** (j - 1) <= 3 ** a < 2 ** j]
        if dipping and tables[j - 1].get(dipping[0], 0):
            predicted[j] = tables[j - 1][dipping[0]]
    checker.check('mutation: an enumeration that drops dip level 2 '
                  'breaks the per-level DP identity',
                  dropped != predicted)


def main():
    arguments = evidence_parser('Verify L22: sigma = chi for all '
                                'n > 1 with chi(n) <= 30.').parse_args()
    checker = Checker()
    quick = arguments.quick

    check_audit(checker, 18 if quick else 30)
    check_scan(checker, 1 << 14 if quick else 1 << 20)
    check_mutations(checker, 10)

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
