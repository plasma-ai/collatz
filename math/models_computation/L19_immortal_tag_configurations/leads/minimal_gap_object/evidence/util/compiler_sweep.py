#!/usr/bin/env python3
"""A non-vacuous exhaustive test of the state-sharing fence.

A search over a designated escape shape can return zero candidates, leaving
the fence's conclusion unexercised.  This leg avoids that: it enumerates
WHOLE compilers rather than a designated escape shape, so the
table-compatible set is non-empty and the fence's conclusion is actually
exercised on every instance found.

What is tested is the fence's contrapositive-free form, on every instance
found:

    table-compatible  =>  (ell_s = ell_t mod Q  =>  s and t are bisimilar)

Two sharp corollaries make the test bite:

    Q = 1 (m = 6):  every state of P must be bisimilar to every other;
    Q = 2 (m = 12): states of equal label parity must be bisimilar.

Grid (declared before running; counts pinned in the output):

    q in {2, 3} states, all 1 + 2q + 2q^2 descriptors per state,
    Q in {1, 2}, m = 6Q, C = 20,
    labels ell_0 = 0 (translation is a symmetry) and the rest over
    [-6Q, 6Q] -- so every label difference of every phase delta in 0..5 and
    both signs is reached.

Compatibility is decided in two stages: a nine-representative filter (an
OVER-approximation, so no genuine instance is lost), then a full-grid
[0,GRID]^2 confirmation on every survivor, which is the exact condition.

Usage: python3 compiler_sweep.py [OUTPUT_JSON]
Exit 0 iff the fence survives AND the test is non-vacuous AND the
detection-power controls fire.
"""

from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path

C = 20
GRID = 6  # full-grid confirmation uses x, y in 0..6

REPRESENTATIVES = (
    (0, 0),
    (1, 0), (3, 0),
    (2, 0), (4, 0),
    (0, 1), (0, 2),
    (1, 1), (2, 1),
)


def descriptors(q: int) -> tuple[tuple, ...]:
    out: list[tuple] = [("H",)]
    for counter in (0, 1):
        out.extend(("I", counter, target) for target in range(q))
    for counter in (0, 1):
        out.extend(
            ("D", counter, nz, zero)
            for nz in range(q)
            for zero in range(q)
        )
    return tuple(out)


def machine_step(program, state: int, x: int, y: int):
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


def compatible(program, labels, Q: int, configs) -> bool:
    """One rational affine rule per residue class mod 6Q on `configs`."""
    modulus = 6 * Q
    buckets: dict[int, dict[int, int]] = {}
    for state in range(len(program)):
        base = labels[state]
        for x, y in configs:
            n = Q * (C + 2**x * 3**y) + base
            target, xx, yy = machine_step(program, state, x, y)
            out = Q * (C + 2**xx * 3**yy) + labels[target]
            seen = buckets.setdefault(n % modulus, {})
            if seen.setdefault(n, out) != out:
                return False
        # a deterministic map cannot send one value to two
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


def bisimulation_blocks(program) -> tuple[int, ...]:
    """Coarsest instruction-labelled bisimulation on a deterministic program."""
    def kind(desc):
        return desc[0] if desc[0] == "H" else f"{desc[0]}{desc[1]}"

    blocks = tuple(kind(desc) for desc in program)
    code: dict = {}
    blocks = tuple(code.setdefault(b, len(code)) for b in blocks)
    while True:
        signatures = []
        for desc in program:
            if desc[0] == "H":
                signatures.append(("H",))
            elif desc[0] == "I":
                signatures.append(("I", desc[1], blocks[desc[2]]))
            else:
                signatures.append(
                    ("D", desc[1], blocks[desc[2]], blocks[desc[3]])
                )
        code = {}
        new = tuple(code.setdefault(sig, len(code)) for sig in signatures)
        if new == blocks:
            return blocks
        blocks = new


def full_configs():
    return tuple(
        (x, y) for x in range(GRID + 1) for y in range(GRID + 1)
    )


def sweep(q: int, Q: int, report: dict) -> list[str]:
    """Exhaust one (q, Q) cell; append findings to `report`."""
    failures: list[str] = []
    descs = descriptors(q)
    radius = 6 * Q
    label_range = range(-radius, radius + 1)
    configs = full_configs()

    raw = 0
    rep_compatible = 0
    full_compatible = 0
    violations: list[dict] = []
    witnesses: list[dict] = []
    block_counts: dict[int, int] = {}

    for program in itertools.product(descs, repeat=q):
        for rest in itertools.product(label_range, repeat=q - 1):
            labels = (0,) + rest
            raw += 1
            if not compatible(program, labels, Q, REPRESENTATIVES):
                continue
            rep_compatible += 1
            if not compatible(program, labels, Q, configs):
                continue
            full_compatible += 1
            blocks = bisimulation_blocks(program)
            nblocks = len(set(blocks))
            block_counts[nblocks] = block_counts.get(nblocks, 0) + 1
            for a, b in itertools.combinations(range(q), 2):
                if (labels[a] - labels[b]) % Q == 0 and blocks[a] != blocks[b]:
                    violations.append(
                        {
                            "q": q, "Q": Q, "program": program,
                            "labels": labels, "pair": [a, b],
                            "blocks": blocks,
                        }
                    )
            if len(witnesses) < 6:
                witnesses.append(
                    {
                        "program": [list(d) for d in program],
                        "labels": list(labels),
                        "blocks": list(blocks),
                        "distinct_blocks": nblocks,
                    }
                )

    expected_raw = len(descs) ** q * (2 * radius + 1) ** (q - 1)
    if raw != expected_raw:
        failures.append(f"q={q} Q={Q}: raw {raw} != forced {expected_raw}")
    if full_compatible == 0:
        failures.append(
            f"q={q} Q={Q}: VACUOUS -- no table-compatible instance exists, "
            "so the theorem's conclusion was never exercised"
        )
    if violations:
        failures.append(
            f"q={q} Q={Q}: {len(violations)} congruent non-bisimilar pair(s) "
            "in a table-compatible compiler -- FENCE REFUTED"
        )

    report[f"q{q}_Q{Q}"] = {
        "raw_candidates": raw,
        "raw_formula": expected_raw,
        "rep_filter_compatible": rep_compatible,
        "full_grid_compatible": full_compatible,
        "block_count_histogram": {str(k): v for k, v in sorted(block_counts.items())},
        "congruent_nonbisimilar_violations": len(violations),
        "sample_witnesses": witnesses,
    }
    print(
        f"  q={q} Q={Q} m={6*Q}: {raw} raw (formula {expected_raw}), "
        f"{rep_compatible} pass the 9-rep filter, {full_compatible} are "
        f"compatible on the full [0,{GRID}]^2 grid, "
        f"{len(violations)} congruent non-bisimilar pairs"
    )
    print(
        f"      bisimulation-block histogram over the compatible set: "
        f"{ {k: v for k, v in sorted(block_counts.items())} }"
    )
    return failures


