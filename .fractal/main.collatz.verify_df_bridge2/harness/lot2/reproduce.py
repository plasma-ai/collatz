#!/usr/bin/env python3
"""Direct-integer reproduction of Corollary B's amortization family."""

from __future__ import annotations

import argparse


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(seed: int, n: int) -> list[int]:
    xs = [seed]
    for _ in range(n):
        xs.append(T(xs[-1]))
    return xs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kmax", type=int, default=512)
    ap.add_argument("--cycle-windows", type=int, default=64)
    ap.add_argument("--perturb-representative", action="store_true")
    a = ap.parse_args()
    assert 0 <= a.kmax <= 2048 and 1 <= a.cycle_windows <= 256

    seeds = windows = zero_bad = tracking_bad = support_bad = depth_bad = 0
    for k in range(a.kmax + 1):
        M = 1 << k
        xs = orbit(M, k + 2 * a.cycle_windows + 2)
        seeds += 1
        support_bad += xs[k] != 1
        for j in range(1, a.cycle_windows + 1):
            t = k + 2 * j
            assert t > M.bit_length() - 1
            windows += 1
            Rt = M                       # M < 2^t and realizes the prefix
            RN = M + ((1 << t) if a.perturb_representative else 0)
            y = xs[t]
            F = (RN - Rt) >> t
            predicates = (F == 0, RN == Rt, (y + 1) % 2 == 0,
                          xs[t] & 1 == 1)
            zero_bad += len(set(predicates)) != 1
            tracking_bad += not (xs[t] == 1 and xs[t + 1] == 2)
            depth = ((y + 1) & -(y + 1)).bit_length() - 1
            depth_bad += depth != 1

    # Separate M=1 exhibit, taken much farther than the pinned 128 windows.
    m1_anchors = 1024
    xs = orbit(1, 2 * m1_anchors + 2)
    m1_bad = sum(not (xs[t] == 1 and xs[t + 1] == 2)
                 for t in range(2, 2 * m1_anchors + 1, 2))
    nominal_index_product = 1 << m1_anchors
    actual_nested_points = 1
    total_bad = zero_bad + tracking_bad + support_bad + depth_bad + m1_bad
    print(f"POWER_OF_TWO_SEEDS={seeds} MAX_EXPONENT={a.kmax}")
    print(f"LATE_WINDOWS={windows} ZERO_EQUIVALENCE_BAD={zero_bad}")
    print(f"TRACKING_BAD={tracking_bad} SUPPORT_BAD={support_bad}")
    print(f"DEPTH_ONE_BAD={depth_bad}")
    print(f"M1_ANCHORS={m1_anchors} M1_BAD={m1_bad}")
    print(f"NOMINAL_INDEPENDENT_INDEX_PRODUCT=2^{m1_anchors}")
    print(f"NOMINAL_PRODUCT_EXACT={nominal_index_product}")
    print(f"ACTUAL_NESTED_POINTS={actual_nested_points}")
    print(f"TOTAL_BAD={total_bad}")
    print("FAIL_INPUT=--perturb-representative")
    return 1 if total_bad else 0


if __name__ == "__main__":
    raise SystemExit(main())

