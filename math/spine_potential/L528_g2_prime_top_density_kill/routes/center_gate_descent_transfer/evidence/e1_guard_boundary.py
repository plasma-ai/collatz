#!/usr/bin/env python3
"""Exact Q1 hardening of the guarded one-step descent lead."""

from __future__ import annotations

import argparse
import importlib.util
import json
import random
import sys
import time
from fractions import Fraction
from pathlib import Path


def load_probe(path: Path):
    spec = importlib.util.spec_from_file_location("q1_source", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def frac(x: Fraction) -> dict[str, int]:
    return {"numerator": x.numerator, "denominator": x.denominator}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", type=Path, required=True)
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--widths", default="4,8,16,32,64")
    ap.add_argument("--random-arcs", type=int, default=32)
    ap.add_argument("--depth-budget", type=int, default=1 << 16)
    ap.add_argument("--deadline-seconds", type=int, default=600)
    args = ap.parse_args()
    if args.widths != "4,8,16,32,64":
        ap.error("registered widths are exactly 4,8,16,32,64")
    if args.random_arcs != 32:
        ap.error("registered random-arc count is exactly 32")
    if args.depth_budget != 1 << 16:
        ap.error("registered depth budget is exactly 2^16")
    if not (1 <= args.deadline_seconds <= 600):
        ap.error("deadline must lie in [1,600]")

    source = load_probe(args.source)
    pairs = source.spine_pairs()
    if len(pairs) != 7:
        raise AssertionError(f"expected seven pairs, got {len(pairs)}")
    deadline = time.monotonic() + args.deadline_seconds
    rng = random.Random(0xE1A11)

    rows_out: list[dict[str, object]] = []
    failures: list[dict[str, object]] = []
    skipped: list[dict[str, object]] = []

    def check_deadline() -> None:
        if time.monotonic() > deadline:
            raise TimeoutError("registered 600-second Q1 deadline reached")

    def run_cell(pair, sign: int, b: int, width: int, phase: str) -> None:
        check_deadline()
        laws = [source.law_cell(pair, sign, b, t) for t in range(width)]
        identities = ("D1_divides", "D1_nonzero", "D2", "D2f")
        identity_failures = {
            key: [int(row["t"]) for row in laws if not bool(row[key])]
            for key in identities
        }
        d4a_failures = [
            int(row["t"]) for row in laws if not bool(row["D4a"])
        ]
        d4b_failures = [
            int(row["t"]) for row in laws if not bool(row["D4b"])
        ]
        m1_bites = any(not bool(row["M1_survives"]) for row in laws)
        m2_bites = any(not bool(row["M2_survives"]) for row in laws)

        family_minimum = min(
            min(int(row["y"]), pair.d - int(row["y"])) for row in laws
        )
        arc_minimum = min(int(row["m_chi"]) for row in laws)
        difference = abs(
            Fraction(family_minimum, pair.d)
            - Fraction(arc_minimum, pair.dp)
        )
        base_fuzz = Fraction(1 << width, pair.d * pair.dp)
        displayed_fuzz = (3**b) * base_fuzz

        random_rows = []
        for _ in range(args.random_arcs):
            check_deadline()
            start = rng.randrange(
                0, max(4096, 16 * width, 16 * pair.dp.bit_length())
            )
            minimum = source.random_arc_minimum(
                pair, sign, b, start, width
            )
            random_difference = abs(
                Fraction(family_minimum, pair.d)
                - Fraction(minimum, pair.dp)
            )
            random_rows.append(
                {
                    "start": start,
                    "minimum": minimum,
                    "difference": frac(random_difference),
                    "inside_displayed_fuzz": random_difference
                    <= displayed_fuzz,
                }
            )
        m5_bites = any(
            not bool(row["inside_displayed_fuzz"]) for row in random_rows
        )
        cell_failures = []
        for key, offsets in identity_failures.items():
            if offsets:
                cell_failures.append({"kind": key, "offsets": offsets})
        if d4a_failures:
            cell_failures.append(
                {"kind": "D4a_forward", "offsets": d4a_failures}
            )
        if d4b_failures:
            cell_failures.append(
                {"kind": "D4b_reverse", "offsets": d4b_failures}
            )
        if difference > displayed_fuzz:
            cell_failures.append(
                {
                    "kind": "normalized_minima",
                    "difference": frac(difference),
                    "displayed_fuzz": frac(displayed_fuzz),
                }
            )
        if not m1_bites:
            cell_failures.append({"kind": "M1_no_tooth"})
        if not m2_bites:
            cell_failures.append({"kind": "M2_no_tooth"})
        if not m5_bites:
            cell_failures.append({"kind": "M5_position_empty"})
        if cell_failures:
            failures.append(
                {
                    "phase": phase,
                    "pair": [pair.previous, pair.current],
                    "sign": sign,
                    "b": b,
                    "T": width,
                    "failures": cell_failures,
                }
            )
        rows_out.append(
            {
                "phase": phase,
                "pair": [pair.previous, pair.current],
                "sign": sign,
                "b": b,
                "T": width,
                "D_previous": pair.dp,
                "D_current": pair.d,
                "guard": (1 << width) < pair.dp,
                "offset_count": len(laws),
                "D1_D2_D2f_ok": not any(identity_failures.values()),
                "D4a_forward_ok": not d4a_failures,
                "D4b_reverse_ok": not d4b_failures,
                "family_minimum": family_minimum,
                "received_arc_minimum": arc_minimum,
                "normalized_difference": frac(difference),
                "base_b0_fuzz": frac(base_fuzz),
                "displayed_3b_fuzz": frac(displayed_fuzz),
                "minima_within_fuzz": difference <= displayed_fuzz,
                "M1_bites": m1_bites,
                "M2_bites": m2_bites,
                "M5_bites": m5_bites,
                "random_arcs": random_rows,
            }
        )

    registered_widths = tuple(int(x) for x in args.widths.split(","))
    for pair in pairs:
        b_values = (0, 1) if pair.current == (149, 94) else (0,)
        for sign in (1, -1):
            for b in b_values:
                for width in registered_widths:
                    if (1 << width) < pair.dp:
                        run_cell(pair, sign, b, width, "registered")
                    else:
                        skipped.append(
                            {
                                "phase": "registered",
                                "pair": [pair.previous, pair.current],
                                "sign": sign,
                                "b": b,
                                "T": width,
                                "D_previous": pair.dp,
                                "reason": "admissibility guard",
                            }
                        )
                boundary = (pair.dp - 1).bit_length() - 1
                if not (
                    (1 << boundary) < pair.dp
                    and (1 << (boundary + 1)) >= pair.dp
                ):
                    raise AssertionError((pair.dp, boundary))
                run_cell(pair, sign, b, boundary, "guard_boundary")

    depth = source.depth_budget(args.depth_budget)
    m6_ok = bool(
        depth["registered_first_double_step_only_survivor"]
        and depth["M6_bites"]
    )
    if not m6_ok:
        failures.append({"phase": "depth_budget", "kind": "M6", "row": depth})

    outcome = "survived-probe" if not failures else "falsified-as-probed"
    result = {
        "probe": "Q1 guarded descent mint hardening",
        "domain": {
            "pairs": [
                [pair.previous, pair.current] for pair in pairs
            ],
            "registered_widths": registered_widths,
            "guard": "2^T < D_previous",
            "boundary_rule": "largest integer T with 2^T < D_previous",
            "signs": [-1, 1],
            "last_pair_b_values": [0, 1],
            "random_arcs_per_cell": args.random_arcs,
            "random_seed": hex(0xE1A11),
            "depth_budget": args.depth_budget,
        },
        "cells": rows_out,
        "skipped_registered_cells": skipped,
        "failures": failures,
        "depth_budget_result": depth,
        "registered_cell_count": sum(
            row["phase"] == "registered" for row in rows_out
        ),
        "boundary_cell_count": sum(
            row["phase"] == "guard_boundary" for row in rows_out
        ),
        "outcome": outcome,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"registered_cells={result['registered_cell_count']}")
    print(f"boundary_cells={result['boundary_cell_count']}")
    print(f"skipped_registered_cells={len(skipped)}")
    print(f"failures={len(failures)}")
    print(f"M6_ok={m6_ok}")
    print(f"outcome={outcome}")
    return 0 if outcome == "survived-probe" else 1


if __name__ == "__main__":
    raise SystemExit(main())

