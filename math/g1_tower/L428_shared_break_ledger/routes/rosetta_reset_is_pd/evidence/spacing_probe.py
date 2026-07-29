#!/usr/bin/env python3
"""Exact bounded probe of the pd-anchor spacing identity and H2 bracket.

For consecutive pd anchors rho<rho' with positive clearance Q at the even exit
e=rho+delta, the lead asserts

    Q = 3 delta' - 2(rho'-e),
    rho'-rho = delta + (3 delta' - Q)/2.

For V=ceil(Q/5), this gives
    3 delta' - 5V <= 2 Delta <= 3 delta',
where Delta=rho'-e.  All checks are made from raw orbit data; the Q=0
extension is an explicit negative control.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit_to_one(seed: int, step_cap: int) -> list[int]:
    xs = [seed]
    while xs[-1] != 1:
        if len(xs) - 1 >= step_cap:
            raise RuntimeError(f"step cap {step_cap} hit at seed {seed}")
        xs.append(step(xs[-1]))
    return xs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, required=True)
    ap.add_argument("--step-cap", type=int, required=True)
    ap.add_argument("--V-max", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    selected = [27, 703, 26623, 2**20 - 1, 908577341]
    seeds = sorted(set(range(1, args.seed_max + 1)).union(selected))

    checks = {
        "first_attainer_identity": True,
        "spacing_identity": True,
        "exchange_bracket": True,
        "next_value_depth_lock": True,
        "intermediate_anchor_cone": True,
    }
    controls = {
        "dropping_positive_clearance_guard_fails": False,
        "coefficient_3_to_2_fails": False,
        "tighten_upper_bracket_by_two_fails": False,
    }
    counts = {
        "seeds": len(seeds),
        "pd_pairs": 0,
        "positive_clearance_pd_pairs": 0,
        "zero_floor_pd_pairs": 0,
        "zero_floor_accidental_identity": 0,
        "bounded_V_pairs": 0,
    }
    joint: dict[str, int] = defaultdict(int)
    ratio_values: list[Fraction] = []
    failures: list[dict[str, object]] = []
    mutation_witnesses: dict[str, list[dict[str, object]]] = {
        "zero_floor": [],
        "coefficient": [],
        "tight_bracket": [],
    }

    for seed in seeds:
        xs = orbit_to_one(seed, args.step_cap)
        n = len(xs)
        dep = [v2(x + 1) for x in xs]
        score = [3 * dep[k] - 2 * k for k in range(n)]
        suffix = score[:]
        for k in range(n - 2, -1, -1):
            suffix[k] = max(suffix[k], suffix[k + 1])
        d3 = [suffix[k] + 2 * k for k in range(n)]
        pd = [score[k] == suffix[k] for k in range(n)]
        anchors = [
            k for k in range(n)
            if dep[k] >= 1 and (k == 0 or dep[k - 1] == 0)
        ]
        pd_anchors = [r for r in anchors if pd[r]]

        for r, rp in zip(pd_anchors, pd_anchors[1:]):
            counts["pd_pairs"] += 1
            d, dp = dep[r], dep[rp]
            e = r + d
            if e >= n:
                continue
            q = d3[e]
            Delta = rp - e
            first_attainer = q == 3 * dp - 2 * Delta
            spacing = 2 * (rp - r) == 2 * d + 3 * dp - q
            if q == 0:
                counts["zero_floor_pd_pairs"] += 1
                counts["zero_floor_accidental_identity"] += int(first_attainer)
                if not first_attainer:
                    controls["dropping_positive_clearance_guard_fails"] = True
                    if len(mutation_witnesses["zero_floor"]) < 5:
                        mutation_witnesses["zero_floor"].append(
                            {"seed": seed, "r": r, "rp": rp, "d": d,
                             "d_prime": dp, "Delta": Delta, "Q": q}
                        )
                continue

            counts["positive_clearance_pd_pairs"] += 1
            checks["first_attainer_identity"] &= first_attainer
            checks["spacing_identity"] &= spacing
            checks["next_value_depth_lock"] &= xs[rp] + 1 >= 2**dp

            # Positional cone from the left pd anchor, checked at every
            # intermediate anchor rather than inferred from pd.
            for sigma in anchors:
                if r < sigma < rp:
                    checks["intermediate_anchor_cone"] &= (
                        3 * dep[sigma] - 3 * d <= 2 * (sigma - r)
                    )

            V = (q + 4) // 5
            if V <= args.V_max:
                counts["bounded_V_pairs"] += 1
                bracket = 3 * dp - 5 * V <= 2 * Delta <= 3 * dp
                checks["exchange_bracket"] &= bracket
                ratio_values.append(Fraction(2 * Delta, 3 * dp))
                joint[f"V={V},d'={min(dp,10)}{'+' if dp>10 else ''}"] += 1
                tightened = 2 * Delta <= 3 * dp - 2
                if not tightened:
                    controls["tighten_upper_bracket_by_two_fails"] = True
                    if len(mutation_witnesses["tight_bracket"]) < 5:
                        mutation_witnesses["tight_bracket"].append(
                            {"seed": seed, "r": r, "rp": rp, "Q": q,
                             "V": V, "d_prime": dp, "Delta": Delta}
                        )

            mutated = q == 2 * dp - 2 * Delta
            if not mutated:
                controls["coefficient_3_to_2_fails"] = True
                if len(mutation_witnesses["coefficient"]) < 5:
                    mutation_witnesses["coefficient"].append(
                        {"seed": seed, "r": r, "rp": rp, "Q": q,
                         "d_prime": dp, "Delta": Delta}
                    )

            if not (
                first_attainer
                and spacing
                and xs[rp] + 1 >= 2**dp
            ) and len(failures) < 20:
                failures.append(
                    {"seed": seed, "r": r, "rp": rp, "d": d,
                     "d_prime": dp, "Delta": Delta, "Q": q}
                )

    checks["domain_nonempty"] = (
        counts["positive_clearance_pd_pairs"] > 10_000
        and counts["zero_floor_pd_pairs"] > 1_000
        and counts["bounded_V_pairs"] > 10_000
    )
    ratios = sorted(ratio_values)
    def pick(q: float) -> str | None:
        if not ratios:
            return None
        return str(ratios[min(len(ratios) - 1, int(q * (len(ratios) - 1)))])

    ok = all(checks.values()) and all(controls.values())
    out = {
        "formulation": "On positive-clearance consecutive pd anchors, "
        "Q=3d'-2Delta and spacing=d+(3d'-Q)/2, with the H2 bracket.",
        "bounds": {
            "seed_max": args.seed_max,
            "selected_large_seeds": selected,
            "step_cap": args.step_cap,
            "V_max": args.V_max,
        },
        "checks": checks,
        "mutation_controls": controls,
        "counts": counts,
        "bounded_pair_joint_counts": dict(sorted(joint.items())),
        "two_Delta_over_three_d_prime": {
            "min": str(ratios[0]) if ratios else None,
            "p25": pick(0.25),
            "median": pick(0.5),
            "p75": pick(0.75),
            "max": str(ratios[-1]) if ratios else None,
        },
        "mutation_witnesses": mutation_witnesses,
        "failures": failures,
        "all_pass": ok,
    }
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    for name, good in checks.items():
        print(f"{'PASS' if good else 'FAIL'} check {name}")
    for name, fired in controls.items():
        print(f"{'PASS' if fired else 'FAIL'} mutation {name}")
    print("COUNTS", json.dumps(counts, sort_keys=True))
    print("RATIO_STATS", json.dumps(out["two_Delta_over_three_d_prime"], sort_keys=True))
    print("JOINT_COUNTS", json.dumps(dict(sorted(joint.items())), sort_keys=True))
    print("MUTATION_WITNESSES", json.dumps(mutation_witnesses, sort_keys=True))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
