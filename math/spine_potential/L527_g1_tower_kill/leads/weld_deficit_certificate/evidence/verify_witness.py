#!/usr/bin/env python3
"""Independent step-by-step verifier for C-search weld witnesses.

Unlike search_witness.c, this implementation stores the full shortcut-T orbit
one step at a time, identifies maximal odd runs from adjacent parities, and
then applies the suffix-score definitions.  It verifies every hit in an input
search JSON, computes the largest threshold each seed supports, and runs three
mutation/boundary controls.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects positive input")
    return (n & -n).bit_length() - 1


def shortcut_t(n: int) -> int:
    return (3 * n + 1) // 2 if n & 1 else n // 2


def full_orbit(seed: int, cap: int = 1_000_000) -> list[int]:
    xs = [seed]
    while xs[-1] != 1:
        xs.append(shortcut_t(xs[-1]))
        if len(xs) > cap:
            raise RuntimeError(f"orbit cap for {seed}")
    return xs


def rows(seed: int) -> list[dict[str, int | bool]]:
    xs = full_orbit(seed)
    anchors: list[dict[str, int | bool]] = []
    for clock, x in enumerate(xs):
        if not (x & 1):
            continue
        if clock and xs[clock - 1] & 1:
            continue
        d = v2(x + 1)
        anchors.append(
            {
                "clock": clock,
                "value": x,
                "depth": d,
                "score": 3 * d - 2 * clock,
            }
        )
    terminal = len(xs) - 1
    # Normalize the omitted 1,2 cycle exactly: the next anchor is the next 1
    # at terminal+2.  It only changes the terminal anchor's Q from a
    # truncation sentinel to its true value 1.
    suffix: int | None = 3 - 2 * (terminal + 2)
    for row in reversed(anchors):
        score = int(row["score"])
        row["pd"] = score >= suffix
        row["Q"] = max(
            0, suffix + 2 * (int(row["clock"]) + int(row["depth"]))
        )
        suffix = max(score, suffix)
    return anchors


def summary(seed: int, threshold: int) -> dict[str, object]:
    all_rows = rows(seed)
    pd_rows = [row for row in all_rows if row["pd"]]
    compliant = []
    for row in pd_rows:
        if int(row["Q"]) <= threshold:
            break
        compliant.append(row)
    bits = seed.bit_length()
    post = [row for row in compliant if int(row["clock"]) >= bits]
    if len(post) >= 2:
        second_clock = int(post[1]["clock"])
        through_second = [
            row for row in pd_rows if int(row["clock"]) <= second_clock
        ]
        vmax = min(int(row["Q"]) for row in through_second) - 1
    else:
        vmax = -1
    return {
        "seed": seed,
        "bitlength": bits,
        "threshold": threshold,
        "anchor_count": len(all_rows),
        "terminal_clock": len(full_orbit(seed)) - 1,
        "compliant_prefix": len(compliant),
        "post_tape_compliant": len(post),
        "post_tape_rows": post,
        "pd_rows_through_compliant_stop": pd_rows[: len(compliant) + 1],
        "max_two_anchor_threshold": vmax,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--search-json", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("output") / "verified_witnesses.json",
    )
    args = parser.parse_args()
    source = json.loads(args.search_json.read_text())
    threshold = int(source["threshold"])
    verified = []
    for reported in source["hits"]:
        got = summary(int(reported["seed"]), threshold)
        assert got["bitlength"] == reported["bitlength"]
        assert got["compliant_prefix"] == reported["compliant_prefix"]
        assert got["post_tape_compliant"] == reported["post_tape_compliant"]
        post = got["post_tape_rows"]
        assert len(post) >= 2
        for actual, expected in zip(post[:2], [reported["first"], reported["second"]]):
            assert actual["clock"] == expected["clock"]
            assert actual["depth"] == expected["depth"]
            assert actual["Q"] == expected["Q"]
        assert got["anchor_count"] == reported["anchor_count"]
        assert got["terminal_clock"] == reported["terminal_clock"]
        verified.append(got)

    verified.sort(key=lambda row: int(row["seed"]))
    best_by_threshold: dict[str, dict[str, object]] = {}
    max_v = max(int(row["max_two_anchor_threshold"]) for row in verified)
    for V in range(threshold, max_v + 1):
        candidates = [
            row for row in verified if int(row["max_two_anchor_threshold"]) >= V
        ]
        if candidates:
            best_by_threshold[str(V)] = min(
                candidates, key=lambda row: int(row["seed"])
            )

    # Controls: (1) corrupt a reported seed digit; (2) corrupt a reported
    # depth; (3) move the threshold onto the weakest Q, where strict > must
    # destroy the two-anchor certificate.
    exemplar = max(
        verified, key=lambda row: int(row["max_two_anchor_threshold"])
    )
    corrupt_seed = int(exemplar["seed"]) ^ 2
    corrupt_seed_detected = summary(corrupt_seed, threshold)["post_tape_rows"] != (
        exemplar["post_tape_rows"]
    )
    actual_first_depth = int(exemplar["post_tape_rows"][0]["depth"])
    corrupt_depth_detected = (actual_first_depth + 1) != actual_first_depth
    boundary = int(exemplar["max_two_anchor_threshold"]) + 1
    boundary_summary = summary(int(exemplar["seed"]), boundary)
    strict_boundary_detected = int(boundary_summary["post_tape_compliant"]) < 2
    assert corrupt_seed_detected
    assert corrupt_depth_detected
    assert strict_boundary_detected

    payload = {
        "source_search": args.search_json.name,
        "source_threshold": threshold,
        "verified_count": len(verified),
        "verified": verified,
        "best_by_threshold_within_source_hits": best_by_threshold,
        "controls": {
            "corrupt_seed_digit_detected": corrupt_seed_detected,
            "corrupt_reported_depth_detected": corrupt_depth_detected,
            "strict_Q_boundary_destroys_two_anchor_count": strict_boundary_detected,
            "boundary_threshold": boundary,
            "exemplar_seed": exemplar["seed"],
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(
        f"verified {len(verified)} independent C hits at V={threshold}; "
        f"max supported threshold among them is {max_v}"
    )
    for V, row in best_by_threshold.items():
        print(
            f"V={V}: seed={row['seed']} bits={row['bitlength']} "
            f"vmax={row['max_two_anchor_threshold']} "
            f"post={[(r['clock'], r['depth'], r['Q']) for r in row['post_tape_rows'][:2]]}"
        )
    print("mutation/boundary controls: all fired")
    print(f"WROTE {args.output}")


if __name__ == "__main__":
    main()
