#!/usr/bin/env python3
"""Does the bound m >= 6*b(P) survive at the reachability-restricted grade?

The profile analysis shows the type-forcing step collapses under an orbit
restriction, but a collapsed *local* constraint is not yet a compiler.  This
leg asks the operational question directly:

    is there a program P with b(P) > Q that nevertheless admits a step-exact
    offset GCF of modulus 6Q correct on its REACHABLE set?

The reachable set is taken the way universality actually uses it: the machine
is run from start state 0 on every input x0 in [0, INPUT_MAX] with y0 = 0, and
R is the union of those orbits (closed under step by construction), truncated
at a declared counter cap and step cap.  Truncation is recorded per program; a
truncated program is reported separately and never counted as a witness,
because a compiler that fits a truncated prefix need not fit the whole orbit.

Grid (declared before running):
    q in {2, 3} states, all 1 + 2q + 2q^2 descriptors per state,
    Q = 1 (m = 6) and Q = 2 (m = 12), C = 20,
    labels ell_0 = 0 and the rest over [-6Q, 6Q],
    inputs x0 in 0..INPUT_MAX, counter cap CAP, step cap STEPS.

A witness is a program with b(P) > Q that is compatible on R.  Its existence
would show the bound is a strict artifact of all-configuration correctness.

Usage: python3 grade_census.py [OUTPUT_JSON]
"""

from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path

C = 20
INPUT_MAX = 4
CAP = 10        # counters above this abandon the orbit as truncated
STEPS = 400     # steps above this abandon the orbit as truncated


def descriptors(q: int) -> tuple[tuple, ...]:
    out: list[tuple] = [("H",)]
    for counter in (0, 1):
        out.extend(("I", counter, target) for target in range(q))
    for counter in (0, 1):
        out.extend(
            ("D", counter, nz, zero) for nz in range(q) for zero in range(q)
        )
    return tuple(out)


def machine_step(program, state, x, y):
    desc = program[state]
    if desc[0] == "H":
        return state, x, y
    if desc[0] == "I":
        _, counter, target = desc
        return target, x + (counter == 0), y + (counter == 1)
    _, counter, nz, zero = desc
    value = x if counter == 0 else y
    if value == 0:
        return zero, x, y
    return nz, x - (counter == 0), y - (counter == 1)


def bisimulation_blocks(program):
    def kind(desc):
        return desc[0] if desc[0] == "H" else f"{desc[0]}{desc[1]}"

    code: dict = {}
    blocks = tuple(code.setdefault(kind(d), len(code)) for d in program)
    while True:
        signatures = []
        for desc in program:
            if desc[0] == "H":
                signatures.append(("H",))
            elif desc[0] == "I":
                signatures.append(("I", desc[1], blocks[desc[2]]))
            else:
                signatures.append(("D", desc[1], blocks[desc[2]], blocks[desc[3]]))
        code = {}
        new = tuple(code.setdefault(sig, len(code)) for sig in signatures)
        if new == blocks:
            return blocks
        blocks = new


def reachable(program):
    """Union of the orbits from (0, x0, 0) for x0 in 0..INPUT_MAX.

    Returns (configs, truncated).  `configs` is closed under step except where
    truncation cut it off, which `truncated` records.
    """
    seen: set[tuple[int, int, int]] = set()
    truncated = False
    for x0 in range(INPUT_MAX + 1):
        state, x, y = 0, x0, 0
        for _ in range(STEPS):
            if (state, x, y) in seen:
                break
            seen.add((state, x, y))
            state, x, y = machine_step(program, state, x, y)
            if x > CAP or y > CAP:
                truncated = True
                break
        else:
            truncated = True
    return seen, truncated


def compatible_on(program, labels, Q, configs) -> bool:
    modulus = 6 * Q
    buckets: dict[int, dict[int, int]] = {}
    for state, x, y in configs:
        n = Q * (C + 2**x * 3**y) + labels[state]
        target, xx, yy = machine_step(program, state, x, y)
        out = Q * (C + 2**xx * 3**yy) + labels[target]
        seen = buckets.setdefault(n % modulus, {})
        if seen.setdefault(n, out) != out:
            return False
    for seen in buckets.values():
        if len(seen) <= 2:
            continue
        points = sorted(seen.items())
        (n0, o0), (n1, o1) = points[0], points[1]
        slope = Fraction(o1 - o0, n1 - n0)
        intercept = Fraction(o0) - slope * n0
        for n, out in points[2:]:
            if Fraction(out) != slope * n + intercept:
                return False
    return True