def controls(report: dict) -> list[str]:
    """Detection-power controls: the pipeline must be able to say NO."""
    failures: list[str] = []
    log: dict = {}

    # C-a: bisimulation_blocks really does separate non-bisimilar states.
    program = (("H",), ("I", 0, 1))
    blocks = bisimulation_blocks(program)
    log["separates_H_from_I0"] = blocks[0] != blocks[1]
    if blocks[0] == blocks[1]:
        failures.append("control a: HALT and INC(0) were called bisimilar")

    # C-b: a deeper separation that only the refinement loop can see -- two
    # DECJZ(0) states whose zero targets differ behaviourally.
    program = (
        ("D", 0, 0, 2),   # 0: zero -> HALT
        ("D", 0, 1, 3),   # 1: zero -> INC(0) loop
        ("H",),
        ("I", 0, 3),
    )
    blocks = bisimulation_blocks(program)
    log["separates_same_type_different_futures"] = blocks[0] != blocks[1]
    if blocks[0] == blocks[1]:
        failures.append("control b: two DECJZ(0) states with different zero "
                        "futures were called bisimilar")

    # C-c: the compatibility test really can say NO -- perturb one label of a
    # known-good compiler by 1 and it must stop fitting.
    good_program = (
        ("D", 0, 2, 0), ("D", 0, 3, 1), ("D", 1, 4, 2),
        ("D", 1, 5, 3), ("H",), ("H",),
    )
    good_labels = (0, 18, 1, 10, 2, 5)
    configs = full_configs()
    good = compatible(good_program, good_labels, 3, configs)
    log["known_good_compiler_fits_full_grid"] = good
    if not good:
        failures.append("control c: the pinned six-state cascade does not fit")
    broken = [
        i for i in range(6)
        if not compatible(
            good_program,
            tuple(v + (1 if j == i else 0) for j, v in enumerate(good_labels)),
            3, configs,
        )
    ]
    log["labels_whose_off_by_one_breaks_the_fit"] = broken
    if len(broken) != 6:
        failures.append(
            f"control c: only {len(broken)}/6 single-label off-by-one "
            "perturbations break compatibility -- the test is too weak"
        )

    # C-d: the theorem's own conclusion must be FALSE for the same cascade if
    # its bisimulation structure is broken -- i.e. the violation detector fires.
    bad_program = (
        ("D", 0, 2, 0), ("D", 0, 3, 1), ("D", 1, 4, 2),
        ("D", 1, 5, 3), ("H",), ("I", 0, 5),   # state 5 no longer HALTs
    )
    bad_blocks = bisimulation_blocks(bad_program)
    fires = any(
        (good_labels[a] - good_labels[b]) % 3 == 0 and bad_blocks[a] != bad_blocks[b]
        for a, b in itertools.combinations(range(6), 2)
    )
    log["violation_detector_fires_on_broken_cascade"] = fires
    log["broken_cascade_still_compatible"] = compatible(
        bad_program, good_labels, 3, configs
    )
    if not fires:
        failures.append(
            "control d: the congruent-non-bisimilar detector did not fire on a "
            "cascade whose bisimulation structure was deliberately broken"
        )

    report["controls"] = log
    print("  controls:", json.dumps(log, default=str))
    return failures


def run(out: Path) -> tuple[int, dict]:
    report: dict = {"C": C, "full_grid": GRID, "cells": {}}
    failures: list[str] = []

    print("  Detection-power controls (the pipeline must be able to say NO)")
    failures += controls(report)

    print("  Exhaustive whole-compiler sweep")
    for q, Q in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2)):
        failures += sweep(q, Q, report["cells"])

    report["failures"] = failures
    out.write_text(json.dumps(report, indent=2, sort_keys=True, default=str) + "\n")

    if failures:
        print(f"  FAILED: {len(failures)} defect(s)")
        for f in failures:
            print(f"  - {f}")
        return 1, report
    total = sum(
        cell["full_grid_compatible"] for cell in report["cells"].values()
    )
    print(
        f"  OK, NON-VACUOUSLY: {total} genuinely table-compatible compilers were "
        "found across the\n  declared cells, every one of them was tested, "
        "and in none of them is a\n  pair of states with congruent labels "
        "mod Q non-bisimilar."
    )
    return 0, report


def main() -> int:
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parent / "compiler_sweep.json"
    )
    return run(out)[0]


if __name__ == "__main__":
    raise SystemExit(main())
