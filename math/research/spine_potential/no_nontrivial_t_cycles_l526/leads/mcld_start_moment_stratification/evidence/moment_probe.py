#!/usr/bin/env python3
"""Exact finite-population probe of the [05-A] annealed/quenched split.

For every odd start in [1,max_x), and separately its upper half, compute the
first max_r maximal-one-run ("crossing") conductors

    c_nu = u_nu / 3^min(v3(u_nu), f_nu),
    x_nu + 1 = 2^s_nu u_nu,

where f_nu is the number of odd shortcut letters before the crossing.  Let
L_r be their lcm.  The reciprocal mean is enclosed with integers only by

 sum floor(2^B/L_r)/(N 2^B) <= E(1/L_r)
   < (sum floor(2^B/L_r)+N)/(N 2^B).

Dyadic logarithm brackets are certified by raising rational endpoints to
the fixed integer power LOG_SCALE.  No floating point is used.
"""

from __future__ import annotations

import argparse
import json
from math import gcd
from pathlib import Path


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    ans = 0
    while n % 3 == 0:
        n //= 3
        ans += 1
    return ans


def floor_neglog2_scaled(num: int, den: int, scale: int) -> int:
    """floor(scale*(-log2(num/den))) for 0 < num <= den, exactly."""
    assert 0 < num <= den and scale >= 1
    lhs0 = pow(num, scale)
    rhs = pow(den, scale)
    lo, hi = 0, scale * (den.bit_length() - num.bit_length() + 2)
    while (lhs0 << hi) <= rhs:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if (lhs0 << mid) <= rhs:
            lo = mid
        else:
            hi = mid
    return lo


