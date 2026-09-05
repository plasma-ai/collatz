#!/usr/bin/env python3
"""Exact modular scan of the numerical collar-inertness predictions.

This does not instantiate the unpublished constants in 04-C.  It probes a
fixed, explicitly stated proxy collar and the exact m~=1 tube.
"""

from __future__ import annotations

import argparse
import json


def v2(n: int) -> int:
    assert n != 0
    return (n & -n).bit_length() - 1


def hop_data(d: int, a3: int, stem: int, precision: int):
    """Return (g,d') from 3^(d+a3)*stem using exact residue arithmetic."""
    mod = 1 << precision
    z = (pow(3, d + a3, mod) * stem) % mod
    zm1 = (z - 1) % mod
    if zm1 == 0:
        raise RuntimeError(("precision-gap", d, a3, stem, precision))
    g = v2(zm1)
    u = zm1 >> g
    up1 = (u + 1) % (1 << (precision - g))
    if up1 == 0:
        raise RuntimeError(("precision-spike", d, a3, stem, precision, g))
    dp = v2(up1)
    # Exact signed congruence at the available precision.
    if (z - (1 - (1 << g))) % (1 << (g + dp)):
        raise RuntimeError(("signed-congruence", d, a3, stem, g, dp))
    return g, dp, z


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tube-d-max", type=int, required=True)
    ap.add_argument("--collar-d-max", type=int, required=True)
    ap.add_argument("--precision", type=int, required=True)
    ap.add_argument("--collar-constant", type=int, default=16)
    args = ap.parse_args()
    if args.precision < 64:
        raise SystemExit("precision must be >=64")

    failures = []
    mutations = {"wrong_lte_parity": 0, "fake_dp_le_1": 0,
                 "wrong_carry_sign": 0}
    tube_max = {"g": (-1, None), "dp": (-1, None)}
    tube_checked = 0
    for d in range(2, args.tube_d_max + 1):
        try:
            g, dp, z = hop_data(d, 0, 1, args.precision)
        except RuntimeError as exc:
            failures.append(exc.args[0])
            continue
        expected = 1 if d & 1 else 2 + v2(d)
        if g != expected:
            failures.append(("LTE", d, g, expected))
        wrong = 1 if not (d & 1) else 2 + v2(d)
        if g != wrong:
            mutations["wrong_lte_parity"] += 1
        if dp > 1:
            mutations["fake_dp_le_1"] += 1
        if (z - (1 + (1 << g))) % (1 << (g + dp)):
            mutations["wrong_carry_sign"] += 1
        if d >= 32 and not (100 * g < 58 * d):
            failures.append(("tube-no-crash-proxy", d, g))
        if d >= 32 and dp > d.bit_length() ** 2:
            failures.append(("tube-polylog-proxy", d, dp, d.bit_length() ** 2))
        if g > tube_max["g"][0]:
            tube_max["g"] = (g, d)
        if dp > tube_max["dp"][0]:
            tube_max["dp"] = (dp, d)
        tube_checked += 1

    stems = (1, 5, 7, 11, 13, 17, 25, 31, 41, 73, 127, 205, 257)
    stems = tuple(m for m in stems if m & 1 and m % 3)
    collar_checked = 0
    collar_max = {"g": (-1, None), "dp": (-1, None)}
    # Proxy collar, stated exactly:
    #   C * bit_length(stem) * bit_length(d)^2 <= d.
    # This is a stricter, finite binary-height analogue of h(m~) <=
    # d/(C log(d)^2); it does not claim to use 04-C's analytic C.
    for d in range(32, args.collar_d_max + 1):
        logceil = d.bit_length()
        for stem in stems:
            if args.collar_constant * stem.bit_length() * logceil * logceil > d:
                continue
            for a3 in range(4):
                try:
                    g, dp, z = hop_data(d, a3, stem, args.precision)
                except RuntimeError as exc:
                    failures.append(exc.args[0])
                    continue
                if not (100 * g < 58 * d):
                    failures.append(("collar-no-crash-proxy", d, a3, stem, g))
                if dp > logceil ** 2:
                    failures.append(("collar-polylog-proxy", d, a3, stem,
                                     dp, logceil ** 2))
                if dp > 1:
                    mutations["fake_dp_le_1"] += 1
                if (z - (1 + (1 << g))) % (1 << (g + dp)):
                    mutations["wrong_carry_sign"] += 1
                if g > collar_max["g"][0]:
                    collar_max["g"] = (g, (d, a3, stem))
                if dp > collar_max["dp"][0]:
                    collar_max["dp"] = (dp, (d, a3, stem))
                collar_checked += 1

    ok = not failures and all(v > 0 for v in mutations.values())
    print(f"BOUND tube_d_max={args.tube_d_max} "
          f"collar_d_max={args.collar_d_max} precision={args.precision} "
          f"collar_constant={args.collar_constant}")
    print(f"PROXY collar: {args.collar_constant}*bit_length(stem)*"
          "bit_length(d)^2 <= d; a3 in 0..3; stems=" + repr(stems))
    print(f"COUNTS tube={tube_checked} collar={collar_checked}")
    print("TUBE_MAX", json.dumps(tube_max, sort_keys=True))
    print("COLLAR_MAX", json.dumps(collar_max, sort_keys=True))
    print("MUTATION_HITS", json.dumps(mutations, sort_keys=True))
    print("FAILURES", json.dumps(failures[:20]))
    print("RESULT", "GREEN" if ok else "RED")
    raise SystemExit(0 if ok else 1)


if __name__ == "__main__":
    main()
