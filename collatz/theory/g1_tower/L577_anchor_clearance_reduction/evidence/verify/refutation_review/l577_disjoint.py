#!/usr/bin/env python3
# Provenance: copied whole from
# .fractal/<the reviewer's node>/harness/l577_disjoint.py as it stood on
# 2026-07-30T11:32:19Z (a runtime record no longer in the tree), the
# reviewer's structurally disjoint L577 leg on the subject as of
# 2026-07-30T09:20:52Z; unchanged apart from this block.
# Rerun from the repository root with the recorded flags:
#   python3 collatz/theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/refutation_review/l577_disjoint.py \
#     --seed-limit 500 --hop-cap 20000 --abstract-depth-cap 4 \
#     --abstract-gap-cap 3 --abstract-length 4 --output <path>/results.json
# Green prints `work: seeds=512 times=31835 anchors=8760 abstract_ledgers=6912`
# and ends `PASS L577 disjoint envelope, hop, boundary, and recurrence checks`
# with exit code 0.
"""Structurally disjoint exact-arithmetic attack leg for pinned L577.

The author's primary evidence advances every shortcut-T step and obtains its
future maxima by a reverse suffix recurrence.  This leg has two independent
primitives:

1. it exhaustively enumerates *abstract* finite anchor ledgers (depth/gap
   words), computes every clearance from its defining all-later-anchor
   envelope, and compares that envelope with the one-block max-plus recursion;
2. on actual seeds it jumps whole odd runs and even gaps in one algebraic
   anchor hop, reconstructs the depth skeleton only, and computes every D3
   maximum by a direct quadratic scan of the definition.

Thus no shortcut-step transition loop and no reverse suffix recurrence is
shared with the author's route.  All arithmetic is Python integer arithmetic.
The bounded terminating-orbit checks are evidence only; clauses (E) and (F)'s
universal/asymptotic content remains proof-borne.
"""

from __future__ import annotations

import argparse
import itertools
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
        raise ValueError("v2 requires a positive integer")
    return (n & -n).bit_length() - 1


def first_anchor(seed: int) -> tuple[int, int]:
    if seed <= 0:
        raise ValueError("seed must be positive")
    if seed & 1:
        return 0, seed
    opening = v2(seed)
    return opening, seed >> opening


def anchor_jump_chain(
    seed: int, hop_cap: int, terminal_one_anchors: int = 4
) -> list[Anchor]:
    """Generate a chain without advancing individual shortcut-T steps."""
    r, x = first_anchor(seed)
    anchors: list[Anchor] = []
    terminal_count = 0
    for _ in range(hop_cap):
        if x % 2 != 1:
            raise AssertionError(("anchor is not odd", seed, r, x))
        d = v2(x + 1)
        m = (x + 1) // (1 << d)
        e = r + d
        x_exit = pow(3, d) * m - 1
        g = v2(x_exit)
        next_x = x_exit // (1 << g)
        anchors.append(Anchor(r, x, d, m, e, g, next_x))
        if x == 1:
            terminal_count += 1
            if terminal_count == terminal_one_anchors:
                return anchors
        r = e + g
        x = next_x
    raise RuntimeError(
        f"seed {seed} failed to reach {terminal_one_anchors} terminal "
        f"1-anchors within hop_cap={hop_cap}"
    )


def put_first(store: dict[str, Any], key: str, value: dict[str, Any]) -> None:
    if key not in store:
        store[key] = value