def rat(n: int, d: int) -> str:
    g = gcd(n, d)
    return f"{n // g}/{d // g}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-x", type=int, required=True,
                    help="exclusive upper bound; must be an even power of two")
    ap.add_argument("--max-r", type=int, required=True)
    ap.add_argument("--scale-bits", type=int, default=384)
    ap.add_argument("--log-scale", type=int, default=256)
    ap.add_argument("--json-out", type=Path, required=True)
    args = ap.parse_args()
    assert args.max_x >= 16 and args.max_x & (args.max_x - 1) == 0
    assert 1 <= args.max_r <= 40
    assert args.scale_bits >= 8 * args.max_r

    half = args.max_x // 2
    cohorts = {
        "full": {
            "n": args.max_x // 2,
            "sum_recip_floor": [0] * args.max_r,
            "sum_floor_log2": [0] * args.max_r,
            "hit_one": [0] * args.max_r,
            "below_46": [0] * args.max_r,
        },
        "upper_half": {
            "n": args.max_x // 4,
            "sum_recip_floor": [0] * args.max_r,
            "sum_floor_log2": [0] * args.max_r,
            "hit_one": [0] * args.max_r,
            "below_46": [0] * args.max_r,
        },
    }
    unit = 1 << args.scale_bits

    for start in range(1, args.max_x, 2):
        x = start
        f_before = 0
        L = 1
        ever_one = x == 1
        which = ("full", "upper_half") if start >= half else ("full",)
        for ri in range(args.max_r):
            # x is the odd endpoint beginning a maximal run of odd letters.
            s = v2(x + 1)
            u = (x + 1) >> s
            b = v3(u)
            c = u // pow(3, min(b, f_before))
            L = L * c // gcd(L, c)
            for name in which:
                row = cohorts[name]
                row["sum_recip_floor"][ri] += unit // L
                row["sum_floor_log2"][ri] += L.bit_length() - 1
                row["hit_one"][ri] += int(ever_one)
                row["below_46"][ri] += int(L <= pow(46, ri + 1))

            # Advance to the next crossing start: s odd steps, then all zeros.
            y = pow(3, s) * u - 1
            assert y > 0 and y % 2 == 0
            x = y >> v2(y)
            f_before += s
            ever_one |= x == 1

    result: dict[str, object] = {
        "parameters": vars(args) | {"json_out": str(args.json_out)},
        "arithmetic": "integer only",
        "cohorts": {},
    }
    print("[05-A] exact finite-population reciprocal-lcm probe")
    print(f"bounds: odd x < {args.max_x}, max_r={args.max_r}, "
          f"reciprocal scale=2^{args.scale_bits}, log scale=1/{args.log_scale}")
    for name, data in cohorts.items():
        N = data["n"]
        print(f"\nCOHORT {name}: N={N}")
        rows = []
        prev_alo = prev_ahi = None
        for ri in range(args.max_r):
            r = ri + 1
            sf = data["sum_recip_floor"][ri]
            den = N * unit
            lo_num, hi_num = sf, sf + N
            assert lo_num > 0
            # Because -log is decreasing, upper reciprocal endpoint gives the
            # lower exponent endpoint.
            alo_s = floor_neglog2_scaled(hi_num, den, args.log_scale)
            ahi_s = floor_neglog2_scaled(lo_num, den, args.log_scale) + 1
            glog_lo_num = data["sum_floor_log2"][ri]
            glog_hi_num = glog_lo_num + N
            beats_bar = lo_num * pow(46, r) > den
            inc = None
            if prev_alo is not None:
                inc = {
                    "annealed_bits_lower": rat(alo_s - prev_ahi, args.log_scale),
                    "annealed_bits_upper": rat(ahi_s - prev_alo, args.log_scale),
                }
            row = {
                "r": r,
                "mean_recip_lower": rat(lo_num, den),
                "mean_recip_upper": rat(hi_num, den),
                "annealed_cumulative_bits_lower": rat(alo_s, args.log_scale),
                "annealed_cumulative_bits_upper": rat(ahi_s, args.log_scale),
                "annealed_bits_per_crossing_lower": rat(alo_s, args.log_scale * r),
                "annealed_bits_per_crossing_upper": rat(ahi_s, args.log_scale * r),
                "quenched_bits_per_crossing_lower": rat(glog_lo_num, N * r),
                "quenched_bits_per_crossing_upper": rat(glog_hi_num, N * r),
                "mean_recip_strictly_above_46_minus_r": beats_bar,
                "L_le_46_to_r": data["below_46"][ri],
                "hit_one_by_crossing": data["hit_one"][ri],
                "increment_from_previous": inc,
            }
            rows.append(row)
            print(
                f"r={r:2d} A_bits/r=[{row['annealed_bits_per_crossing_lower']},"
                f"{row['annealed_bits_per_crossing_upper']}] "
                f"Q_bits/r=[{row['quenched_bits_per_crossing_lower']},"
                f"{row['quenched_bits_per_crossing_upper']}] "
                f"E[1/L]>46^-r={beats_bar} L<=46^r={row['L_le_46_to_r']} "
                f"hit1={row['hit_one_by_crossing']}"
            )
            prev_alo, prev_ahi = alo_s, ahi_s
        result["cohorts"][name] = {"population": N, "rows": rows}

    args.json_out.write_text(json.dumps(result, indent=2) + "\n")
    # Anchors make this an exit-0 probe rather than an unchecked data dump.
    # A constant C can absorb the small-r rows, so the meaningful toy check is
    # whether the reciprocal moment eventually crosses above 46^-r and whether
    # its certified exponent is separated from the quenched bit-length bracket.
    for c in result["cohorts"].values():
        last = c["rows"][-1]
        assert last["mean_recip_strictly_above_46_minus_r"]
        a_hi_num, a_hi_den = map(int, last["annealed_bits_per_crossing_upper"].split("/"))
        q_lo_num, q_lo_den = map(int, last["quenched_bits_per_crossing_lower"].split("/"))
        assert a_hi_num * q_lo_den < q_lo_num * a_hi_den
    print("RESULT: PASS (finite-population brackets computed; at max_r each toy mean "
          "exceeds 46^-r and annealed/quenched exponents are separated)")


if __name__ == "__main__":
    main()
