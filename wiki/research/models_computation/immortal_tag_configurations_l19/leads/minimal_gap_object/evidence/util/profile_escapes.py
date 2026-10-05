#!/usr/bin/env python3
"""The exact reachability-restricted escape shape of the sharing fence.

Restrict each of two label-congruent states to a reachability profile (a
nonempty union of the four counter-status blocks) and ask which ordered
cross-type instruction pairs admit one GCF table mod 6Q serving both.  A
consistent joint linear system can mean two very different things:

  (a) NON-INTERACTION -- the two restricted states occupy DISJOINT residue
      classes mod 6Q, so no constraint couples them and any type pair is
      trivially consistent.  This is not state sharing at the 6Q level, though
      it IS sharing at the mod-Q level that the fence's bound counts.
  (b) GENUINE CROSS-TYPE SHARING -- the states occupy a COMMON residue class
      mod 6Q and one affine rule still serves both, with different instruction
      types.  This is the real escape: it is exactly what the unrestricted
      fence forbids.

This leg separates them, and for every (b) survivor reports the shared
classes and the forced label relations, so the open question one grade down
has the shape in hand rather than a count.

Usage: python3 profile_escapes.py [OUTPUT_JSON]
"""

from __future__ import annotations

import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path

PROBE_GRID = 5

KINDS = ("H", "I0", "I1", "D0", "D1")
COUNTER = {"I0": 0, "I1": 1, "D0": 0, "D1": 1}
STATUS_BLOCKS = {
    "x0y0": (1,),
    "x0y+": (3,),
    "x+y0": (2, 4),
    "x+y+": (0,),
}


def step_role(kind: str, x: int, y: int):
    if kind == "H":
        return "self", x, y
    counter = COUNTER[kind]
    if kind.startswith("I"):
        return ("inc", x + 1, y) if counter == 0 else ("inc", x, y + 1)
    value = x if counter == 0 else y
    if value == 0:
        return "zero", x, y
    return ("nz", x - 1, y) if counter == 0 else ("nz", x, y - 1)


def echelon(rows, ncols):
    rows = [row[:] for row in rows]
    pivot_row = 0
    for col in range(ncols):
        target = next(
            (r for r in range(pivot_row, len(rows)) if rows[r][col] != 0), None
        )
        if target is None:
            continue
        rows[pivot_row], rows[target] = rows[target], rows[pivot_row]
        pivot = rows[pivot_row][col]
        rows[pivot_row] = [v / pivot for v in rows[pivot_row]]
        for r in range(len(rows)):
            if r != pivot_row and rows[r][col] != 0:
                factor = rows[r][col]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return rows


def profile_configs(profile) -> tuple[tuple[int, int], ...]:
    allowed = set()
    for block in profile:
        allowed.update(STATUS_BLOCKS[block])
    return tuple(
        (x, y)
        for x in range(PROBE_GRID + 1)
        for y in range(PROBE_GRID + 1)
        if (2**x * 3**y) % 6 in allowed
    )


def analyse(kind_s, kind_t, prof_s, prof_t, Q, C, h):
    """Return (shared_classes, consistent, forced_relations)."""
    modulus = 6 * Q
    label = {"s": 0, "t": Q * h}
    configs = {"s": profile_configs(prof_s), "t": profile_configs(prof_t)}
    classes = {
        who: {(Q * (C + 2**x * 3**y) + label[who]) % modulus
              for x, y in configs[who]}
        for who in ("s", "t")
    }
    shared = sorted(classes["s"] & classes["t"])

    variables = []
    for who, kind in (("s", kind_s), ("t", kind_t)):
        if kind == "H":
            continue
        if kind.startswith("I"):
            variables.append(f"{who}.inc")
        else:
            variables += [f"{who}.nz", f"{who}.zero"]
    residues = sorted(classes["s"] | classes["t"])
    columns = [f"a{r}" for r in residues] + [f"b{r}" for r in residues] + variables
    index = {name: i for i, name in enumerate(columns)}
    ncols = len(columns)

    rows = []
    for who, kind in (("s", kind_s), ("t", kind_t)):
        for x, y in configs[who]:
            n = Q * (C + 2**x * 3**y) + label[who]
            role, xx, yy = step_role(kind, x, y)
            out_const = Q * (C + 2**xx * 3**yy)
            row = [Fraction(0)] * (ncols + 1)
            row[index[f"a{n % modulus}"]] = Fraction(n)
            row[index[f"b{n % modulus}"]] = Fraction(1)
            if role == "self":
                out_const += label[who]
            else:
                row[index[f"{who}.{role}"]] = Fraction(-1)
            row[ncols] = Fraction(out_const)
            rows.append(row)

    reduced = echelon(rows, ncols)
    forced = []
    for row in reduced:
        support = [c for c in range(ncols) if row[c] != 0]
        if not support:
            if row[ncols] != 0:
                return shared, False, []
            continue
        if all(columns[c] in variables for c in support):
            forced.append(
                (
                    " + ".join(f"{row[c]}*{columns[c]}" for c in support),
                    str(row[ncols]),
                )
            )
    return shared, True, forced


