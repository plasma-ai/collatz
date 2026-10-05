#!/usr/bin/env python3
"""Leg F — the horizon window k0 = n - 1 under s1 at c = 1.

L199 corollary input under attack: under s1 with c = 1 the scheduled
window is k0(x) = floor(log2 x) = n - 1 for EVERY x in [2^(n-1), 2^n)
(the author's evidence asserts it at block endpoints only).

Route: independent of the author's power-bracketing routine — k0 is
computed as bit_length - 1 and then CERTIFIED by the exact integer
bracket 2^k0 <= x < 2^(k0+1) (so the leg does not assume bit_length
semantics either); the iff with block membership is checked in both
directions over FULL blocks at n in {2..14} and at boundary/interior
points of large blocks n in {40, 64}.

What would make this leg fail: any off-by-one window convention
(k0 = n, k0 = ceil(log2 x), a bracket 2^k0 < x <= 2^(k0+1)) fails the
bracket or the iff on the first block checked.

Exact integer arithmetic; deterministic. Rerun: python3 leg_f_schedule.py
"""

import sys


def k0_certified(x):
    k = x.bit_length() - 1
    assert (1 << k) <= x < (1 << (k + 1)), x
    return k


def main():
    all_ok = True
    # full blocks, both directions of the iff
    ok = True
    for n in range(2, 15):
        lo, hi = 1 << (n - 1), 1 << n
        ok = ok and all(k0_certified(x) == n - 1 for x in range(lo, hi))
        ok = ok and k0_certified(hi) == n  # first point past the block
        ok = ok and k0_certified(lo - 1) == n - 2  # last point before
    all_ok = all_ok and ok
    print(f'  [{"ok" if ok else "FAIL"}] k0(x) = n - 1 on the FULL '
          'block [2^(n-1), 2^n) for n = 2..14, and != n - 1 just '
          'outside (both directions of the iff)')

    # large-scale spot points, exact
    ok = True
    for n in (40, 64):
        lo, hi = 1 << (n - 1), 1 << n
        for x in (lo, lo + 1, 3 * (1 << (n - 2)) + 5, hi - 1):
            ok = ok and k0_certified(x) == n - 1
    all_ok = all_ok and ok
    print(f'  [{"ok" if ok else "FAIL"}] boundary + interior spot '
          'points at n = 40, 64 (exact integer brackets)')

    print('LEG F: ' + ('PASS' if all_ok else 'FAIL'))
    return 0 if all_ok else 1


if __name__ == '__main__':
    sys.exit(main())
