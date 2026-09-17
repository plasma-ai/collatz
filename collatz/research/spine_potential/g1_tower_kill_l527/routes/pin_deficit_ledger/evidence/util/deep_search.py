#!/usr/bin/env python3
"""Optimized contiguous-window deepening of the 20.4-1 deficit hunt."""

from __future__ import annotations

import argparse
import heapq
import itertools
import json
import time
from pathlib import Path

from search_deficit_words import State, bitlen3, compact_state, consume_block, state_key


def merged_segments(lo: int, hi: int, cap: int, center: int) -> list[tuple[int, int]]:
    size = hi - lo + 1
    if size <= cap:
        return [(lo, hi)]
    width = max(1, cap // 3)
    raw = [
        (lo, min(hi, lo + width - 1)),
        (max(lo, center - width // 2), min(hi, center + width // 2)),
        (max(lo, hi - width + 1), hi),
    ]
    raw.sort()
    out: list[list[int]] = []
    for a, b in raw:
        if a > b:
            continue
        if not out or a > out[-1][1] + 1:
            out.append([a, b])
        else:
            out[-1][1] = max(out[-1][1], b)
    return [(a, b) for a, b in out]


def push_beam(heap, beam_size: int, serial: int, state: State) -> None:
    item = (state_key(state), serial, state)
    if len(heap) < beam_size:
        heapq.heappush(heap, item)
    elif item[0] > heap[0][0]:
        heapq.heapreplace(heap, item)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--d0-min", type=int, required=True)
    ap.add_argument("--d0-max", type=int, required=True)
    ap.add_argument("--levels", type=int, required=True)
    ap.add_argument("--beam", type=int, required=True)
    ap.add_argument("--scan-cap-per-state", type=int, required=True)
    ap.add_argument("--max-depth", type=int, required=True)
    ap.add_argument("--deficit-bits", type=int, required=True)
    ap.add_argument("--target-run", type=int, required=True)
    ap.add_argument("--min-odd-mass", type=int, required=True)
    ap.add_argument(
        "--max-transitions",
        type=int,
        required=True,
        help="stop after N transitions; the retained run reached 765952",
    )
    ap.add_argument("--json-out", type=Path, required=True)
    args = ap.parse_args()
    started = time.monotonic()

    beam = [
        State(d, 0, 0, 0, (d,), 0, 0, 0, ())
        for d in range(args.d0_min, args.d0_max + 1)
    ]
    transitions = 0
    ceiling_hit = False
    ceiling_level = None
    witness = None
    global_best: list[tuple[int, int, State]] = []
    serials = itertools.count()
    level_rows = []

    for level in range(1, args.levels + 1):
        next_heap = []
        for state in beam:
            if transitions >= args.max_transitions:
                ceiling_hit = True
                ceiling_level = level
                break
            n2, o2, c2 = consume_block(state)
            modulus = 3**o2
            a = (c2 + (1 << n2)) % modulus
            inv2 = pow(2, -1, modulus)
            lo = state.d + 1
            hi = min(args.max_depth, (5 * state.d + 2) // 3)
            center = bitlen3(state.d)
            for seg_lo, seg_hi in merged_segments(
                lo, hi, args.scan_cap_per_state, center
            ):
                pin = (a * pow(pow(2, n2 + seg_lo, modulus), -1, modulus)) % modulus
                for dp in range(seg_lo, seg_hi + 1):
                    if transitions >= args.max_transitions:
                        ceiling_hit = True
                        ceiling_level = level
                        break
                    if dp > seg_lo:
                        pin = (pin * inv2) % modulus
                    rep = pin if pin else modulus
                    deficit = modulus.bit_length() - rep.bit_length()
                    qualifies = (
                        o2 >= args.min_odd_mass
                        and deficit >= args.deficit_bits
                    )
                    run = state.current_run + 1 if qualifies else 0
                    child = State(
                        dp,
                        n2,
                        o2,
                        c2,
                        state.depths + (dp,),
                        deficit,
                        run,
                        max(state.max_run, run),
                        (
                            state.qualifying
                            + ((len(state.depths), o2, deficit),)
                        )[-args.target_run :]
                        if qualifies
                        else (),
                    )
                    transitions += 1
                    serial = next(serials)
                    push_beam(next_heap, args.beam, serial, child)
                    best_item = (deficit, serial, child)
                    if len(global_best) < 20:
                        heapq.heappush(global_best, best_item)
                    elif deficit > global_best[0][0]:
                        heapq.heapreplace(global_best, best_item)
                    if run >= args.target_run:
                        witness = child
                        break
                if ceiling_hit or witness is not None:
                    break
            if ceiling_hit or witness is not None:
                break
        beam = [item[2] for item in sorted(next_heap, reverse=True)]
        if beam:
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
        if ceiling_hit or witness is not None or not beam:
            break

    best_ever = sorted(global_best, reverse=True)
    result = {
        "parameters": vars(args) | {"json_out": str(args.json_out)},
        "search_kind": "bounded beam; exact contiguous low/near-critical/high segments",
        "transitions_tested": transitions,
        "levels_completed": len(level_rows),
        "transition_ceiling_hit": ceiling_hit,
        "ceiling_level": ceiling_level,
        "elapsed_seconds": time.monotonic() - started,
        "witness_found": witness is not None,
        "witness": compact_state(witness) if witness else None,
        "best_ever": [compact_state(x[2]) for x in best_ever[:20]],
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
                "best_deficit_bits_ever": best_ever[0][0] if best_ever else None,
                "best_max_run": max((s.max_run for s in beam), default=None),
                "json_out": str(args.json_out),
            },
            sort_keys=True,
        ),
        flush=True,
    )


if __name__ == "__main__":
    main()