def run(out: Path) -> tuple[int, dict]:
    blocks = tuple(STATUS_BLOCKS)
    profiles = [
        frozenset(combo)
        for size in range(1, len(blocks) + 1)
        for combo in itertools.combinations(blocks, size)
    ]
    settings = ((2, 1), (3, 20), (1, 1))

    print(f"  profiles per state: {len(profiles)}; phases: 6; "
          f"ordered cross-type pairs: 20; (Q,C) settings: {len(settings)}")

    genuine: list[dict] = []
    noninteracting = 0
    tested = 0
    for prof_s, prof_t in itertools.product(profiles, repeat=2):
        for delta in range(6):
            h = delta if delta else 6
            for kind_s, kind_t in itertools.product(KINDS, repeat=2):
                if kind_s == kind_t:
                    continue
                tested += 1
                verdicts = [
                    analyse(kind_s, kind_t, prof_s, prof_t, Q, C, h)
                    for Q, C in settings
                ]
                if not all(v[1] for v in verdicts):
                    continue
                if all(not v[0] for v in verdicts):
                    noninteracting += 1
                    continue
                if any(not v[0] for v in verdicts):
                    continue  # shared only for some (Q,C): not a stable shape
                genuine.append(
                    {
                        "profile_s": sorted(prof_s),
                        "profile_t": sorted(prof_t),
                        "delta": delta,
                        "types": [kind_s, kind_t],
                        "shared_classes_Q2": verdicts[0][0],
                        "forced": verdicts[0][2],
                    }
                )

    print(f"\n  tested: {tested}")
    print(f"  (a) consistent but NON-INTERACTING (no shared class mod 6Q): "
          f"{noninteracting}")
    print(f"  (b) GENUINE cross-type sharing (a shared class mod 6Q, one rule "
          f"serves both): {len(genuine)}")

    # the minimal (b) escapes: fewest status blocks on either side
    genuine.sort(key=lambda g: (len(g["profile_s"]) + len(g["profile_t"]),
                                g["delta"], g["types"]))
    print("\n  minimal genuine escapes (fewest status blocks), first 20:")
    for row in genuine[:20]:
        print(
            f"    s reachable only at {'+'.join(row['profile_s'])} running "
            f"{row['types'][0]};  t only at {'+'.join(row['profile_t'])} "
            f"running {row['types'][1]};  delta={row['delta']};  "
            f"shared classes mod 12: {row['shared_classes_Q2']}"
        )
        for form, value in row["forced"]:
            print(f"        forced: {form} = {value}")

    types_seen = sorted({tuple(g["types"]) for g in genuine})
    print(f"\n  cross-type combinations that can genuinely share: "
          f"{[a + '/' + b for a, b in types_seen]}")

    report = {
        "profiles_per_state": len(profiles),
        "tested": tested,
        "non_interacting": noninteracting,
        "genuine_cross_type_sharing": len(genuine),
        "type_combinations": [list(t) for t in types_seen],
        "minimal_escapes": genuine[:60],
    }
    out.write_text(json.dumps(report, indent=2, sort_keys=True, default=str) + "\n")
    if not genuine:
        print("  RESULT: reachability restriction opens NO genuine cross-type "
              "sharing; the fence's conclusion would survive the weakening.")
    else:
        print("  RESULT: reachability restriction DOES open genuine cross-type "
              "sharing.\n  The unrestricted fence is therefore sharp: "
              "step-exactness on every\n  configuration is not a "
              "convenience, it is the hypothesis that closes\n  the "
              "sharing axis.")
    return 0, report


def main() -> int:
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parent / "profile_escapes.json"
    )
    return run(out)[0]


if __name__ == "__main__":
    raise SystemExit(main())
