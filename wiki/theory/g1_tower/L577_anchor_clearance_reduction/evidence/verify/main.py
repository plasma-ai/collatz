#!/usr/bin/env python3
# evidence: args --seed-limit 1500 --hop-cap 20000 --max-threshold 64 --output {output}/L577_verify_results.json
"""Independent exact-arithmetic attack harness for L577.

The author's program advances the shortcut orbit one T-step at a time, truncates
at the first 1, and computes all suffix maxima by one backwards recurrence.
This program uses a structurally different route:

* it jumps from anchor to anchor with the closed batch map
  x = 2^d m - 1 -> 3^d m - 1 -> (3^d m - 1)/2^g;
* it reconstructs only the run/gap depth skeleton, not the intervening values;
* it evaluates every future maximum by direct all-pairs comparison; and
* it includes an explicit exact model of the infinite 1 <-> 2 tail.

All claim-bearing arithmetic uses Python integers.  There are no floats and no
third-party dependencies.  Every loop is bounded by command-line parameters.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Anchor:
    r: int
    x: int
    d: int
    m: int
    e: int
    g: int
    next_x: int


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def first_anchor(seed: int) -> tuple[int, int]:
    """Jump over the opening even segment in one division."""
    if seed <= 0:
        raise ValueError("seed must be positive")
    if seed & 1:
        return 0, seed
    opening = v2(seed)
    return opening, seed >> opening


def anchor_chain(seed: int, hop_cap: int, terminal_anchors: int = 3) -> list[Anchor]:
    """Generate anchors directly, with enough 1-anchors to certify the tail."""
    r, x = first_anchor(seed)
    out: list[Anchor] = []
    ones = 0
    for _ in range(hop_cap):
        if not x & 1:
            raise AssertionError(("nonodd anchor", seed, r, x))
        d = v2(x + 1)
        m = (x + 1) >> d
        e = r + d
        x_exit = pow(3, d) * m - 1
        g = v2(x_exit)
        next_x = x_exit >> g
        out.append(Anchor(r=r, x=x, d=d, m=m, e=e, g=g, next_x=next_x))
        if x == 1:
            ones += 1
            if ones >= terminal_anchors:
                return out
        r = e + g
        x = next_x
    raise RuntimeError(f"seed {seed} did not reach {terminal_anchors} terminal anchors "
                       f"within hop_cap={hop_cap}")


def first_witness(store: dict[str, Any], name: str, value: Any) -> None:
    if name not in store:
        store[name] = value


def analyze_seed(
    seed: int,
    hop_cap: int,
    max_threshold: int,
    failures: list[dict[str, Any]],
    witnesses: dict[str, Any],
    counts: dict[str, int],
) -> None:
    anchors = anchor_chain(seed, hop_cap)
    horizon = anchors[-1].r

    # Opening even segment and all even gaps have depth zero.  Fill odd runs.
    depth = [0] * (horizon + 1)
    for a in anchors:
        for off in range(a.d):
            t = a.r + off
            if t <= horizon:
                depth[t] = a.d - off

    score = [3 * depth[k] - 2 * k for k in range(horizon + 1)]

    # Definition-direct, all-pairs maxima.  The omitted infinite 1,2 tail has
    # anchor scores decreasing by 4 each cycle, so the last represented
    # 1-anchor dominates every omitted term.
    future_best: list[int] = []
    for k in range(horizon + 1):
        best = score[k]
        for j in range(k + 1, horizon + 1):
            if score[j] > best:
                best = score[j]
        future_best.append(best)
    d3 = [future_best[k] + 2 * k for k in range(horizon + 1)]
    pd = [future_best[k] == score[k] for k in range(horizon + 1)]

    anchor_by_time = {a.r: i for i, a in enumerate(anchors)}
    q: list[int] = []
    for a in anchors:
        if a.e <= horizon:
            q.append(d3[a.e])
        elif a.x == 1:
            # D3(2)=max(0, 3-2, ...) = 1 on the exact 1<->2 tail.
            q.append(1)
        else:
            failures.append({"check": "Q-domain", "seed": seed, "anchor": asdict(a)})
            q.append(-10**9)

    counts["seeds"] += 1
    counts["times"] += horizon + 1
    counts["anchors"] += len(anchors)

    # (A): pd from the definition versus later-anchor records.
    for k in range(horizon + 1):
        later_scores = [3 * a.d - 2 * a.r for a in anchors if a.r > k]
        predicted = not later_scores or score[k] >= max(later_scores)
        if predicted != pd[k]:
            failures.append(
                {"check": "A", "seed": seed, "time": k, "score": score[k],
                 "later_anchor_scores": later_scores, "pd": pd[k]}
            )
        # Mutation: make a tie insufficient.
        mutated = not later_scores or score[k] >= max(later_scores) + 1
        if mutated != pd[k]:
            first_witness(
                witnesses, "mutation_A_strict_record",
                {"seed": seed, "time": k, "score": score[k],
                 "later_max": None if not later_scores else max(later_scores)},
            )

    # (B), positional pd, (D), and local leg (E).
    for i, a in enumerate(anchors):
        later = [3 * b.d - 2 * (b.r - a.e) for b in anchors if b.r > a.e]
        if i + 1 < len(anchors):
            pred_b = max([0] + later)
            if pred_b != q[i]:
                failures.append(
                    {"check": "B", "seed": seed, "anchor_index": i,
                     "q": q[i], "prediction": pred_b}
                )
            if pred_b + 1 != q[i]:
                first_witness(
                    witnesses, "mutation_B_plus_one",
                    {"seed": seed, "anchor_index": i, "q": q[i]},
                )

        later_anchor_scores = [
            3 * b.d - 2 * b.r for b in anchors[i + 1 :]
        ]
        pos_pred = (
            not later_anchor_scores
            or 3 * a.d - 2 * a.r >= max(later_anchor_scores)
        )
        if pos_pred != pd[a.r]:
            failures.append(
                {"check": "B-positional", "seed": seed, "anchor_index": i,
                 "pd": pd[a.r], "prediction": pos_pred}
            )

        if i + 1 < len(anchors):
            b = anchors[i + 1]
            identity_left = b.m * pow(2, b.d + a.g)
            identity_right = pow(3, a.d) * a.m + (pow(2, a.g) - 1)
            d_ok = (
                a.e + a.g == b.r
                and a.next_x == b.x
                and b.d >= 1
                and identity_left == identity_right
            )
            if not d_ok:
                failures.append(
                    {"check": "D", "seed": seed, "anchor_index": i,
                     "left": identity_left, "right": identity_right,
                     "a": asdict(a), "b": asdict(b)}
                )
            mutated_right = pow(3, a.d) * a.m + (pow(2, a.g) + 1)
            if identity_left != mutated_right:
                first_witness(
                    witnesses, "mutation_D_carry_plus_one",
                    {"seed": seed, "anchor_index": i, "left": identity_left,
                     "mutated_right": mutated_right},
                )

            # Exact local run-point criterion and minimum over its whole block.
            for t in range(a.r, a.e):
                predicted_pd = 5 * depth[t] >= q[i]
                if predicted_pd != pd[t]:
                    failures.append(
                        {"check": "E-run", "seed": seed, "anchor_index": i,
                         "time": t, "depth": depth[t], "q": q[i],
                         "pd": pd[t], "prediction": predicted_pd}
                    )
                if pd[t] and 5 * depth[t] == q[i]:
                    first_witness(
                        witnesses, "boundary_5a_equals_Q",
                        {"seed": seed, "anchor_index": i, "time": t,
                         "depth": depth[t], "q": q[i]},
                    )
                mutated_pd = 5 * depth[t] > q[i]
                if mutated_pd != pd[t]:
                    first_witness(
                        witnesses, "mutation_E_strict_inequality",
                        {"seed": seed, "anchor_index": i, "time": t,
                         "depth": depth[t], "q": q[i]},
                    )

            if pd[a.r]:
                block_pd_depths = [
                    depth[t] for t in range(a.r, b.r) if pd[t]
                ]
                expected_min = 0 if q[i] == 0 else (q[i] + 4) // 5
                if not block_pd_depths or min(block_pd_depths) != expected_min:
                    failures.append(
                        {"check": "E-min", "seed": seed, "anchor_index": i,
                         "q": q[i], "expected": expected_min,
                         "observed": block_pd_depths}
                    )
                if q[i] == 0:
                    first_witness(
                        witnesses, "boundary_Q_zero",
                        {"seed": seed, "anchor_index": i, "anchor_time": a.r},
                    )
                for t in range(a.r + 1, a.e):
                    if pd[t]:
                        first_witness(
                            witnesses, "nonanchor_positive_pd",
                            {"seed": seed, "anchor_index": i, "anchor_time": a.r,
                             "time": t, "depth": depth[t], "q": q[i]},
                        )

    # (C): recursion and carry/reset exactness.
    for i in range(len(anchors) - 1):
        a = anchors[i]
        b = anchors[i + 1]
        shift = b.d + a.g
        reset = max(0, 3 * b.d - 2 * a.g)
        pred_c = max(reset, q[i + 1] - 2 * shift)
        if pred_c != q[i]:
            failures.append(
                {"check": "C", "seed": seed, "anchor_index": i,
                 "q": q[i], "prediction": pred_c, "q_next": q[i + 1],
                 "reset": reset, "shift": shift}
            )
        mutated_c = max(0, 2 * b.d - 2 * a.g, q[i + 1] - 2 * shift)
        if mutated_c != q[i]:
            first_witness(
                witnesses, "mutation_C_depth_coefficient",
                {"seed": seed, "anchor_index": i, "q": q[i],
                 "mutated_prediction": mutated_c},
            )
        if q[i] > reset:
            if q[i + 1] != q[i] + 2 * shift:
                failures.append(
                    {"check": "C-carry", "seed": seed, "anchor_index": i,
                     "q": q[i], "q_next": q[i + 1], "shift": shift}
                )
            if q[i + 1] != q[i] + 3 * shift:
                first_witness(
                    witnesses, "mutation_C_carry_rate_three",
                    {"seed": seed, "anchor_index": i, "q": q[i],
                     "q_next": q[i + 1], "shift": shift},
                )
        if q[i] == reset == q[i + 1] - 2 * shift:
            first_witness(
                witnesses, "carry_reset_tie",
                {"seed": seed, "anchor_index": i, "q": q[i],
                 "q_next": q[i + 1], "reset": reset, "shift": shift},
            )

    # Every positive-depth pd time after the first anchor belongs to a unique
    # pd-anchor block; a pd gap time can occur only at Q=0.
    for t in range(anchors[0].r, horizon):
        if not pd[t]:
            continue
        owner = max(i for i, a in enumerate(anchors) if a.r <= t)
        a = anchors[owner]
        if depth[t] > 0 and not pd[a.r]:
            failures.append(
                {"check": "E-owner-positive", "seed": seed, "time": t,
                 "owner": owner}
            )
        if depth[t] == 0 and q[owner] != 0:
            failures.append(
                {"check": "E-owner-gap", "seed": seed, "time": t,
                 "owner": owner, "q": q[owner]}
            )

    # Fixed-threshold, eventually-always equivalence on the complete
    # terminating orbit, including its infinite 1<->2 tail.  The exact local
    # bridge is Q>5V <-> minimum pd depth >V.
    threshold_cap = min(max_threshold, max(depth) + 2)
    for cut_i, cut in enumerate(anchors[:-1]):
        for bound in range(threshold_cap + 1):
            lhs = all(
                (not pd[t]) or depth[t] > bound
                for t in range(cut.r, horizon + 1)
            ) and (1 > bound)
            rhs = all(
                (not pd[a.r]) or q[j] > 5 * bound
                for j, a in enumerate(anchors[cut_i:], start=cut_i)
            ) and (1 > 5 * bound)
            if lhs != rhs:
                failures.append(
                    {"check": "E-eventually-always", "seed": seed,
                     "cut_anchor": cut_i, "bound": bound,
                     "pd_time_tail": lhs, "pd_anchor_q_tail": rhs}
                )

    # The opening fence is real: record an actual depth-zero pd time outside
    # all anchor blocks, if this seed supplies one.
    for t in range(anchors[0].r):
        if pd[t] and depth[t] == 0:
            first_witness(
                witnesses, "initial_segment_depth_zero_pd",
                {"seed": seed, "time": t, "first_anchor": anchors[0].r},
            )


def quantifier_mutation_controls() -> dict[str, Any]:
    """Pure exact controls for tending versus unbounded and index-set drift."""
    # The infinite sequence 1,2,1,3,1,4,... is represented by its formula.
    # It is unbounded, while infinitely many entries equal 1, so it does not
    # tend to infinity.  Finite witness parameters make both facts explicit.
    sample_prefix = []
    for n in range(1, 9):
        sample_prefix.extend([1, n + 1])
    return {
        "tending_vs_unbounded": {
            "sequence_rule": "b_(2n)=1, b_(2n+1)=n+2",
            "prefix": sample_prefix,
            "unbounded_witness_for_bound_8": {"index": 15, "value": 9},
            "tending_failure_for_bound_1": {
                "arbitrarily_late_even_indices_have_value": 1
            },
        },
        "pd_anchor_index_set": {
            "failing_mutation": "replace 'every late pd anchor' by "
            "'every late anchor'; a non-pd anchor is not an H1 checkpoint",
            "checked_operationally": "main sweep compares all pd times only "
            "with their owning pd-anchor blocks",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-limit", type=int, required=True)
    parser.add_argument("--hop-cap", type=int, required=True)
    parser.add_argument("--max-threshold", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.seed_limit < 1 or args.hop_cap < 3 or args.max_threshold < 0:
        raise SystemExit("invalid positive bounds")

    skeletons = [
        pow(2, n) - c
        for n in (32, 64, 128, 256)
        for c in (1, 3, 5)
    ]
    seeds = list(range(1, args.seed_limit + 1))
    for seed in skeletons:
        if seed not in seeds:
            seeds.append(seed)

    failures: list[dict[str, Any]] = []
    witnesses: dict[str, Any] = {}
    counts = {"seeds": 0, "times": 0, "anchors": 0}
    skeleton_summary = []
    for seed in seeds:
        before = dict(counts)
        analyze_seed(
            seed, args.hop_cap, args.max_threshold,
            failures, witnesses, counts,
        )
        if seed in skeletons:
            skeleton_summary.append(
                {
                    "seed": seed,
                    "times": counts["times"] - before["times"],
                    "anchors": counts["anchors"] - before["anchors"],
                }
            )

    # The saturation family itself must trip a mutation, rather than merely
    # passing the true formula.
    saturation_mutation = None
    first_skeleton = skeletons[0]
    chain = anchor_chain(first_skeleton, args.hop_cap)
    a, b = chain[0], chain[1]
    left = b.m * pow(2, b.d + a.g)
    wrong = pow(3, a.d) * a.m + (pow(2, a.g) + 1)
    if left != wrong:
        saturation_mutation = {
            "seed": first_skeleton,
            "mutation": "replace 2^g-1 by 2^g+1",
            "left": left,
            "wrong_right": wrong,
        }
    else:
        failures.append(
            {"check": "saturation-mutation-control", "seed": first_skeleton}
        )

    result = {
        "route": {
            "author": "stepwise shortcut-T simulation + reverse suffix recurrence",
            "verifier": "anchor-jump batch map + reconstructed depth skeleton + "
            "direct all-pairs maxima + exact infinite tail",
            "shared_bug_class": False,
        },
        "bounds": {
            "seed_limit": args.seed_limit,
            "hop_cap": args.hop_cap,
            "max_threshold": args.max_threshold,
        },
        "counts": counts,
        "saturation_skeletons": skeleton_summary,
        "saturation_mutation_failing_input": saturation_mutation,
        "mutation_and_boundary_witnesses": witnesses,
        "quantifier_mutation_controls": quantifier_mutation_controls(),
        "failures": failures,
        "all_pass": not failures,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")

    print("route: anchor-jump batch map; direct all-pairs future maxima")
    print(
        f"bounds: seed_limit={args.seed_limit} hop_cap={args.hop_cap} "
        f"max_threshold={args.max_threshold}"
    )
    print(
        f"work: seeds={counts['seeds']} times={counts['times']} "
        f"anchors={counts['anchors']}"
    )
    print("saturation skeletons:")
    for row in skeleton_summary:
        print(
            f"  seed={row['seed']} times={row['times']} "
            f"anchors={row['anchors']}"
        )
    print("mutation/boundary witnesses:")
    for name in sorted(witnesses):
        print(f"  {name}: {json.dumps(witnesses[name], sort_keys=True)}")
    print(
        "  saturation_mutation: "
        + json.dumps(saturation_mutation, sort_keys=True)
    )
    if failures:
        print(f"FAIL actual claim checks: {len(failures)}")
        for failure in failures[:20]:
            print("  " + json.dumps(failure, sort_keys=True))
        return 1
    print("PASS all L577 finite identities and fixed-threshold quantifier checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
