#!/usr/bin/env python3
"""Bounded exact probe for the prepaid-agreement ledger."""

from __future__ import annotations

import argparse
import json


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def floor_log2(n: int) -> int:
    assert n > 0
    return n.bit_length() - 1


def ceil_log2(n: int) -> int:
    assert n > 0
    return (n - 1).bit_length()


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_to_one(seed: int, cap: int) -> list[int]:
    xs = [seed]
    while xs[-1] != 1 and len(xs) - 1 < cap:
        xs.append(T(xs[-1]))
    if xs[-1] != 1:
        raise RuntimeError(f"bound hit for seed {seed}: {cap} shortcut steps")
    # The extra 1,2,1 tail supplies one final anchor successor safely.
    xs.extend([2, 1])
    return xs


def anchors(xs: list[int]) -> list[tuple[int, int, int]]:
    """Return (index, depth d=v2(x+1), odd mantissa m) at odd-run starts."""
    depth = [v2(x + 1) if x & 1 else 0 for x in xs]
    out = []
    for i, d in enumerate(depth):
        if d >= 1 and (i == 0 or depth[i - 1] == 0):
            out.append((i, d, (xs[i] + 1) >> d))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--modulus-bits", type=int, default=16)
    ap.add_argument("--max-window-hops", type=int, default=4)
    ap.add_argument("--max-steps", type=int, default=10_000)
    args = ap.parse_args()
    if not (2 <= args.modulus_bits <= 20):
        raise SystemExit("--modulus-bits must lie in [2,20]")
    if not (1 <= args.max_window_hops <= 12):
        raise SystemExit("--max-window-hops must lie in [1,12]")
    if not (1 <= args.max_steps <= 1_000_000):
        raise SystemExit("--max-steps must lie in [1,1000000]")

    limit = 1 << args.modulus_bits
    total_hops = 0
    windows = 0
    supercritical = 0
    max_constant = (-1, None)
    max_steps_seen = 0
    first_sign_control = None

    for seed in range(1, limit, 2):
        xs = orbit_to_one(seed, args.max_steps)
        max_steps_seen = max(max_steps_seen, len(xs) - 3)
        anc = anchors(xs)
        hops = []
        for left, right in zip(anc, anc[1:]):
            r, d, m = left
            rp, dp, mp = right
            exit_index = r + d
            y = pow(3, d) * m - 1
            g = rp - exit_index
            assert xs[exit_index] == y
            assert g == v2(y) >= 1
            a = dp + g
            c = pow(2, g) - 1
            assert mp * pow(2, a) == pow(3, d) * m + c
            hops.append((d, a, c, m, mp, g, dp))
        total_hops += len(hops)

        for i in range(len(hops)):
            D = A = C = 0
            m0 = hops[i][3]
            mend = m0
            for ell in range(1, min(args.max_window_hops, len(hops) - i) + 1):
                d, a, c, m_here, m_next, _g, _dp = hops[i + ell - 1]
                assert m_here == mend
                C = pow(3, d) * C + c * pow(2, A)
                D += d
                A += a
                mend = m_next
                assert mend * pow(2, A) == pow(3, D) * m0 + C
                windows += 1

                denom = pow(2, A) - pow(3, D)  # odd, never zero
                numerator_before = m0 * denom - C
                numerator_after = mend * denom - C
                if numerator_before == 0:
                    # An inhabited subcritical fixed point has infinite
                    # agreement on both sides; the finite-v2 spend equation
                    # is the off-center statement.
                    assert numerator_after == 0
                else:
                    assert numerator_after != 0
                    assert v2(numerator_after) == v2(numerator_before) - A

                if pow(3, D) > pow(2, A):
                    supercritical += 1
                    assert denom < 0 and C > 0  # m*=C/denom < 0
                    positive_den = -denom
                    # m - m* = (positive_den*m+C)/positive_den, odd denom.
                    agreement = v2(positive_den * m0 + C)
                    constant = ceil_log2(positive_den + C)
                    assert agreement <= floor_log2(m0) + constant
                    if constant > max_constant[0]:
                        max_constant = (
                            constant,
                            {
                                "seed": seed,
                                "window_start": i,
                                "window_hops": ell,
                                "D": D,
                                "A": A,
                                "C": C,
                            },
                        )
                    # Carry-sign flip gives center (-C)/denom > 0.
                    if first_sign_control is None:
                        first_sign_control = {
                            "seed": seed,
                            "D": D,
                            "A": A,
                            "C": C,
                            "plus_center_sign": "negative",
                            "flipped_center_sign": "positive",
                        }

    assert windows > 0 and supercritical > 0 and first_sign_control is not None

    flagship = 0
    max_ride = 0
    digit_drop_witness = None
    for m in range(15, limit, 16):
        flagship += 1
        mp = (9 * m + 1) // 8
        assert 8 * mp == 9 * m + 1
        assert mp + 1 == 9 * (m + 1) // 8
        c = v2(m + 1)
        assert v2(mp + 1) == c - 3
        predicted = (c - 1) // 3
        cur = m
        ridden = 0
        while cur % 16 == 15:
            cur = (9 * cur + 1) // 8
            ridden += 1
        assert ridden == predicted
        max_ride = max(max_ride, ridden)
        if digit_drop_witness is None and v2(mp + 1) != c - 2:
            digit_drop_witness = {
                "m": m,
                "v2_m_plus_1": c,
                "actual_next": c - 3,
                "mutated_digit_drop": c - 2,
            }

    # Centers: plus f(m)=(9m+1)/8 has -1; twin f(m)=(9m-1)/8 has +1.
    assert (9 * (-1) + 1) == 8 * (-1)
    assert (9 * 1 - 1) == 8 * 1
    assert digit_drop_witness is not None

    print(
        json.dumps(
            {
                "bounds": {
                    "odd_starts": limit // 2,
                    "representatives": f"1 <= seed < 2^{args.modulus_bits}, odd",
                    "max_shortcut_steps_per_start": args.max_steps,
                    "largest_steps_to_one_seen": max_steps_seen,
                    "max_window_hops": args.max_window_hops,
                },
                "anchor_hops": total_hops,
                "windows_checked": windows,
                "supercritical_windows_checked": supercritical,
                "largest_exhibited_word_constant": {
                    "ceil_log2_den_plus_C": max_constant[0],
                    "witness": max_constant[1],
                },
                "flagship_residues_checked": flagship,
                "maximum_flagship_ride_in_range": max_ride,
                "plus_flagship_center": "-1",
                "twin_flagship_center": "+1 (inhabited fixed point)",
                "controls": {
                    "carry_sign_flip_fired": True,
                    "carry_sign_flip_witness": first_sign_control,
                    "digit_drop_fired": True,
                    "digit_drop_witness": digit_drop_witness,
                },
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
