#!/usr/bin/env python3
"""Bounded exact search for the LEAD 20.4-1 designed-word enemy.

The search space consists of finite gap-1 schedules
    1^d0 0 1^d1 0 ...,
with d' > d and d' <= floor((5d+2)/3).  Hence each displayed pair has
positive demand and J >= 0.  A beam search is used deliberately; the output
states exactly how many transitions were tested and never calls the search
exhaustive.

All arithmetic is integer arithmetic.  The bit-length deficit differs by less
than two from the real-log deficit in the survey wording.
"""

from __future__ import annotations

import argparse
import heapq
import json
import time
from dataclasses import dataclass
from pathlib import Path


def bitlen3(d: int) -> int:
    """ceil(d log_2 3), exactly."""
    return (3**d).bit_length()


@dataclass(frozen=True)
class State:
    # Cylinder data immediately BEFORE consuming the current block depth d.
    d: int
    n: int
    odd_mass: int
    carry: int
    depths: tuple[int, ...]
    deficit: int
    current_run: int
    max_run: int
    qualifying: tuple[tuple[int, int, int], ...]  # (anchor, O, deficit)


def consume_block(state: State) -> tuple[int, int, int]:
    """Cylinder update through 1^d 0, using the closed geometric sum."""
    p3 = 3**state.d
    c = p3 * state.carry + (1 << state.n) * (p3 - (1 << state.d))
    return state.n + state.d + 1, state.odd_mass + state.d, c


