#!/usr/bin/env python3
"""Structurally disjoint exact reproduction for subject B/WELDMIN.

WELD is checked by one modular exponentiation and a forward digit-state
recurrence, rather than the author's coset-orbit enumeration.  MINGAP's
committed repair JSON is reconstructed by reverse program enumeration and a
greatest-bisimulation pair-deletion algorithm, rather than signature
refinement.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path


HALT = ("HALT",)


def observations(k: int) -> list[tuple]:
    rows: list[tuple] = [HALT]
    for counter in (0, 1):
        rows.extend(("INC", counter, target) for target in range(k))
    for counter in (0, 1):
        rows.extend(
            ("DECJZ", counter, nonzero, zero)
            for nonzero in range(k)
            for zero in range(k)
        )
    return rows


def obs(row: tuple) -> tuple:
    return row[:2] if row[0] != "HALT" else HALT


def successors(row: tuple) -> tuple[int, ...]:
    if row[0] == "HALT":
        return ()
    if row[0] == "INC":
        return (row[2],)
    return (row[2], row[3])


def bisimulation_blocks(program: tuple[tuple, ...]) -> list[frozenset[int]]:
    """Greatest fixed-point pair deletion, independent of signature refinement."""
    k = len(program)
    relation = {
        (left, right)
        for left in range(k)
        for right in range(k)
        if obs(program[left]) == obs(program[right])
    }
    while True:
        bad = set()
        for left, right in relation:
            ls = successors(program[left])
            rs = successors(program[right])
            if len(ls) != len(rs) or any(
                (x, y) not in relation for x, y in zip(ls, rs)
            ):
                bad.add((left, right))
        if not bad:
            break
        relation -= bad
    blocks: list[frozenset[int]] = []
    unseen = set(range(k))
    while unseen:
        first = max(unseen)  # reverse direction, deliberately
        block = frozenset(q for q in unseen if (first, q) in relation)
        assert block
        blocks.append(block)
        unseen -= block
    return blocks


def classify_run(
    program: tuple[tuple, ...],
    state: int,
    x: int,
    y: int,
    cap: int,
) -> str | None:
    """Independent monotone-replay certificate, keyed by reverse visit lists."""
    zero_events = [0, 0]
    visits: dict[int, list[tuple[int, int, int, int]]] = {}
    for _ in range(cap):
        for old_x, old_y, old_zx, old_zy in reversed(visits.get(state, [])):
            x_ok = x == old_x or (x > old_x and zero_events[0] == old_zx)
            y_ok = y == old_y or (y > old_y and zero_events[1] == old_zy)
            if x_ok and y_ok:
                return "never"
        visits.setdefault(state, []).append(
            (x, y, zero_events[0], zero_events[1])
        )
        row = program[state]
        if row[0] == "HALT":
            return "halt"
        if row[0] == "INC":
            if row[1] == 0:
                x += 1
            else:
                y += 1
            state = row[2]
            continue
        counter = row[1]
        value = x if counter == 0 else y
        if value:
            if counter == 0:
                x -= 1
            else:
                y -= 1
            state = row[2]
        else:
            zero_events[counter] += 1
            state = row[3]
    return None


def reconstruct_floor_json(u2_path: Path) -> dict[str, object]:
    part_i: dict[str, object] = {}
    part_ii: dict[str, object] = {}
    for k in (2, 3):
        inst = observations(k)
        programs = list(itertools.product(reversed(inst), repeat=k))
        mixed = 0
        tight = 0
        missing_programs: list[tuple[tuple, ...]] = []
        for program in programs:
            blocks = bisimulation_blocks(program)
            for block in blocks:
                mixed += len({obs(program[q]) for q in block}) > 1
            nobs = len({obs(row) for row in program})
            assert len(blocks) >= nobs
            tight += len(blocks) == nobs
            if nobs < 5:
                missing_programs.append(program)
        part_i[str(k)] = {
            "programs": len(programs),
            "mixed_blocks": mixed,
            "tight": tight,
        }

        halts = never = 0
        undecided: list[tuple] = []
        states = range(k) if k == 2 else (0,)
        seed_max = 3 if k == 2 else 2
        cap = 400 if k == 2 else 120
        runs = 0
        for program in reversed(missing_programs):
            for state in states:
                for y in range(seed_max, -1, -1):
                    for x in range(seed_max, -1, -1):
                        runs += 1
                        verdict = classify_run(program, state, x, y, cap)
                        if verdict == "halt":
                            halts += 1
                        elif verdict == "never":
                            never += 1
                        else:
                            undecided.append((program, state, x, y))
        part_ii[str(k)] = {
            "programs": len(missing_programs),
            "runs": runs,
            "halts": halts,
            "certified_never": never,
            "undecided": len(undecided),
        }

    rows = json.loads(u2_path.read_text(encoding="utf-8"))
    census: dict[str, int] = {}
    for row in rows:
        label = (
            "HALT"
            if row["op"] == "H"
            else f"{'DECJZ' if row['op'] == 'D' else 'INC'} {row['counter']}"
        )
        census[label] = census.get(label, 0) + 1
    assert len(rows) == 278
    return {
        "part_i": part_i,
        "part_ii": part_ii,
        "standing": "superseded_weaker_helper",
        "current_endpoint_carrier": "five_class_decidable_check.py: b(P) >= 6",
        "b_lower_bound": 5,
        "modulus_lower_bound": 30,
        "kascak": 396,
        "b_max_for_strict_beat": 65,
        "open_window_b": [5, 65],
        "open_window_modulus": [30, 390],
        "u2_observation_census": census,
        "five_class_shapes": 5 * 5 * 25 * 25,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    root = args.artifact_root.resolve()

    weld = root / (
        "math/spine_potential/L527_g1_tower_kill/leads/"
        "tape_weld_dichotomy"
    )
    mingap = root / (
        "math/models_computation/L19_immortal_tag_configurations/leads/"
        "minimal_gap_object"
    )

    # WELD's (65,41) repair certificate, checked without enumerating a coset.
    A, K = 65, 41
    D = abs(2**A - 3**K)
    nu = 5704
    xhat = (nu * D) % (2**A)
    exponent = 2_401_340_274_730_607
    assert D == 420_491_770_248_316_829
    assert xhat == 408_327_914_157_482_536
    assert nu < 2**19
    assert pow(2, exponent, D) == xhat
    state = xhat
    digits = []
    for _ in range(19):
        digit = state & 1
        digits.append(digit)
        state = (state - digit * D) // 2
    assert sum(bit << i for i, bit in enumerate(digits)) == nu
    assert state == -65 * 2**46
    assert 65 * 2**46 < D

    weld_text = (weld / "_index.md").read_text(encoding="utf-8")
    assert "The former extrapolation “from rung 5 on” is false" in weld_text
    assert "The 40 sampled" in weld_text and "remain finite observations only" in weld_text
    assert "five independent checkers" in weld_text.lower()
    # The old forcing consequence is absent; the only nearby occurrence is its
    # explicitly negated historical quotation.
    assert weld_text.count("from rung 5 on") == 1

    # MINGAP: exact T3 ratios and source-fidelity checks.
    repair_source = (
        mingap / "evidence/checks/bounded_microcode_repair_check.py"
    ).read_text(encoding="utf-8")
    assert "from fractions import Fraction" in repair_source
    assert "ratios = [Fraction(k, 2**k)" in repair_source
    assert "ratios[-1] < Fraction(1, 50_000)" in repair_source
    ratios = [Fraction(k, 2**k) for k in range(1, 21)]
    assert ratios[0] == ratios[1]
    assert all(ratios[i + 1] < ratios[i] for i in range(1, len(ratios) - 1))
    assert ratios[-1] == Fraction(5, 262_144) < Fraction(1, 50_000)

    helper = (
        mingap / "evidence/checks/five_class_floor_check.py"
    ).read_text(encoding="utf-8")
    assert helper.startswith("#!/usr/bin/env python3\n\"\"\"Superseded helper")
    assert "CURRENT ENDPOINT: b(P) >= 6 is carried by five_class_decidable_check.py" in helper

    evidence = mingap / "evidence"
    expected = reconstruct_floor_json(evidence / "data/u2_machine.json")
    committed_path = evidence / "output/five_class_floor/five_class_floor.json"
    committed = json.loads(committed_path.read_text(encoding="utf-8"))
    assert expected == committed

    result = {
        "result": "PASS",
        "arithmetic": "integers and fractions.Fraction only",
        "weld_65_41": {
            "D": D,
            "nu": nu,
            "Xhat": xhat,
            "principal_exponent": exponent,
            "state_at_digit_19": state,
            "band_zero": True,
        },
        "mingap": {
            "T3_ratio_20": [ratios[-1].numerator, ratios[-1].denominator],
            "semantic_json_match": True,
            "program_counts": {
                k: expected["part_i"][k]["programs"] for k in ("2", "3")
            },
            "current_endpoint": expected["current_endpoint_carrier"],
        },
        "disjointness": {
            "weld": "single modular exponentiation plus digit recurrence, not coset-orbit enumeration",
            "mingap": "greatest-pair deletion and reverse program traversal, not signature refinement",
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    assert json.loads(args.output.read_text(encoding="utf-8")) == result
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
