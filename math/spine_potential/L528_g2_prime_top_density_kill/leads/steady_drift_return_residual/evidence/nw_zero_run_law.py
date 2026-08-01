#!/usr/bin/env python3
"""The exact depth-two zero-run law for P5.

(NW-A)  For an admissible P5 prefix with terminal z (in the z = x+1
        coordinate), the number of consecutive depth-two ZERO-LIFT extensions
        is exactly  max(0, floor(v2(z+4)/3)).
        Proof: -4 is the fixed point of the depth-two block map
        z -> (9z+4)/8, and z_i + 4 = (9/8)^i (z_0+4), so
        v2(z_i + 4) = v2(z_0+4) - 3i.  Block i is admissible at depth two iff
        v2(z_i) = 2 iff z_i = 4 (mod 8) iff v2(z_i + 4) >= 3.  A zero lift is
        exactly the case where the SAME integer realizes the longer cylinder.

(NW-B)  For the steering prefix 2^J,3 the terminal is z = (9^{J+2}-25)/4, so
        z + 4 = 9(9^{J+1}-1)/4 and v2(z+4) = 1 + v2(J+1) by LTE.  Hence the
        zero-run is EXACTLY floor((1+v2(J+1))/3), the least J achieving run r
        is J = 2^{3r-1} - 1, and the steering counterfamily is exactly optimal
        within this shape -- with the matching upper bound that J+1 odd gives
        run zero.

(NW-C)  Census: max v2(z_P + 4) over all level-K cylinders' least
        representatives, K = 1..KMAX, with explicit witnesses.  Tests whether
        the true growth of the worst zero-run is logarithmic (the 2^J,3 shape)
        or linear in K.
"""

from __future__ import annotations

import argparse
import json


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1 if n else 10 ** 9


def p5_depths(z: int, blocks: int):
    out = []
    for _ in range(blocks):
        d = v2(z)
        z = (3 ** d * (z >> d) + 1) // 2
        out.append(d)
    return out, z


def depth_two_run(z: int) -> int:
    """Literal count: how many consecutive depth-two blocks z admits."""
    k = 0
    while v2(z) == 2:
        z = (9 * z + 4) // 8
        k += 1
    return k


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kmax", type=int, default=18)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    R = {}

    # ---- NW-A: the law, tested against literal iteration on many terminals
    law = {"tested": 0, "mismatches": []}
    for z in range(4, 200000, 4):
        pred = max(0, v2(z + 4) // 3)
        got = depth_two_run(z)
        law["tested"] += 1
        if pred != got:
            law["mismatches"].append({"z": z, "pred": pred, "got": got})
            if len(law["mismatches"]) > 8:
                break
    R["NW_A_law_vs_literal"] = law

    # ---- NW-B: the steering family, exact run = floor((1+v2(J+1))/3)
    fam = []
    for J in range(1, 400):
        z = (9 ** (J + 2) - 25) // 4
        fam.append({"J": J, "v2_J_plus_1": v2(J + 1),
                    "predicted_run": max(0, (1 + v2(J + 1)) // 3),
                    "literal_run": depth_two_run(z)})
    R["NW_B_steering_family"] = {
        "all_match": all(f["predicted_run"] == f["literal_run"] for f in fam),
        "runs_by_J_first_40": fam[:40],
        "least_J_for_run_r": {
            r: min((f["J"] for f in fam if f["literal_run"] >= r), default=None)
            for r in range(1, 4)},
    }

    # ---- NW-C: census of max v2(terminal + 4) over level-K cylinders
    # node = (least z0, modulus 2^N, terminal, 3^D)
    nodes = [(0, 1, 0, 1)]
    rows = []
    for lev in range(args.kmax):
        nxt = []
        for z0, mod, term, p3 in nodes:
            for d in (2, 3):
                t = next(t for t in range(2 ** (d + 1)) if v2(term + t * p3) == d)
                nz0 = z0 + t * mod
                nt = term + t * p3
                nt = (3 ** d * (nt >> d) + 1) // 2
                nxt.append((nz0 if nz0 > 0 else nz0 + mod * 2 ** (d + 1),
                            mod << (d + 1), nt, p3 * 3 ** d))
        nodes = nxt
        best_v, best_node = -1, None
        for z0, mod, term, p3 in nodes:
            vv = v2(term + 4)
            if vv > best_v:
                best_v, best_node = vv, (z0, mod, term)
        run = max(0, best_v // 3)
        # log-shape comparison: the 2^J,3 family needs J ~ 2^{3run-1}
        rows.append({"K": lev + 1, "cylinders": len(nodes),
                     "max_v2_terminal_plus_4": best_v,
                     "implied_depth_two_zero_run": run,
                     "witness_least_x": best_node[0] - 1,
                     "witness_modulus_bits": best_node[1].bit_length() - 1,
                     "steering_shape_K_needed_for_same_run":
                         (2 ** (3 * run - 1) if run >= 1 else 0)})
    R["NW_C_census"] = rows

    with open(args.output, "w") as f:
        json.dump(R, f, indent=2, sort_keys=True, default=str)

    print(f"NW-A  law vs literal: {law['tested']} terminals tested, "
          f"{len(law['mismatches'])} mismatches")
    print(f"NW-B  steering family J=1..399: predicted == literal for all: "
          f"{R['NW_B_steering_family']['all_match']}; "
          f"least J for run r: {R['NW_B_steering_family']['least_J_for_run_r']}")
    print("NW-C  max v2(terminal+4) over level-K cylinders:")
    for r in rows:
        print(f"   K={r['K']:2d}  cyls={r['cylinders']:7d}  "
              f"max v2(z+4)={r['max_v2_terminal_plus_4']:3d}  "
              f"=> depth-2 zero-run {r['implied_depth_two_zero_run']:2d}  "
              f"(the 2^J,3 shape would need K={r['steering_shape_K_needed_for_same_run']})  "
              f"witness x={r['witness_least_x']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
