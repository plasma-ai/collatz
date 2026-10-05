#!/usr/bin/env python3
# evidence: args --blocks 160 --saturation-hops 8 --output {output}/L428_verify_results.json
"""Independent exact-arithmetic attack harness for the L428 statement repair.

The frozen author evidence expands artificial depth schedules time by time and
uses a reverse suffix-maximum recurrence.  This verifier instead keeps only
block triples (anchor, depth, gap), computes clearance by direct all-pairs
anchor comparison, and checks the advertised schedules against closed-form
score differences.

The distinction between an abstract run/gap schedule and a positive shortcut-T
orbit is explicit.  A block schedule has no integer seed or odd mantissas and
therefore does not, without a separate realizability theorem, witness an
implication failure among actual positive shortcut-T orbits.

All claim-bearing arithmetic is integer arithmetic.  Every loop is bounded by a
command-line argument.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable


@dataclass(frozen=True)
class Block:
    i: int
    r: int
    d: int
    g: int

    @property
    def e(self) -> int:
        return self.r + self.d

    @property
    def score(self) -> int:
        return 3 * self.d - 2 * self.r


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def build_blocks(
    count: int,
    depth: Callable[[int], int],
    gap: Callable[[int], int],
) -> list[Block]:
    if count < 6:
        raise ValueError("--blocks must be at least 6")
    out: list[Block] = []
    r = 0
    for i in range(1, count + 1):
        d = depth(i)
        g = gap(i)
        if d < 1 or g < 1:
            raise ValueError(("nonpositive block datum", i, d, g))
        out.append(Block(i=i, r=r, d=d, g=g))
        r += d + g
    return out


def clearance(blocks: list[Block], pos: int) -> int:
    """Direct all-later-anchor maximum, not a suffix recurrence."""
    current = blocks[pos]
    return max(
        [0]
        + [
            3 * later.d - 2 * (later.r - current.e)
            for later in blocks[pos + 1 :]
        ]
    )


def anchor_is_pd(blocks: list[Block], pos: int) -> bool:
    current = blocks[pos]
    return all(current.score >= later.score for later in blocks[pos + 1 :])


def first(store: dict[str, Any], key: str, value: Any) -> None:
    if key not in store:
        store[key] = value


def backward_separation(count: int) -> dict[str, Any]:
    blocks = build_blocks(count, lambda i: i, lambda i: 2 * i)
    failures: list[dict[str, Any]] = []
    mutations: dict[str, Any] = {}

    # Closed form: r_i = 3(i-1)i/2 and consecutive anchor-score difference
    # S_{i+1}-S_i = 3-6i < 0.  Consequently the next anchor is the largest
    # future score and Q_i=max(0,3-i).
    for pos, block in enumerate(blocks[:-1]):
        want_r = 3 * (block.i - 1) * block.i // 2
        if block.r != want_r:
            failures.append(
                {"check": "backward_anchor_closed_form", "block": asdict(block),
                 "want_r": want_r}
            )
        got_q = clearance(blocks, pos)
        want_q = max(0, 3 - block.i)
        if got_q != want_q:
            failures.append(
                {"check": "backward_clearance", "block": asdict(block),
                 "got": got_q, "want": want_q}
            )
        if not anchor_is_pd(blocks, pos):
            failures.append(
                {"check": "backward_every_anchor_pd", "block": asdict(block)}
            )
        if block.i >= 3 and got_q != 0:
            failures.append(
                {"check": "backward_depth_zero_pd_exit", "block": asdict(block),
                 "q": got_q}
            )

    mutated = build_blocks(count, lambda i: i, lambda i: 2 * i - 1)
    mutation_q = clearance(mutated, 2)  # block i=3
    if mutation_q != 0:
        mutations["backward_gap_2i_to_2i_minus_1"] = {
            "block": 3,
            "actual_mutated_clearance": mutation_q,
            "claimed_vanishing_clearance": 0,
        }

    return {
        "blocks": count,
        "first": asdict(blocks[0]),
        "last_checked": asdict(blocks[-2]),
        "closed_form": {
            "anchor": "r_i=3(i-1)i/2",
            "score_difference": "S_(i+1)-S_i=3-6i<0",
            "clearance": "Q_i=max(0,3-i)",
        },
        "mutation_failing_inputs": mutations,
        "failures": failures,
    }


def forward_separation(count: int) -> dict[str, Any]:
    def depth(i: int) -> int:
        return i if i % 2 else 1

    blocks = build_blocks(count, depth, lambda _i: 1)
    failures: list[dict[str, Any]] = []
    mutations: dict[str, Any] = {}
    deep_minima: list[tuple[int, int]] = []

    # Leave two blocks as an explicit direct-comparison tail.  For odd i the
    # next deep anchor is i+2 and its relative demand is 3i; for even i the
    # next deep anchor is i+1 and its relative demand is 3i+1.  Consecutive
    # deep absolute scores differ by -2i, so no farther anchor can dominate.
    for pos, block in enumerate(blocks[:-2]):
        deep = block.i % 2 == 1
        got_q = clearance(blocks, pos)
        want_q = 3 * block.i if deep else 3 * block.i + 1
        if got_q != want_q:
            failures.append(
                {"check": "forward_clearance", "block": asdict(block),
                 "got": got_q, "want": want_q}
            )
        got_pd = anchor_is_pd(blocks, pos)
        want_pd = deep or block.i == 1
        if got_pd != want_pd:
            failures.append(
                {"check": "forward_pd_anchor_index", "block": asdict(block),
                 "got": got_pd, "want": want_pd}
            )
        if deep and block.i >= 3:
            pd_depths = [a for a in range(1, block.d + 1) if 5 * a >= got_q]
            want_min = (got_q + 4) // 5
            if not pd_depths or min(pd_depths) != want_min:
                failures.append(
                    {"check": "forward_min_pd_depth", "block": asdict(block),
                     "q": got_q, "got": min(pd_depths) if pd_depths else None,
                     "want": want_min}
                )
            deep_minima.append((block.i, min(pd_depths)))
        if not deep and block.i >= 2 and 5 * block.d >= got_q:
            failures.append(
                {"check": "forward_shallow_not_pd", "block": asdict(block),
                 "q": got_q}
            )

    # Named mutation for the local 5a threshold.
    block3 = blocks[2]
    q3 = clearance(blocks, 2)
    if 5 * 2 >= q3 and 4 * 2 < q3:
        mutations["threshold_5a_to_4a"] = {
            "block": block3.i,
            "depth_a": 2,
            "clearance": q3,
            "true_left": 10,
            "mutated_left": 8,
        }

    # Named mutation for replacing the pd-anchor substream by all anchors.
    block2 = blocks[1]
    q2 = clearance(blocks, 1)
    if not anchor_is_pd(blocks, 1):
        mutations["pd_anchors_to_all_anchors"] = {
            "block": block2.i,
            "depth": block2.d,
            "clearance": q2,
            "five_d": 5 * block2.d,
        }

    # Named mutation for erasing the recurring depth-1 all-anchor witness.
    shallow_to_two = build_blocks(
        count, lambda i: i if i % 2 else 2, lambda _i: 1
    )
    if shallow_to_two[1].d != 1:
        mutations["shallow_depth_1_to_2"] = {
            "block": 2,
            "true_depth": blocks[1].d,
            "mutated_depth": shallow_to_two[1].d,
        }

    return {
        "blocks": count,
        "first": asdict(blocks[0]),
        "last_checked": asdict(blocks[-3]),
        "closed_form": {
            "deep_clearance": "Q_i=3i (odd i)",
            "shallow_clearance": "Q_i=3i+1 (even i)",
            "deep_score_difference": "S_(i+2)-S_i=-2i<0",
            "minimum_pd_depth": "ceil(3i/5)",
        },
        "first_deep_minima": deep_minima[:8],
        "last_deep_minimum": deep_minima[-1],
        "mutation_failing_inputs": mutations,
        "failures": failures,
    }


def first_anchor(seed: int) -> tuple[int, int]:
    if seed <= 0:
        raise ValueError("seed must be positive")
    if seed & 1:
        return 0, seed
    g = v2(seed)
    return g, seed >> g


def anchor_prefix(seed: int, hops: int) -> list[dict[str, int]]:
    r, x = first_anchor(seed)
    out: list[dict[str, int]] = []
    for _ in range(hops):
        if x % 2 != 1:
            raise AssertionError(("anchor is not odd", seed, r, x))
        d = v2(x + 1)
        m = (x + 1) >> d
        e = r + d
        x_exit = pow(3, d) * m - 1
        g = v2(x_exit)
        next_x = x_exit >> g
        if m * pow(2, d) != x + 1:
            raise AssertionError(("anchor factorization", seed, r))
        if next_x * pow(2, g) != pow(3, d) * m - 1:
            raise AssertionError(("anchor hop", seed, r))
        out.append({"r": r, "x": x, "d": d, "m": m, "e": e, "g": g})
        r = e + g
        x = next_x
    return out


def saturation_checks(hops: int) -> dict[str, Any]:
    failures: list[dict[str, Any]] = []
    mutations: dict[str, Any] = {}
    rows: list[dict[str, int]] = []
    for n in (32, 64, 128, 256):
        for delta in (1, 3, 5):
            seed = pow(2, n) - delta
            prefix = anchor_prefix(seed, hops)
            first_row = prefix[0]
            rows.append(
                {
                    "N": n,
                    "delta": delta,
                    "seed": seed,
                    "first_depth": first_row["d"],
                    "anchors_checked": len(prefix),
                }
            )
            if delta == 1 and first_row["d"] != n:
                failures.append(
                    {"check": "saturation_depth", "N": n, "delta": delta,
                     "got": first_row["d"], "want": n}
                )

    seed = pow(2, 32) - 1
    true_depth = v2(seed + 1)
    mutated_depth = v2(seed - 1)
    if true_depth != mutated_depth:
        mutations["v2_x_plus_1_to_v2_x_minus_1"] = {
            "seed": seed,
            "true_depth": true_depth,
            "mutated_depth": mutated_depth,
        }
    return {
        "rows": rows,
        "mutation_failing_inputs": mutations,
        "failures": failures,
    }


def scope_check() -> dict[str, Any]:
    # This is deliberately a data-schema check, not a claim that the schedules
    # are arithmetically unrealizable.  It records exactly what the two machine
    # witnesses do and do not contain.
    abstract_witness_fields = {"i", "r", "d", "g"}
    orbit_required_fields = {"seed", "x", "m"}
    missing = sorted(orbit_required_fields - abstract_witness_fields)
    return {
        "witness_class": "abstract_run_gap_schedule",
        "present_fields": sorted(abstract_witness_fields),
        "positive_shortcut_orbit_fields_missing": missing,
        "separation_scope": "structural schedules only",
        "mutation_failing_input": {
            "mutation": "declare_schedule_an_actual_positive_T_orbit",
            "first_backward_block": {"i": 1, "r": 0, "d": 1, "g": 2},
            "missing_required_fields": missing,
        },
        "passes": bool(missing),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--blocks", type=int, default=160)
    parser.add_argument("--saturation-hops", type=int, default=8)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.saturation_hops < 1 or args.saturation_hops > 64:
        raise ValueError("--saturation-hops must lie in [1,64]")

    backward = backward_separation(args.blocks)
    forward = forward_separation(args.blocks)
    saturation = saturation_checks(args.saturation_hops)
    scope = scope_check()
    failures = (
        backward["failures"] + forward["failures"] + saturation["failures"]
    )

    mutation_groups = {
        "backward": backward["mutation_failing_inputs"],
        "forward": forward["mutation_failing_inputs"],
        "saturation": saturation["mutation_failing_inputs"],
        "scope": scope["mutation_failing_input"],
    }
    required_mutations = (
        len(backward["mutation_failing_inputs"]) == 1
        and len(forward["mutation_failing_inputs"]) == 3
        and len(saturation["mutation_failing_inputs"]) == 1
        and scope["passes"]
    )
    ok = not failures and required_mutations

    result = {
        "bounds": {
            "blocks": args.blocks,
            "saturation_hops": args.saturation_hops,
        },
        "arithmetic": "integers only",
        "backward_separation": backward,
        "forward_separation": forward,
        "saturation": saturation,
        "scope": scope,
        "mutation_failing_inputs": mutation_groups,
        "failures": failures,
        "all_pass": ok,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")

    print(
        f"backward: blocks={args.blocks} failures={len(backward['failures'])} "
        f"Q_i=max(0,3-i)"
    )
    print(
        f"forward: blocks={args.blocks} failures={len(forward['failures'])} "
        f"Q_deep=3i Q_shallow=3i+1"
    )
    for row in saturation["rows"]:
        print(
            "saturation "
            f"N={row['N']} delta={row['delta']} "
            f"first_depth={row['first_depth']} "
            f"anchors_checked={row['anchors_checked']}"
        )
    for group, witnesses in mutation_groups.items():
        print(f"mutation_failing_input {group}: {witnesses}")
    print(
        "scope: abstract schedules confirm both structural separations; "
        "no integer seed or THEOREM-U mantissa stream is supplied"
    )
    print("PASS L428 repaired equivalence algebra; FAIL old-depth witness scope"
          if ok else f"FAIL harness defects={failures}")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