def sampled_interval(lo: int, hi: int, cap: int, center: int) -> list[int]:
    """Deterministic bounded sample, dense near the near-critical center."""
    if hi < lo:
        return []
    size = hi - lo + 1
    if size <= cap:
        return list(range(lo, hi + 1))
    pts: set[int] = {lo, hi}
    # Uniform coverage of the full admissible H1-compatible interval.
    for j in range(cap):
        pts.add(lo + (j * (size - 1)) // max(1, cap - 1))
    # Dense local coverage near ceil(d log2 3), where the reports locate the
    # least-representative mechanism.
    radius = min(24, cap // 4)
    for x in range(center - radius, center + radius + 1):
        if lo <= x <= hi:
            pts.add(x)
    # Retain exactly cap points, preferring a mixture of near-center and
    # uniformly distributed points.
    if len(pts) > cap:
        ranked = sorted(pts, key=lambda x: (abs(x - center), x))
        near = set(ranked[: cap // 2])
        remaining = sorted(pts - near)
        need = cap - len(near)
        if need:
            for j in range(need):
                near.add(remaining[(j * (len(remaining) - 1)) // max(1, need - 1)])
        pts = near
    return sorted(pts)


def state_key(s: State) -> tuple:
    # Beam objective: first seek long qualifying runs, then the largest current
    # deficit (the only available steering signal), then later odd mass.
    return (
        s.max_run,
        s.current_run,
        s.deficit,
        s.odd_mass,
        -s.d,
    )


def compact_state(s: State) -> dict:
    return {
        "depths": list(s.depths),
        "anchor": len(s.depths) - 1,
        "depth": s.d,
        "N": s.n,
        "odd_mass": s.odd_mass,
        "deficit_bits": s.deficit,
        "current_run": s.current_run,
        "max_run": s.max_run,
        "qualifying": [list(q) for q in s.qualifying],
        "div_star_gauge_bits": (3**s.odd_mass + s.carry).bit_length() - 1 - s.n,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--d0-min", type=int, required=True)
    ap.add_argument("--d0-max", type=int, required=True)
    ap.add_argument("--levels", type=int, required=True,
                    help="maximum number of transitions")
    ap.add_argument("--beam", type=int, required=True)
    ap.add_argument("--candidates-per-state", type=int, required=True)
    ap.add_argument("--max-depth", type=int, required=True)
    ap.add_argument("--deficit-bits", type=int, default=32)
    ap.add_argument("--target-run", type=int, default=8)
    ap.add_argument("--min-odd-mass", type=int, default=500)
    ap.add_argument("--max-transitions", type=int, required=True,
                    help="stop after N transitions; the retained run reached 135680")
    ap.add_argument("--json-out", type=Path, required=True)
    args = ap.parse_args()
    assert 1 <= args.d0_min <= args.d0_max
    assert args.beam > 0 and args.candidates_per_state > 0

    started = time.monotonic()
    transitions = 0
    ceiling_hit = False
    ceiling_level: int | None = None
    witness: State | None = None
    level_rows: list[dict] = []

    beam = [
        State(
            d=d0,
            n=0,
            odd_mass=0,
            carry=0,
            depths=(d0,),
            deficit=0,
            current_run=0,
            max_run=0,
            qualifying=(),
        )
        for d0 in range(args.d0_min, args.d0_max + 1)
    ]

    for level in range(1, args.levels + 1):
        next_states: list[State] = []
        for si, state in enumerate(beam):
            if transitions >= args.max_transitions:
                ceiling_hit = True
                ceiling_level = level
                break
            n2, o2, c2 = consume_block(state)
            modulus = 3**o2
            a = (c2 + (1 << n2)) % modulus
            lo = state.d + 1
            hi = min(args.max_depth, (5 * state.d + 2) // 3)
            center = bitlen3(state.d)
            candidates = sampled_interval(
                lo, hi, args.candidates_per_state, center
            )
            if not candidates:
                continue
            # One inverse for the first candidate; subsequent sampled depths
            # are evaluated independently because the sample need not be
            # contiguous.  This is still exact.
            for dp in candidates:
                if transitions >= args.max_transitions:
                    ceiling_hit = True
                    ceiling_level = level
                    break
                pin = (a * pow(pow(2, n2 + dp, modulus), -1, modulus)) % modulus
                rep = pin if pin else modulus
                deficit = modulus.bit_length() - rep.bit_length()
                qualifies = o2 >= args.min_odd_mass and deficit >= args.deficit_bits
                run = state.current_run + 1 if qualifies else 0
                max_run = max(state.max_run, run)
                quals = state.qualifying
                if qualifies:
                    quals = (quals + ((len(state.depths), o2, deficit),))[-args.target_run :]
                elif run == 0:
                    quals = ()
                child = State(
                    d=dp,
                    n=n2,
                    odd_mass=o2,
                    carry=c2,
                    depths=state.depths + (dp,),
                    deficit=deficit,
                    current_run=run,
                    max_run=max_run,
                    qualifying=quals,
                )
                transitions += 1
                if run >= args.target_run:
                    witness = child
                    next_states.append(child)
                    break
                next_states.append(child)
            if witness is not None or ceiling_hit:
                break
        if next_states:
            beam = heapq.nlargest(args.beam, next_states, key=state_key)
            row = {
                "level": level,
                "retained": len(beam),
                "transitions_cumulative": transitions,
                "best_deficit_bits": max(s.deficit for s in beam),
                "best_current_run": max(s.current_run for s in beam),
                "best_max_run": max(s.max_run for s in beam),
                "odd_mass_range": [
                    min(s.odd_mass for s in beam),
                    max(s.odd_mass for s in beam),
                ],
                "depth_range": [min(s.d for s in beam), max(s.d for s in beam)],
            }
            level_rows.append(row)
            print(json.dumps(row, sort_keys=True), flush=True)
        if witness is not None or ceiling_hit or not next_states:
            break

    best = heapq.nlargest(min(12, len(beam)), beam, key=state_key)
    elapsed = time.monotonic() - started
    result = {
        "parameters": vars(args) | {"json_out": str(args.json_out)},
        "search_kind": "bounded deterministic beam; not exhaustive",
        "bit_deficit_definition": "bitlen(3^O)-bitlen(pin representative)",
        "transitions_tested": transitions,
        "levels_completed": len(level_rows),
        "transition_ceiling_hit": ceiling_hit,
        "ceiling_level": ceiling_level,
        "elapsed_seconds": elapsed,
        "witness_found": witness is not None,
        "witness": compact_state(witness) if witness else None,
        "best_states": [compact_state(s) for s in best],
        "level_rows": level_rows,
    }
    args.json_out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(
        "FINAL "
        + json.dumps(
            {
                "transitions_tested": transitions,
                "levels_completed": len(level_rows),
                "transition_ceiling_hit": ceiling_hit,
                "ceiling_level": ceiling_level,
                "witness_found": witness is not None,
                "best_deficit_bits": max((s.deficit for s in beam), default=None),
                "best_max_run": max((s.max_run for s in beam), default=None),
                "json_out": str(args.json_out),
            },
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
