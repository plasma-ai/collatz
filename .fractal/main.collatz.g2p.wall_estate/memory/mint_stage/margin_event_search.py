#!/usr/bin/env python3
"""Deterministic exact search for genuine bumped-itinerary divergence.

The search is fenced to 61-bit, 2-mod-4 unit heads in a finite interval around
the deep/shallow boundary. It looks for branch mismatches between a base stage
and its 4^l companions, l=1,2. Finding one is not a blocking z-ladder.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

from margin_certify import N0, itinerary_rows, pow2, stage_trace


def first_mismatch(head: int, ell: int) -> dict | None:
    comp = stage_trace(head << (2 * ell), N0, False)
    base = stage_trace(head, N0, False)
    base_rows = itinerary_rows(head, len(comp["rows"]))
    for j, (xr, yr) in enumerate(zip(base_rows, comp["rows"])):
        if xr["deep"] == yr["deep"]:
            continue
        x, y = xr["state"], yr["state"]
        e = y.bit_length() - x.bit_length()
        scale = pow2(e)
        delta = y - scale * x
        margin = abs(x - 3 * (1 << (x.bit_length() - 2)))
        slack = scale * margin - abs(delta)
        assert slack <= 0
        return {
            "ell": ell,
            "epoch": j,
            "base_state": x,
            "companion_state": y,
            "bitlen_base": x.bit_length(),
            "bitlen_companion": y.bit_length(),
            "scale_exponent": e,
            "dynamic_drift": str(delta),
            "margin": margin,
            "scaled_slack": str(slack),
            "base_gap": xr["gap"],
            "companion_gap": yr["gap"],
            "base_branch": "deep" if xr["deep"] else "shallow",
            "companion_branch": "deep" if yr["deep"] else "shallow",
            "base_status": base["status"],
            "companion_status": comp["status"],
        }
    return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--radius", type=int, default=200_000)
    parser.add_argument("--bitlen", type=int, default=61)
    parser.add_argument("--min-head", type=int, default=N0)
    parser.add_argument("--all-units", action="store_true")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("margin_event_search.json"),
    )
    args = parser.parse_args()
    b = args.bitlen
    boundary = 3 * (1 << (b - 2))
    examples: dict[str, dict] = {}
    both = None
    tested = 0
    lo = -args.radius
    # By default boundary is 0 mod 4, so offsets 2 mod 4 give 2-mod-4 heads.
    stride = 1 if args.all_units else 4
    first = lo if args.all_units else lo + ((2 - lo) % 4)
    for offset in range(first, args.radius + 1, stride):
        head = boundary + offset
        if (
            head < args.min_head
            or head.bit_length() != b
            or head % 3 == 0
            or (not args.all_units and head % 4 != 2)
        ):
            continue
        tested += 1
        hits = {ell: first_mismatch(head, ell) for ell in (1, 2)}
        for ell, hit in hits.items():
            if hit is not None and str(ell) not in examples:
                examples[str(ell)] = {"head": head, "offset": offset, **hit}
        if all(hits.values()):
            both = {
                "head": head,
                "offset": offset,
                "l1": hits[1],
                "l2": hits[2],
            }
            break
    payload = {
        "scope": {
            "bitlen": b,
            "boundary": boundary,
            "offset_interval": [-args.radius, args.radius],
            "heads": (
                f"all units mod 3, at least {args.min_head}"
                if args.all_units
                else f"2 mod 4, unit mod 3, at least {args.min_head}"
            ),
            "tested_until_stop": tested,
        },
        "first_by_l": examples,
        "first_head_with_both_l_diverging": both,
        "verdict": (
            "genuine finite margin event exhibited; not a blocking z-ladder"
            if examples
            else "no event in searched finite interval"
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"tested={tested}; first_l={sorted(examples)}; both={both is not None}")
    for ell, hit in examples.items():
        print(
            f"l={ell}: head={hit['head']} offset={hit['offset']} "
            f"epoch={hit['epoch']} slack={hit['scaled_slack']} "
            f"{hit['base_branch']}->{hit['companion_branch']}"
        )
    if both:
        print(f"BOTH-L HEAD: {both['head']} offset={both['offset']}")
    print(payload["verdict"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
