#!/usr/bin/env python3
"""Exact bounded audit of the L577 reset to L305/L241 index conversion."""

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
        "last_pd_index_conversion": True,
        "consecutive_pd_times": True,
        "l305_strict_interior_identity": True,
        "clearance_transport": True,
        "reset_identity": True,
        "l241_budget": True,
        "l241_slack_is_ceiling_residue": True,
    }
    controls = {
        "adjacent_instead_of_strict_gap_fails": False,
        "anchor_gap_without_index_conversion_fails": False,
    }
    counts = {
        "seeds": len(seeds),
        "eligible_pd_reset_pairs": 0,
        "l241_saturated": 0,
        "slack_1": 0,
        "slack_2": 0,
        "slack_3": 0,
        "slack_4": 0,
    }
    failures: list[dict[str, int | str]] = []
    mutation_witnesses: list[dict[str, int | str]] = []

    for seed in seeds:
        xs = orbit_to_one(seed, args.step_cap)
        dep = [v2(x + 1) for x in xs]
        score = [3 * dep[k] - 2 * k for k in range(len(xs))]
        suffix = score[:]
        for k in range(len(suffix) - 2, -1, -1):
            suffix[k] = max(suffix[k], suffix[k + 1])
        prof = [suffix[k] + 2 * k for k in range(len(xs))]
        pd = [score[k] == suffix[k] for k in range(len(xs))]
        anchors = [
            k
            for k in range(len(xs))
            if dep[k] >= 1 and (k == 0 or dep[k - 1] == 0)
        ]
        for r, rp in zip(anchors, anchors[1:]):
            d, dp = dep[r], dep[rp]
            e = r + d
            if e >= len(xs):
                continue
            q = prof[e]
            g = rp - e
            if not (q > 0 and pd[r] and pd[rp] and q == 3 * dp - 2 * g):
                continue
            counts["eligible_pd_reset_pairs"] += 1
            a0 = (q + 4) // 5
            s = e - a0
            h = rp - s - 1
            N = rp - s
            row_checks = {
                "last_pd_index_conversion": (
                    r <= s < e
                    and dep[s] == a0
                    and pd[s]
                    and a0 <= d
                    and 5 * (a0 - 1) < q <= 5 * a0
                ),
                "consecutive_pd_times": not any(pd[k] for k in range(s + 1, rp)),
                "l305_strict_interior_identity": 3 * dp == 2 * h + prof[s + 1],
                "clearance_transport": q == prof[s + 1] + 2 * (a0 - 1),
                "reset_identity": 3 * dp == 2 * g + q,
            }
            slack = 2 * N - 3 * (dp - a0)
            row_checks["l241_budget"] = slack >= 0
            row_checks["l241_slack_is_ceiling_residue"] = (
                slack == 5 * a0 - q and 0 <= slack <= 4
            )
            for name, good in row_checks.items():
                checks[name] &= good
                if not good and len(failures) < 20:
                    failures.append(
                        {
                            "kind": name,
                            "seed": seed,
                            "r": r,
                            "rp": rp,
                            "Q": q,
                            "a0": a0,
                        }
                    )
            if slack == 0:
                counts["l241_saturated"] += 1
            else:
                counts[f"slack_{slack}"] += 1

            bad_adjacent = 3 * dp == 2 * N + prof[s + 1]
            if not bad_adjacent:
                controls["adjacent_instead_of_strict_gap_fails"] = True
                if len(mutation_witnesses) < 5:
                    mutation_witnesses.append(
                        {
                            "kind": "adjacent_gap",
                            "seed": seed,
                            "s": s,
                            "rp": rp,
                            "strict_h": h,
                            "adjacent_N": N,
                        }
                    )
            bad_anchor_gap = 3 * dp == 2 * g + prof[s + 1]
            if not bad_anchor_gap:
                controls["anchor_gap_without_index_conversion_fails"] = True

    checks["domain_nonempty"] = counts["eligible_pd_reset_pairs"] > 10_000
    ok = all(checks.values()) and all(controls.values())
    out = {
        "formulation": (
            "For a positive-clearance reset between pd anchors, "
            "s=e-ceil(Q/5) is the last pd time; L305 and L241 become "
            "the reset identity after this exact index conversion."
        ),
        "bounds": {
            "seed_max": args.seed_max,
            "selected_large_seeds": selected,
            "step_cap": args.step_cap,
        },
        "checks": checks,
        "mutation_controls": controls,
        "counts": counts,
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
    print("MUTATION_WITNESSES", json.dumps(mutation_witnesses, sort_keys=True))
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
