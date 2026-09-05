#!/usr/bin/env python3
"""Leg B — budget boundary by closed-form floor counting.

L199 consequence under attack: every residue class mod 2^(k+d) meets
the dyadic block [2^(n-1), 2^n) iff k + d <= n - 1, and classes with
k + d > n - 1 contribute at most ONE member per block.

Route (different primitive from the author's evidence): the author
iterates every x in the block and increments a per-class histogram.
This leg never enumerates block members: for every class r mod M it
counts members by the closed form
floor((hi - 1 - r)/M) - floor((lo - 1 - r)/M) and checks the boundary
claims from the counts alone, at n in {9, 11, 13} (disjoint from the
author's {10, 12}) across k + d in {n-3, ..., n+2}.

Checked per (n, k+d): below/at the boundary every class has exactly
2^(n-1-(k+d)) members (>= 1, uniform); above it max count is 1 and
some class has 0 (not every class meets the block); counts total the
block. The iff is exercised on both sides of the boundary.

What would make this leg fail: a wrong boundary (e.g. k + d <= n
instead of <= n - 1) fails at k + d = n; a class beyond the boundary
with two members would break the max-count check; any miscount breaks
the total.

Exact integer arithmetic; deterministic; bounds are the n/kd lists
below. Rerun: python3 leg_b_budget_floor.py
"""

import sys


def members(r, m, lo, hi):
    """Count x in [lo, hi) with x == r mod m, by floor arithmetic."""
    return (hi - 1 - r) // m - (lo - 1 - r) // m


def main():
    all_ok = True
    for n in (9, 11, 13):
        lo, hi = 1 << (n - 1), 1 << n
        for kd in range(n - 3, n + 3):
            m = 1 << kd
            counts = [members(r, m, lo, hi) for r in range(m)]
            total_ok = sum(counts) == hi - lo
            if kd <= n - 1:
                expect = 1 << (n - 1 - kd)
                ok = total_ok and all(c == expect for c in counts)
                verdict = (f'every class has exactly 2^{n - 1 - kd} '
                           'members (guaranteed membership)')
            else:
                ok = (total_ok and max(counts) == 1
                      and min(counts) == 0)
                verdict = ('max one member per class, some class '
                           'empty (sporadic, not class-forced)')
            all_ok = all_ok and ok
            print(f'  [{"ok" if ok else "FAIL"}] n = {n}, '
                  f'k + d = {kd} ({"<=" if kd <= n - 1 else ">"} '
                  f'n - 1): {verdict}')
    print('LEG B: ' + ('PASS' if all_ok else 'FAIL'))
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
