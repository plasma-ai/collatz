#!/usr/bin/env python3
"""The constant-depth run calculus for P5.

(NW-E) UNIFIED RUN LAW.  For depth d, the gap-one block map in z = x+1 is
       A_d(z) = (3^d z + 2^d)/2^{d+1}, with unique fixed point
       z*_d = 2^d/(2^{d+1} - 3^d).  Put

           w_d(z) = (2^{d+1} - 3^d) z - 2^d      [ = (2^{d+1}-3^d)(z - z*_d) ]

       Then A_d multiplies w_d by 3^d/2^{d+1}, so v2(w_d) drops by exactly
       d+1 per block, and the number of consecutive depth-d blocks from z is
       exactly  floor( v2(w_d(z)) / (d+1) ).
       d=2: w = -(z+4), run = floor(v2(z+4)/3).
       d=3: w = -(11z+8), run = floor(v2(11z+8)/4).

(NW-F) No positive integer's z-orbit follows an eventually periodic admissible
       P5 code.  (Re-derivation inside P5 of what L260 already owns at tier 2 --
       recorded as a soundness check on the calculus, not as a new result.)

(NW-G) RUN-EXIT LAW.  A maximal depth-2 run from z survives (the orbit
       continues in the {2,3} alphabet) only if v2(z+4) = 2 (mod 3); a maximal
       depth-3 run from z survives only if v2(11z+8) = 2 (mod 4), and then the
       next depth is exactly 2.  Every other residue kills the orbit at the run
       boundary.
"""

from __future__ import annotations

import argparse
import json
import random


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1 if n else 10 ** 9


def block(z: int, d: int) -> int:
    return (3 ** d * (z >> d) + 1) // 2


def run_length(z: int, d: int) -> int:
    """Literal count of consecutive depth-d blocks available from z."""
    k = 0
    while v2(z) == d:
        z = block(z, d)
        k += 1
    return k


def w(z: int, d: int) -> int:
    return (2 ** (d + 1) - 3 ** d) * z - 2 ** d


def survive(z: int, limit: int = 400):
    """Depth code of z in the {2,3} automaton until it exits (or limit)."""
    out = []
    for _ in range(limit):
        d = v2(z)
        if d not in (2, 3):
            return out, d
        z = block(z, d)
        out.append(d)
    return out, None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", type=int, default=200000)
    ap.add_argument("--output", required=True)
    args = ap.parse_args()

    R = {}
    rng = random.Random(20260801)

    # ---------------- NW-E: the unified law, both depths, literal iteration
    law = {"d2": {"tested": 0, "bad": []}, "d3": {"tested": 0, "bad": []}}
    for z in range(4, args.samples, 4):          # v2 >= 2
        pred = max(0, v2(w(z, 2)) // 3)
        got = run_length(z, 2)
        law["d2"]["tested"] += 1
        if pred != got:
            law["d2"]["bad"].append({"z": z, "pred": pred, "got": got})
    for z in range(8, args.samples, 8):          # v2 >= 3
        pred = max(0, v2(w(z, 3)) // 4)
        got = run_length(z, 3)
        law["d3"]["tested"] += 1
        if pred != got:
            law["d3"]["bad"].append({"z": z, "pred": pred, "got": got})
    # random large z as well, both depths
    big = {"tested": 0, "bad": []}
    for _ in range(4000):
        for d in (2, 3):
            z = rng.getrandbits(rng.randint(20, 400)) << (d)
            z |= 1 << d               # force v2 exactly d
            z &= ~((1 << d) - 1)
            if v2(z) != d:
                continue
            pred = max(0, v2(w(z, d)) // (d + 1))
            got = run_length(z, d)
            big["tested"] += 1
            if pred != got:
                big["bad"].append({"z": z, "d": d, "pred": pred, "got": got})
    R["NW_E_unified_law"] = {"d2": {"tested": law["d2"]["tested"],
                                    "mismatches": len(law["d2"]["bad"])},
                             "d3": {"tested": law["d3"]["tested"],
                                    "mismatches": len(law["d3"]["bad"])},
                             "random_large": {"tested": big["tested"],
                                              "mismatches": len(big["bad"])},
                             "examples_bad": (law["d2"]["bad"] + law["d3"]["bad"]
                                              + big["bad"])[:5]}

    # the fixed points, printed exactly
    R["fixed_points"] = {str(d): f"2^{d}/(2^{d+1}-3^{d}) = "
                                 f"{2**d}/{2**(d+1)-3**d}" for d in (1, 2, 3, 4)}

    # ---------------- NW-G: the run-exit law
    exit_tab = {"d2": {}, "d3": {}}
    for z in range(4, args.samples, 4):
        e = v2(w(z, 2)) % 3
        r = max(0, v2(w(z, 2)) // 3)
        zz = z
        for _ in range(r):
            zz = block(zz, 2)
        nxt = v2(zz)
        key = str(e)
        exit_tab["d2"].setdefault(key, {})
        exit_tab["d2"][key][str(min(nxt, 9))] = exit_tab["d2"][key].get(str(min(nxt, 9)), 0) + 1
    for z in range(8, args.samples, 8):
        f = v2(w(z, 3)) % 4
        r = max(0, v2(w(z, 3)) // 4)
        zz = z
        for _ in range(r):
            zz = block(zz, 3)
        nxt = v2(zz)
        key = str(f)
        exit_tab["d3"].setdefault(key, {})
        exit_tab["d3"][key][str(min(nxt, 9))] = exit_tab["d3"][key].get(str(min(nxt, 9)), 0) + 1
    R["NW_G_exit_table"] = exit_tab

    # ---------------- NW-F: eventually periodic codes have no positive realizer
    # soundness check: the fixed point of any periodic composite is negative.
    per = []
    for code in ([2], [3], [2, 3], [2, 2, 3], [3, 3, 2], [2, 3, 3, 2, 2]):
        from fractions import Fraction
        A, B = Fraction(1), Fraction(0)
        for d in code:
            A, B = A * Fraction(3 ** d, 2 ** (d + 1)), B * Fraction(3 ** d, 2 ** (d + 1)) + Fraction(1, 2)
        zstar = B / (1 - A)
        per.append({"code": code, "multiplier_A": str(A), "fixed_point": str(zstar),
                    "negative": zstar < 0})
    R["NW_F_periodic_fixed_points"] = per

    with open(args.output, "w") as f:
        json.dump(R, f, indent=2, sort_keys=True, default=str)

    e = R["NW_E_unified_law"]
    print(f"NW-E  unified run law: depth-2 {e['d2']['tested']} z tested, "
          f"{e['d2']['mismatches']} mismatches; depth-3 {e['d3']['tested']} tested, "
          f"{e['d3']['mismatches']} mismatches; random large "
          f"{e['random_large']['tested']} tested, {e['random_large']['mismatches']} mismatches")
    print("      fixed points: " + "; ".join(f"d={k}: {v}" for k, v in R["fixed_points"].items()))
    print("NW-G  exit table (residue of v2(w) -> next depth : count):")
    for d in ("d2", "d3"):
        for res in sorted(exit_tab[d]):
            print(f"   {d}  v2(w) = {res} (mod {3 if d=='d2' else 4})  ->  "
                  + ", ".join(f"depth {k}: {v}" for k, v in sorted(exit_tab[d][res].items(),
                                                                   key=lambda kv: int(kv[0]))))
    print("NW-F  periodic composites' fixed points:")
    for p in per:
        print(f"   code {p['code']}: A={p['multiplier_A']}  z*={p['fixed_point']}  "
              f"negative={p['negative']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