def abstract_envelope_sweep(
    depth_cap: int, gap_cap: int, length: int
) -> tuple[int, list[dict[str, Any]], dict[str, Any]]:
    """Exhaust finite anchor ledgers, without asking that they be realizable."""
    ledgers = 0
    failures: list[dict[str, Any]] = []
    controls: dict[str, Any] = {}
    for depths in itertools.product(range(1, depth_cap + 1), repeat=length):
        for gaps in itertools.product(range(1, gap_cap + 1), repeat=length - 1):
            ledgers += 1
            positions = [0]
            for i, gap in enumerate(gaps):
                positions.append(positions[-1] + depths[i] + gap)
            exits = [r + d for r, d in zip(positions, depths)]
            scores = [3 * d - 2 * r for r, d in zip(positions, depths)]
            q = [
                max(
                    [0]
                    + [
                        3 * depths[j] - 2 * (positions[j] - exits[i])
                        for j in range(i + 1, length)
                    ]
                )
                for i in range(length)
            ]

            # Positional pd is the suffix-record condition on anchor scores.
            pd = [
                all(scores[i] >= scores[j] for j in range(i + 1, length))
                for i in range(length)
            ]
            maximum = max(scores)
            first_max = scores.index(maximum)
            if not pd[first_max]:
                failures.append(
                    {
                        "check": "abstract-F-finite-extremal",
                        "depths": depths,
                        "gaps": gaps,
                        "first_max": first_max,
                    }
                )

            for i in range(length - 1):
                shift = depths[i + 1] + gaps[i]
                reset = max(0, 3 * depths[i + 1] - 2 * gaps[i])
                carry = q[i + 1] - 2 * shift
                predicted = max(reset, carry)
                if q[i] != predicted:
                    failures.append(
                        {
                            "check": "abstract-C",
                            "depths": depths,
                            "gaps": gaps,
                            "i": i,
                            "q": q[i],
                            "prediction": predicted,
                        }
                    )
                mutated = max(
                    0,
                    2 * depths[i + 1] - 2 * gaps[i],
                    carry,
                )
                if mutated != q[i]:
                    put_first(
                        controls,
                        "C_depth_coefficient_2",
                        {
                            "depths": depths,
                            "gaps": gaps,
                            "i": i,
                            "true_q": q[i],
                            "mutated_q": mutated,
                        },
                    )
                if reset == carry == q[i]:
                    put_first(
                        controls,
                        "C_reset_carry_tie_abstract",
                        {
                            "depths": depths,
                            "gaps": gaps,
                            "i": i,
                            "q": q[i],
                        },
                    )
    return ledgers, failures, controls


