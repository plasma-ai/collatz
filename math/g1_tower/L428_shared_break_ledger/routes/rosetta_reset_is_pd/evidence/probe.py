#!/usr/bin/env python3
"""Exact bounded probe of the Rosetta reset/pd biconditional.

Formulation under test (tier-0 lead): for consecutive anchors r -> r' with
positive clearance Q_r,

    Q_r = 3 d' - 2 g    iff    r' is present-dominated (pd).

Here Q, pd, and the closed-form maxima are independently recomputed from the
raw shortcut orbit.  The Q=0 guard is explicitly tested as load-bearing.
"""

from __future__ import annotations

import argparse
import json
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
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    selected = [27, 703, 26623, 2**20 - 1, 908577341]
    seeds = sorted(set(range(1, args.seed_max + 1)).union(selected))

    checks = {
        "closed_clearance_form": True,
        "one_block_recursion": True,
        "rosetta_biconditional_Q_positive": True,
        "positional_proof_translation": True,
    }
    controls = {
        "declaring_nonpd_next_anchor_reset_fails": False,
        "dropping_Q_positive_guard_fails": False,
        "coefficient_3_to_2_fails": False,
    }
    counts = {
        "seeds": len(seeds),
        "times": 0,
        "anchors": 0,
        "hops": 0,
        "positive_clearance_hops": 0,
        "zero_floor_hops": 0,
        "reset_branch": 0,
        "carry_branch": 0,
        "branch_ties": 0,
    }
    witnesses: dict[str, list[dict[str, object]]] = {
        "base_failures": [],
        "nonpd_mutation": [],
        "zero_floor_mutation": [],
        "coefficient_mutation": [],
    }

    for seed in seeds:
        xs = orbit_to_one(seed, args.step_cap)
        n = len(xs)
        counts["times"] += n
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
        counts["anchors"] += len(anchors)

        for idx, (r, rp) in enumerate(zip(anchors, anchors[1:])):
            d, dp = dep[r], dep[rp]
            e = r + d
            if e >= n:
                continue
            g = rp - e
            if g < 1:
                checks["closed_clearance_form"] = False
                continue
            q = d3[e]
            later_terms = [
                3 * dep[rho] - 2 * (rho - e) for rho in anchors[idx + 1 :]
            ]
            closed = max([0] + later_terms)
            if q != closed:
                checks["closed_clearance_form"] = False
                witnesses["base_failures"].append(
                    {"seed": seed, "r": r, "kind": "closed", "Q": q,
                     "closed": closed}
                )
            counts["hops"] += 1

            ep = rp + dp
            if ep < n:
                qp = d3[ep]
                predicted = max(0, 3 * dp - 2 * g, qp - 2 * (dp + g))
                if q != predicted:
                    checks["one_block_recursion"] = False
                    witnesses["base_failures"].append(
                        {"seed": seed, "r": r, "kind": "recursion",
                         "Q": q, "predicted": predicted}
                    )

            raw_reset = q == 3 * dp - 2 * g
            floored_reset = q == max(0, 3 * dp - 2 * g)
            if raw_reset:
                counts["reset_branch"] += 1
            else:
                counts["carry_branch"] += 1
            if ep < n and raw_reset and q == d3[ep] - 2 * (dp + g):
                counts["branch_ties"] += 1

            # Translate positionality directly, separately from the max value.
            later_after_rp = anchors[idx + 2 :]
            positional = all(
                3 * dep[rho] - 3 * dp <= 2 * (rho - rp)
                for rho in later_after_rp
            )
            if positional != pd[rp]:
                checks["positional_proof_translation"] = False

            if q > 0:
                counts["positive_clearance_hops"] += 1
                if raw_reset != pd[rp]:
                    checks["rosetta_biconditional_Q_positive"] = False
                    witnesses["base_failures"].append(
                        {"seed": seed, "r": r, "rp": rp, "Q": q,
                         "d_prime": dp, "g": g, "reset": raw_reset,
                         "next_pd": pd[rp]}
                    )
                if not pd[rp] and not raw_reset:
                    controls["declaring_nonpd_next_anchor_reset_fails"] = True
                    if len(witnesses["nonpd_mutation"]) < 5:
                        witnesses["nonpd_mutation"].append(
                            {"seed": seed, "r": r, "rp": rp, "Q": q,
                             "d_prime": dp, "g": g}
                        )
                mutated = q == 2 * dp - 2 * g
                if mutated != pd[rp]:
                    controls["coefficient_3_to_2_fails"] = True
                    if len(witnesses["coefficient_mutation"]) < 5:
                        witnesses["coefficient_mutation"].append(
                            {"seed": seed, "r": r, "rp": rp, "Q": q,
                             "d_prime": dp, "g": g}
                        )
            else:
                counts["zero_floor_hops"] += 1
                if floored_reset != pd[rp]:
                    controls["dropping_Q_positive_guard_fails"] = True
                    if len(witnesses["zero_floor_mutation"]) < 5:
                        witnesses["zero_floor_mutation"].append(
                            {"seed": seed, "r": r, "rp": rp, "Q": q,
                             "floored_reset": floored_reset,
                             "next_pd": pd[rp], "d_prime": dp, "g": g}
                        )

    checks["domain_nonempty"] = (
        counts["positive_clearance_hops"] > 10_000
        and counts["zero_floor_hops"] > 1_000
    )
    ok = all(checks.values()) and all(controls.values())
    out = {
        "formulation": "For consecutive anchors r->r' with Q_r>0, "
        "Q_r=3d'-2g iff r' is pd; Q=0 is excluded.",
        "bounds": {
            "seed_max": args.seed_max,
            "selected_large_seeds": selected,
            "step_cap": args.step_cap,
        },
        "checks": checks,
        "mutation_controls": controls,
        "counts": counts,
        "witnesses": witnesses,
        "all_pass": ok,
    }
    args.output.write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")
    for name, good in checks.items():
        print(f"{'PASS' if good else 'FAIL'} check {name}")
    for name, fired in controls.items():
        print(f"{'PASS' if fired else 'FAIL'} mutation {name}")
    print("COUNTS", json.dumps(counts, sort_keys=True))
    print("MUTATION_WITNESSES", json.dumps(witnesses, sort_keys=True))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
