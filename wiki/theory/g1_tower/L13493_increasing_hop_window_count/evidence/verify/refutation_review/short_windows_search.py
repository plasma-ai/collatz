#!/usr/bin/env python3
"""Exhaustive attack on section 11 of L13493 and a survey of short windows.

Every window has the same data as the window (x_(c_0), 0, c_1 - c_0, ...)
on the orbit of the odd number y = x_(c_0) (time 0 is always an anchor of
an odd start). So enumerating all odd y <= Y and all anchor tuples of the
orbit of y with c_0 = 0 enumerates EVERY window with x_(c_0) <= Y.

For k = 1: every window obeying the gap rule 2 G_0 < 3 d_1 is checked
exactly against section 11's two inequalities,
  x_(c_1) + 1 < (y + 1)^16      (log2 y_(c_1) < 16 h),
  2^N < (y + 1)^40             (N < 40 h),
and the largest N / h is reported (float, for information only).
For k = 2, 3 the largest N / h among windows obeying the gap rule in every
hop is reported, to show how far such windows stay from N >= 100 h.

Usage: python short_windows_search.py [Y]
"""

import math
import sys


def v2(a: int) -> int:
    return (a & -a).bit_length() - 1


def main() -> int:
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 200001
    bad = 0
    count = [0, 0, 0, 0]
    best = [(0.0, 0, 0)] * 4
    for y in range(1, top + 1, 2):
        # orbit of y until it reaches 1, then a few more steps (all later anchors
        # sit in the cycle {1, 2} with depth 1 and cannot obey the gap rule)
        xs, x, steps_after_one = [y], y, 0
        while steps_after_one < 6:
            x = (3 * x + 1) // 2 if x & 1 else x // 2
            xs.append(x)
            if x == 1 or steps_after_one:
                steps_after_one += 1
        an = [c for c in range(len(xs)) if xs[c] & 1 and (c == 0 or xs[c - 1] % 2 == 0)
              and c + v2(xs[c] + 1) < len(xs)]
        depth = {c: v2(xs[c] + 1) for c in an}
        h = math.log2(y + 1)
        # depth-first over windows c_0 = 0 < c_1 < ... with the gap rule in every hop
        stack = [(0, 0, 0)]  # (current anchor, hops so far, N so far)
        while stack:
            c, hops, n_tot = stack.pop()
            if hops == 3:
                continue
            for c1 in an:
                if c1 <= c:
                    continue
                g = c1 - c - depth[c]
                if g < 1 or not 2 * g < 3 * depth[c1]:
                    continue
                n_new = n_tot + g + depth[c1]
                k = hops + 1
                count[k] += 1
                if k == 1:
                    ok = (xs[c1] + 1 < (y + 1) ** 16) and (1 << n_new) < (y + 1) ** 40
                    bad += not ok
                if n_new / h > best[k][0]:
                    best[k] = (n_new / h, y, n_new)
                stack.append((c1, k, n_new))
    print(f"all odd x_(c_0) <= {top}: windows with the gap rule in every hop:"
          f" k=1: {count[1]}, k=2: {count[2]}, k=3: {count[3]}")
    print(f"k = 1: violations of log2 y_(c_1) < 16 h or N < 40 h: {bad}")
    for k in (1, 2, 3):
        r, y, n_tot = best[k]
        print(f"  k = {k}: max N/h = {r:.4f} (x_(c_0) = {y}, N = {n_tot})")
    # control: the same exact test with 40 replaced by 2 must find a violation
    control = best[1][0] > 2 and (1 << best[1][2]) >= (best[1][1] + 1) ** 2
    print(f"control: some k = 1 gap-rule window has 2^N >= (y+1)^2, i.e. N >= 2h: {control}")
    ok = bad == 0 and count[1] > 0 and control
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
