#!/usr/bin/env python3
"""Superseded helper: the observation-only floor b(P) >= 5.

Machine-checkable support for the argument in NEW_RESULT.md:

  (i) the coarsest instruction-labelled bisimulation never merges two states
      with different observations (opcode, counter), so
      b(P) >= #{observations present in P}  -- checked exhaustively over every
      two-state and three-state elementary two-counter program;
 (ii) the pumping certificate behind "a machine missing an observation has
      decidable halting": every run of every small missing-observation program
      is certified either "halts" or "provably never halts";
(iii) the historical band arithmetic from this weaker helper.

This script is not the current endpoint carrier.  The package's
`five_class_decidable_check.py` supplies the stronger b(P) >= 6 theorem.

Usage:  python3 five_class_floor_check.py <u2_machine.json> <out_dir>

The census block reads the committed U_2 table (derived data; provenance:
Ivanov 2015, Sec. 5.2 and Appendix, HAL tel-01272318), never the thesis text.
Input paths are arguments, resolved by the caller from the evidence root.
"""

from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

SRC = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
OUT.mkdir(parents=True, exist_ok=True)


def obs(row):
    return "HALT" if row[0] == "HALT" else f"{row[0]} {row[1]}"


def succs(row):
    return () if row[0] == "HALT" else tuple(row[2:])


def coarsest(prog):
    """Coarsest instruction-labelled bisimulation, as a state->block map."""
    states = sorted(prog)
    seed = sorted({obs(prog[q]) for q in states})
    blk = {q: seed.index(obs(prog[q])) for q in states}
    while True:
        sig = {q: (blk[q], tuple(blk[t] for t in succs(prog[q]))) for q in states}
        order = sorted(set(sig.values()))
        new = {q: order.index(sig[q]) for q in states}
        if len(set(new.values())) == len(set(blk.values())):
            return blk
        blk = new


def instructions(k):
    """Every elementary instruction over a k-state program."""
    out = [("HALT",)]
    for c in (0, 1):
        out.extend(("INC", c, t) for t in range(k))
    for c in (0, 1):
        out.extend(("DECJZ", c, t1, t2) for t1 in range(k) for t2 in range(k))
    return out


# --- (i) blocks never mix observations; b(P) >= #observations present -------
print("--- (i) b(P) >= #observations present, exhaustive over small programs ---")
report_i = {}
for k in (2, 3):
    inst = instructions(k)
    mixed = tight = total = 0
    for combo in itertools.product(inst, repeat=k):
        prog = dict(enumerate(combo))
        blk = coarsest(prog)
        blocks = {}
        for q in prog:
            blocks.setdefault(blk[q], []).append(q)
        for members in blocks.values():
            if len({obs(prog[q]) for q in members}) > 1:
                mixed += 1
        nobs = len({obs(prog[q]) for q in prog})
        assert len(blocks) >= nobs, (combo, len(blocks), nobs)
        tight += len(blocks) == nobs
        total += 1
    print(f"k={k}: instructions/state={len(inst)}  programs={total}"
          f"  blocks mixing observations={mixed} (must be 0)"
          f"  b(P)==#obs in {tight} of them")
    assert mixed == 0
    report_i[k] = {"programs": total, "mixed_blocks": mixed, "tight": tight}

# --- (ii) the pumping certificate decides every missing-observation run -----
print("\n--- (ii) missing an observation => every run certified ---")


def classify(prog, s, x, y, cap):
    """'halt', 'never:<kind>', or None if the certificate did not fire.

    Monotone pumping certificate.  Let step j and the current step share a
    state, and let z_c count the zero-branches taken on counter c so far.  If for
    each counter c either the value is unchanged since j, or it has strictly
    grown and no zero-branch on c occurred in the segment, then every branch
    decision of the segment recurs: an unchanged counter tests identically, and a
    grown counter was only ever tested successfully, so it again tests
    successfully against a larger value.  The segment therefore replays forever
    with both counters offset upward, and the machine never halts.
    """
    z = [0, 0]
    hist: dict[int, list[tuple[int, int, int, int]]] = {}
    for _ in range(cap):
        for (xj, yj, z0j, z1j) in hist.get(s, ()):
            if (xj == x or (x > xj and z[0] == z0j)) and \
               (yj == y or (y > yj and z[1] == z1j)):
                return "never:pump"
        hist.setdefault(s, []).append((x, y, z[0], z[1]))
        row = prog[s]
        if row[0] == "HALT":
            return "halt"
        if row[0] == "INC":
            if row[1] == 0:
                x += 1
            else:
                y += 1
            s = row[2]
        else:
            c = row[1]
            v = x if c == 0 else y
            if v > 0:
                if c == 0:
                    x -= 1
                else:
                    y -= 1
                s = row[2]
            else:
                z[c] += 1
                s = row[3]
    return None