def run(out: Path) -> tuple[int, dict]:
    report: dict = {
        "C": C, "input_max": INPUT_MAX, "counter_cap": CAP, "step_cap": STEPS,
        "cells": {},
    }
    print(f"  inputs x0 in 0..{INPUT_MAX}, counter cap {CAP}, step cap {STEPS}, "
          f"C = {C}")

    grand_witnesses: list[dict] = []
    for q in (2, 3):
        descs = descriptors(q)
        for Q in (1, 2):
            radius = 6 * Q
            label_range = range(-radius, radius + 1)
            programs = 0
            truncated_programs = 0
            unreachable_state_skipped = 0
            over_b = 0            # programs with b(P) > Q (the interesting ones)
            witnesses: list[dict] = []
            for program in itertools.product(descs, repeat=q):
                programs += 1
                blocks = bisimulation_blocks(program)
                b = len(set(blocks))
                if b <= Q:
                    continue
                over_b += 1
                configs, truncated = reachable(program)
                if truncated:
                    truncated_programs += 1
                    continue
                # An unreachable state costs a compiler nothing, so it inflates
                # b(P) for free and produces only degenerate witnesses. Demand
                # that every state actually occurs on the reachable set.
                if len({state for state, _, _ in configs}) != q:
                    unreachable_state_skipped += 1
                    continue
                hit = None
                for rest in itertools.product(label_range, repeat=q - 1):
                    labels = (0,) + rest
                    if compatible_on(program, labels, Q, configs):
                        hit = labels
                        break
                if hit is not None:
                    witnesses.append(
                        {
                            "q": q, "Q": Q, "modulus": 6 * Q,
                            "b_of_P": b,
                            "program": [list(d) for d in program],
                            "labels": list(hit),
                            "blocks": list(blocks),
                            "reachable_size": len(configs),
                        }
                    )
            cell = {
                "programs": programs,
                "programs_with_b_over_Q": over_b,
                "orbit_truncated_skipped": truncated_programs,
                "unreachable_state_skipped": unreachable_state_skipped,
                "witnesses": len(witnesses),
                "sample": witnesses[:5],
            }
            report["cells"][f"q{q}_Q{Q}"] = cell
            grand_witnesses += witnesses
            print(
                f"  q={q} Q={Q} m={6*Q}: {programs} programs, "
                f"{over_b} have b(P) > Q, {truncated_programs} skipped as "
                f"orbit-truncated, {unreachable_state_skipped} skipped for "
                f"an unreachable state, {len(witnesses)} WITNESSES "
                f"(compilable on the reachable set despite b(P) > Q)"
            )
    report["total_witnesses"] = len(grand_witnesses)
    out.write_text(json.dumps(report, indent=2, sort_keys=True, default=str) + "\n")

    if grand_witnesses:
        print(f"  RESULT: {len(grand_witnesses)} witnesses. The bound m >= 6*b(P) "
              "FAILS at the\n  reachability-restricted grade: a machine "
              "with more behavioural classes\n  than Q compiles anyway, "
              "once correctness is only demanded on the\n  reachable set. "
              "Smallest witness:")
        smallest = min(grand_witnesses, key=lambda w: (w["q"], w["Q"], w["reachable_size"]))
        print(f"    q={smallest['q']} Q={smallest['Q']} m={smallest['modulus']} "
              f"b(P)={smallest['b_of_P']} labels={smallest['labels']}")
        print(f"    program={smallest['program']}")
        print(f"    blocks={smallest['blocks']}  |R|={smallest['reachable_size']}")
    else:
        print("  RESULT: no witness on the declared grid. The bound survives "
              "the restriction here.")
    return 0, report


def main() -> int:
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parent / "grade_census.json"
    )
    return run(out)[0]


if __name__ == "__main__":
    raise SystemExit(main())
