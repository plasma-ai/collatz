#!/usr/bin/env python3
"""Firstness screen: the S-dominance violations on greedy L(6) with
K <= 3,000,000 are exactly the four recorded pairs.

Method, exact stdlib integers throughout: alpha = log2(3) is certified to
~100 fractional bits by shift-and-square on a 2^200 scale (each squaring at
most doubles the relative floor error, so the accumulated error stays below
2^-95); {K alpha} is tracked in 90-bit integer fixed point (accumulated
truncation error below 2^-68 over the whole range); every K whose fractional
part falls in the violation window widened by a 1e-5 safety margin -- five
orders of magnitude above every error term -- is then decided by exact
big-integer arithmetic.  Floats appear only in the window's display and its
1e-5-margined endpoints, never in a verdict.

Runtime ~25 s (dominated by the 3e6-step fixed-point scan).  Exit 0 only if
the exact violation set is the recorded four.
"""

import math
import sys

EXPECTED = [284075, 474612, 665149, 855686]


def main() -> int:
    scale = 1 << 200
    y = 3 * scale // 2                      # alpha = 1 + log2(3/2)
    afrac90 = 0
    for _ in range(90):
        y = y * y // scale
        if y >= 2 * scale:
            afrac90 = (afrac90 << 1) | 1
            y //= 2
        else:
            afrac90 <<= 1
    assert abs(afrac90 / 2 ** 90 - (math.log2(3) - 1)) < 1e-15

    lo = (7 * 2 ** 19 - 1) / (6 * 2 ** 19)  # the rho window of the addendum
    hi = 7 / 6
    margin = 1e-5
    w_lo = int((math.log2(lo) - margin) * 2 ** 90)
    w_hi = int((math.log2(hi) + margin) * 2 ** 90)

    acc, cand = 0, []
    mask = (1 << 90) - 1
    for k in range(1, 3_000_001):
        acc = (acc + afrac90) & mask
        if w_lo <= acc <= w_hi:
            cand.append(k)
    print(f"screen candidates in the widened window: {len(cand)}")

    exact, p, kp = [], 1, 0
    for k in cand:
        p *= pow(3, k - kp)
        kp = k
        a = p.bit_length() - 1
        assert (1 << a) <= p < (1 << (a + 1))
        s = 7 * (1 << a) - 6 * p
        if 0 < s < (1 << (a - 19)):
            exact.append(k)
    ok = exact == EXPECTED
    print(f"exact violations with K <= 3e6: {exact} (expected {EXPECTED})")
    print("DONE s_dominance_screen_3e6" if ok else "FAILED s_dominance_screen_3e6")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