report_ii = {}
for k, seed_states, seed_max, cap in ((2, None, 3, 400), (3, [0], 2, 120)):
    inst = instructions(k)
    n_prog = n_runs = 0
    undecided = []
    halts = never = 0
    for combo in itertools.product(inst, repeat=k):
        prog = dict(enumerate(combo))
        if len({obs(prog[q]) for q in prog}) >= 5:
            continue  # not a missing-observation program
        n_prog += 1
        for s in (range(k) if seed_states is None else seed_states):
            for x in range(seed_max + 1):
                for y in range(seed_max + 1):
                    n_runs += 1
                    v = classify(prog, s, x, y, cap)
                    if v is None:
                        undecided.append((combo, s, x, y))
                    elif v == "halt":
                        halts += 1
                    else:
                        never += 1
    print(f"k={k}: missing-observation programs={n_prog}  runs={n_runs}"
          f"  halts={halts}  certified-never={never}  undecided={len(undecided)}")
    if undecided:
        print(f"  first undecided: {undecided[0]}")
    report_ii[k] = {
        "programs": n_prog, "runs": n_runs, "halts": halts,
        "certified_never": never, "undecided": len(undecided),
    }

# --- U_2 attains all five observations (consistency with the floor) ---------
print("\n--- U_2 observation census (consistency with the floor) ---")
rows = json.loads(SRC.read_bytes())
u2: dict[int, tuple] = {}
for r in rows:
    if r["op"] == "H":
        u2[r["state"]] = ("HALT",)
    elif r["op"] == "I":
        u2[r["state"]] = ("INC", r["counter"], r["target"])
    else:
        u2[r["state"]] = ("DECJZ", r["counter"], r["nonzero"], r["zero"])
census: dict[str, int] = {}
for row in u2.values():
    census[obs(row)] = census.get(obs(row), 0) + 1
print(f"U_2 states read from the table: {len(u2)}")
print(f"U_2 observation census: {census}")
print(f"all five observations present: {len(census) == 5}")
assert len(u2) == 278 and len(census) == 5

# --- (iii) the band the residual now lives in ------------------------------
print("\n--- (iii) superseded observation-only helper ---")
print("CURRENT ENDPOINT: b(P) >= 6 is carried by five_class_decidable_check.py")
B_MIN, KASCAK = 5, 396
b_max_strict = (KASCAK - 1) // 6
print(f"floor:  b(P) >= {B_MIN}  =>  m = 6*b(P) >= {6 * B_MIN}")
print(f"strict beat of {KASCAK} needs b(P) <= {b_max_strict}"
      f"  (6*{b_max_strict} = {6 * b_max_strict})")
print(f"tie at b(P) = {KASCAK // 6}: 6*{KASCAK // 6} = {6 * (KASCAK // 6)}")
print(f"open window: b(P) in [{B_MIN}, {b_max_strict}], "
      f"m in [{6 * B_MIN}, {6 * b_max_strict}]; "
      f"width {b_max_strict - B_MIN + 1} class counts")
print(f"b(U_2) = 270 lies above the window: {270 > b_max_strict}")
shapes = 5 * 5 * 25 * 25
print(f"exactly-5-class quotient shapes for the next push: 5*5*25*25 = {shapes}")

json.dump(
    {
        "part_i": report_i,
        "part_ii": report_ii,
        "standing": "superseded_weaker_helper",
        "current_endpoint_carrier": "five_class_decidable_check.py: b(P) >= 6",
        "b_lower_bound": B_MIN,
        "modulus_lower_bound": 6 * B_MIN,
        "kascak": KASCAK,
        "b_max_for_strict_beat": b_max_strict,
        "open_window_b": [B_MIN, b_max_strict],
        "open_window_modulus": [6 * B_MIN, 6 * b_max_strict],
        "u2_observation_census": census,
        "five_class_shapes": shapes,
    },
    (OUT / "five_class_floor.json").open("w"),
    indent=1,
    sort_keys=True,
)
print(f"\nwrote {OUT / 'five_class_floor.json'}")