def analyze_seed(
    seed: int,
    hop_cap: int,
    failures: list[dict[str, Any]],
    controls: dict[str, Any],
) -> dict[str, int]:
    anchors = anchor_jump_chain(seed, hop_cap)
    horizon = anchors[-1].r
    depth = [0] * (horizon + 1)
    for anchor in anchors:
        for offset in range(anchor.d):
            time = anchor.r + offset
            if time <= horizon:
                depth[time] = anchor.d - offset
    score = [3 * depth[k] - 2 * k for k in range(horizon + 1)]

    # Definition-direct maxima: deliberately quadratic, no suffix recurrence.
    future_best = [max(score[k:]) for k in range(horizon + 1)]
    d3 = [future_best[k] + 2 * k for k in range(horizon + 1)]
    pd = [future_best[k] == score[k] for k in range(horizon + 1)]
    q = [d3[a.e] for a in anchors if a.e <= horizon]

    # The omitted 1,2 tail has 1-anchor scores decreasing by four every cycle,
    # so the represented last 1-anchor dominates it exactly.
    if anchors[-1].x != 1:
        failures.append({"check": "tail-model", "seed": seed})

    for k in range(horizon + 1):
        later_anchor_scores = [
            3 * a.d - 2 * a.r for a in anchors if a.r > k
        ]
        predicted = (
            not later_anchor_scores or score[k] >= max(later_anchor_scores)
        )
        if predicted != pd[k]:
            failures.append(
                {
                    "check": "A",
                    "seed": seed,
                    "time": k,
                    "pd": pd[k],
                    "prediction": predicted,
                }
            )
        strict = (
            not later_anchor_scores
            or score[k] > max(later_anchor_scores)
        )
        if strict != pd[k]:
            put_first(
                controls,
                "A_strict_instead_of_weak",
                {
                    "seed": seed,
                    "time": k,
                    "score": score[k],
                    "later_max": max(later_anchor_scores),
                },
            )

    for i in range(len(q) - 1):
        a = anchors[i]
        b = anchors[i + 1]
        later = [
            3 * c.d - 2 * (c.r - a.e)
            for c in anchors
            if c.r > a.e
        ]
        pred_b = max([0] + later)
        if pred_b != q[i]:
            failures.append(
                {
                    "check": "B",
                    "seed": seed,
                    "anchor_time": a.r,
                    "q": q[i],
                    "prediction": pred_b,
                }
            )

        left = b.m * pow(2, b.d + a.g)
        right = pow(3, a.d) * a.m + (pow(2, a.g) - 1)
        if (
            a.e + a.g != b.r
            or a.next_x != b.x
            or b.d < 1
            or left != right
        ):
            failures.append(
                {
                    "check": "D",
                    "seed": seed,
                    "anchor_time": a.r,
                    "left": left,
                    "right": right,
                    "source": asdict(a),
                    "target": asdict(b),
                }
            )
        wrong_right = pow(3, a.d) * a.m + (pow(2, a.g) + 1)
        if left != wrong_right and seed == (1 << 32) - 1:
            put_first(
                controls,
                "D_Mersenne_carry_sign",
                {
                    "seed": seed,
                    "anchor_time": a.r,
                    "left": left,
                    "mutated_right": wrong_right,
                },
            )

        shift = b.d + a.g
        reset = max(0, 3 * b.d - 2 * a.g)
        carry = q[i + 1] - 2 * shift
        pred_c = max(reset, carry)
        if pred_c != q[i]:
            failures.append(
                {
                    "check": "C",
                    "seed": seed,
                    "anchor_time": a.r,
                    "q": q[i],
                    "prediction": pred_c,
                }
            )
        if q[i] == reset == carry:
            put_first(
                controls,
                "C_reset_carry_tie_orbit",
                {
                    "seed": seed,
                    "anchor_time": a.r,
                    "q": q[i],
                    "q_next": q[i + 1],
                    "reset": reset,
                    "carry": carry,
                },
            )

        for time in range(a.r, a.e):
            predicted_pd = 5 * depth[time] >= q[i]
            if predicted_pd != pd[time]:
                failures.append(
                    {
                        "check": "E-run",
                        "seed": seed,
                        "anchor_time": a.r,
                        "time": time,
                        "depth": depth[time],
                        "q": q[i],
                    }
                )
            if 5 * depth[time] == q[i] and predicted_pd:
                put_first(
                    controls,
                    "E_weak_boundary",
                    {
                        "seed": seed,
                        "anchor_time": a.r,
                        "time": time,
                        "depth": depth[time],
                        "q": q[i],
                    },
                )

        if pd[a.r]:
            block_depths = [
                depth[t] for t in range(a.r, b.r) if pd[t]
            ]
            expected = 0 if q[i] == 0 else (q[i] + 4) // 5
            if not block_depths or min(block_depths) != expected:
                failures.append(
                    {
                        "check": "E-min",
                        "seed": seed,
                        "anchor_time": a.r,
                        "q": q[i],
                        "expected": expected,
                        "observed": block_depths,
                    }
                )

    # Clause (F)'s exact periodic-tail bookkeeping, checked up to the
    # penultimate represented terminal anchor so a later witness is present.
    f_horizon = anchors[-2].r
    pd_anchor_times = [a.r for a in anchors if pd[a.r]]
    for k in range(f_horizon + 1):
        witness = next((r for r in pd_anchor_times if r >= k), None)
        if witness is None:
            failures.append({"check": "F", "seed": seed, "time": k})
    deep_witnesses = [
        a.r for a in anchors if pd[a.r] and a.d >= 2
    ]
    for k in range(f_horizon + 1):
        if next((r for r in deep_witnesses if r >= k), None) is None:
            put_first(
                controls,
                "F_depth_at_least_2_mutation",
                {"seed": seed, "time": k},
            )
            break

    return {"times": horizon + 1, "anchors": len(anchors)}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-limit", type=int, required=True)
    parser.add_argument("--hop-cap", type=int, required=True)
    parser.add_argument("--abstract-depth-cap", type=int, required=True)
    parser.add_argument("--abstract-gap-cap", type=int, required=True)
    parser.add_argument("--abstract-length", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if (
        args.seed_limit < 27
        or args.hop_cap < 4
        or args.abstract_depth_cap < 1
        or args.abstract_gap_cap < 1
        or args.abstract_length < 3
    ):
        raise SystemExit("bounds are too small for the registered controls")

    abstract_count, abstract_failures, controls = abstract_envelope_sweep(
        args.abstract_depth_cap,
        args.abstract_gap_cap,
        args.abstract_length,
    )
    failures = list(abstract_failures)

    skeletons = [
        pow(2, n) - c
        for n in (32, 64, 128, 256)
        for c in (1, 3, 5)
    ]
    seeds = list(range(1, args.seed_limit + 1))
    for skeleton in skeletons:
        if skeleton not in seeds:
            seeds.append(skeleton)
    counts = {"seeds": 0, "times": 0, "anchors": 0}
    saturation_rows = []
    for seed in seeds:
        row = analyze_seed(seed, args.hop_cap, failures, controls)
        counts["seeds"] += 1
        counts["times"] += row["times"]
        counts["anchors"] += row["anchors"]
        if seed in skeletons:
            saturation_rows.append({"seed": seed, **row})

    required_controls = {
        "A_strict_instead_of_weak",
        "C_depth_coefficient_2",
        "C_reset_carry_tie_abstract",
        "C_reset_carry_tie_orbit",
        "D_Mersenne_carry_sign",
        "E_weak_boundary",
        "F_depth_at_least_2_mutation",
    }
    missing_controls = sorted(required_controls - controls.keys())
    if missing_controls:
        failures.append(
            {"check": "missing-mutation-controls", "missing": missing_controls}
        )

    # The pinned statement gives a precise tie witness; make that exact row a
    # hard check rather than accepting any unrelated tie.
    tie = controls.get("C_reset_carry_tie_orbit", {})
    if not (
        tie.get("seed") == 27
        and tie.get("anchor_time") == 18
        and tie.get("q") == 1
        and tie.get("q_next") == 5
        and tie.get("reset") == 1
        and tie.get("carry") == 1
    ):
        failures.append({"check": "seed-27-tie", "observed": tie})

    result = {
        "route": {
            "author": "shortcut-T step loop plus reverse suffix maxima",
            "verifier": (
                "abstract anchor-ledger envelope enumeration plus algebraic "
                "anchor jumps and direct quadratic definition maxima"
            ),
            "shared_bug_class": False,
        },
        "bounds": {
            "seed_limit": args.seed_limit,
            "hop_cap": args.hop_cap,
            "abstract_depth_cap": args.abstract_depth_cap,
            "abstract_gap_cap": args.abstract_gap_cap,
            "abstract_length": args.abstract_length,
        },
        "counts": {**counts, "abstract_ledgers": abstract_count},
        "saturation_skeletons": saturation_rows,
        "mutation_and_boundary_witnesses": controls,
        "failures": failures,
        "all_pass": not failures,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")

    print(
        "route: abstract anchor-ledger envelopes + algebraic anchor jumps + "
        "direct definition maxima"
    )
    print(
        "bounds: "
        f"seed_limit={args.seed_limit} hop_cap={args.hop_cap} "
        f"abstract_depth_cap={args.abstract_depth_cap} "
        f"abstract_gap_cap={args.abstract_gap_cap} "
        f"abstract_length={args.abstract_length}"
    )
    print(
        "work: "
        f"seeds={counts['seeds']} times={counts['times']} "
        f"anchors={counts['anchors']} abstract_ledgers={abstract_count}"
    )
    print("saturation skeletons:")
    for row in saturation_rows:
        print(
            f"  seed={row['seed']} times={row['times']} "
            f"anchors={row['anchors']}"
        )
    print("mutation/boundary witnesses:")
    for name in sorted(controls):
        print(f"  {name}: {json.dumps(controls[name], sort_keys=True)}")
    if failures:
        print(f"FAIL L577 disjoint leg: {len(failures)} failure(s)")
        for failure in failures[:20]:
            print("  " + json.dumps(failure, sort_keys=True))
        return 1
    print("PASS L577 disjoint envelope, hop, boundary, and recurrence checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
