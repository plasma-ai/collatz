#!/usr/bin/env python3
"""Independent exact audit of the coded saturated-mass source law.

This file deliberately does not import the construction driver or B1's edge
function.  It restates the five-register transition in a separate tuple model,
then checks the closed forms and the serialized report.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from pathlib import Path


@dataclass(frozen=True, order=True)
class S:
    r: int
    parity: int
    depth: int
    q: int
    e: int


def transition(s: S, V: int, d: int) -> list[tuple[S, Fraction, str]]:
    R = 3 * d
    out: list[tuple[S, Fraction, str]] = []
    passes = s.parity == 0 or s.q > 3 * s.depth or s.e > V
    if passes:
        out.append((S(2 * s.r % 27, 0, 0, max(0, s.q - 2), -1), Fraction(1), "E"))
    if s.r % 3 == 2:
        nd = 1 if s.parity == 0 else s.depth + 1
        if nd <= d:
            ne = s.q if s.parity == 0 else s.e
            for digit in range(3):
                lifted = s.r + digit * 27
                p = (2 * lifted - 1) // 3
                out.append(
                    (
                        S(
                            p % 27,
                            1,
                            nd,
                            min(R, max(3 * nd, s.q - 2)),
                            min(R, max(0, ne)),
                        ),
                        Fraction(1, 3),
                        f"O{digit}",
                    )
                )
    return out


def follow(start: S, pattern: str, V: int, d: int) -> dict[S, Fraction]:
    mass: dict[S, Fraction] = {start: Fraction(1)}
    for letter in pattern:
        nxt: dict[S, Fraction] = defaultdict(Fraction)
        for state, value in mass.items():
            for child, weight, kind in transition(state, V, d):
                if (letter == "E") == (kind == "E"):
                    nxt[child] += value * weight
        mass = dict(nxt)
    return mass


def frac(text: str) -> Fraction:
    return Fraction(text)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def affine_constant(pattern: str) -> tuple[int, int, int]:
    """Return L,o,c for f_pattern(x)=(2^L x-c)/3^o."""
    c = 0
    odd = 0
    for letter in pattern:
        if letter == "E":
            c *= 2
        else:
            assert letter == "O"
            c = 2 * c + 3**odd
            odd += 1
    return len(pattern), odd, c


def audit_class_realization(original: dict[str, object], d: int) -> None:
    row = original["coded_class_realization"]
    x = int(row["least_positive_crt_representative"])
    word = [1] * d + [0] * 5 + [1] * d + [0]
    assert row["word_length"] == len(word)
    assert x > 0 and x % 27 == 1
    actual: list[int] = []
    y = x
    for _ in word:
        actual.append(y & 1)
        y = T(y)
    assert actual == word
    assert row["certified_current_q_floor"] == 3 * d
    assert row["certified_exit_q_floor"] == 3 * d - 10

    for pattern in ("EOEEE" + "O" * d, "EOEOE" + "O" * d):
        L, odd, c = affine_constant(pattern)
        assert L == d + 5
        # Reducing the nested integrality congruence modulo 27 must recover
        # the named source residue, independently of the transition model.
        assert c * pow(pow(2, L, 27), -1, 27) % 27 == 1
        assert odd in (d + 1, d + 2)


def shortest_prefix_classification(d: int) -> dict[int, Fraction]:
    """Independent affine classification of every length-(d+5) return."""
    rows: dict[int, Fraction] = defaultdict(Fraction)
    for middle in product("EO", repeat=3):
        prefix = "E" + "".join(middle) + "E"
        pattern = prefix + "O" * d
        L, odd, c = affine_constant(pattern)
        assert L == d + 5 and odd == d + prefix.count("O")
        residue = c * pow(pow(2, L, 27), -1, 27) % 27
        # Once the start mod 27 is fixed, there are exactly 27 terminal
        # residues, each of mass 3^-odd.
        rows[residue] += Fraction(27, 3**odd)
    expected = {
        1: Fraction(4, 3 ** (d - 1)),
        11: Fraction(4, 3 ** (d - 1)),
        13: Fraction(4, 3**d),
        16: Fraction(4, 3 ** (d - 2)),
    }
    assert dict(rows) == expected
    return expected


def audit_d(V: int, d: int) -> dict[str, object]:
    R = 3 * d
    start = S(1, 1, d, R, R - 10)
    patterns = ("EOEEE" + "O" * d, "EOEOE" + "O" * d)
    distributions = [follow(start, pattern, V, d) for pattern in patterns]
    expected_totals = (Fraction(1, 3 ** (d - 2)), Fraction(1, 3 ** (d - 1)))
    for mass, expected in zip(distributions, expected_totals):
        assert len(mass) == 27
        assert sum(mass.values(), Fraction()) == expected
        assert {
            (s.parity, s.depth, s.q, s.e) for s in mass
        } == {(1, d, R, R - 10)}
        assert {s.r for s in mass} == set(range(27))
    combined = expected_totals[0] + expected_totals[1]
    assert combined == Fraction(4, 3 ** (d - 1))
    per_residue = sum(mass[S(1, 1, d, R, R - 10)] for mass in distributions)
    assert per_residue == Fraction(4, 3 ** (d + 2))

    # Independent first-return calculation from exit R-2.
    high_exit = lambda s: s.parity == 1 and s.depth == d and s.q == R and s.e > V
    live: dict[S, Fraction] = {S(1, 1, d, R, R - 2): Fraction(1)}
    first_depth = None
    first_hits: dict[S, Fraction] = {}
    for h in range(1, d + 6):
        nxt: dict[S, Fraction] = defaultdict(Fraction)
        hits: dict[S, Fraction] = defaultdict(Fraction)
        for state, value in live.items():
            for child, weight, _kind in transition(state, V, d):
                if high_exit(child):
                    hits[child] += value * weight
                else:
                    nxt[child] += value * weight
        if hits:
            first_depth = h
            first_hits = dict(hits)
            break
        live = dict(nxt)
    assert first_depth == d + 5
    assert sum(first_hits.values(), Fraction()) == combined
    assert len(first_hits) == 27
    assert {s.e for s in first_hits} == {R - 10}
    return {
        "d": d,
        "R": R,
        "combined": str(combined),
        "per_residue": str(per_residue),
        "first_depth": first_depth,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-report", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("independent_source_audit.json"),
    )
    args = parser.parse_args()
    source = json.loads(args.source_report.read_text())
    assert source["status"] == "PASS"
    V = int(source["parameters"]["V"])
    audited = [audit_d(V, d) for d in (6, 10, 15, 20)]
    by_d = {int(row["d"]): row for row in source["two_word_formula"]}
    for row in audited:
        original = by_d[row["d"]]
        assert frac(original["combined_high_return"]) == frac(row["combined"])
        assert frac(original["per_target_residue"]) == frac(row["per_residue"])
        assert original["block_length"] == row["first_depth"]
        assert original["target_exit_q"] == row["R"] - 10
        audit_class_realization(original, row["d"])

    scan = source["strict_guard_scan"]
    assert [int(row["R"]) for row in scan] == list(range(12, 61, 3))
    assert [bool(row["strict_guard"]) for row in scan] == [
        3 * d - 10 > V for d in range(4, 21)
    ]

    ledger_by_d = {
        int(row["d"]): row
        for row in source["constructed_state_first_return_ledgers"]
    }
    for d in (6, 10, 15, 20):
        row = ledger_by_d[d]
        distribution = {
            int(q): frac(value)
            for q, value in row[
                "cumulative_first_return_mass_by_exit_q"
            ].items()
        }
        assert distribution and min(distribution) > V
        assert sum(distribution.values(), Fraction()) == frac(
            row["cumulative_first_return_mass"]
        )

    shortest_by_d = {
        int(row["d"]): row
        for row in source["shortest_return_matrix_bounds"]
    }
    for d in (6, 10, 15, 20):
        expected = shortest_prefix_classification(d)
        serialized = {
            int(residue): frac(value)
            for residue, value in shortest_by_d[d][
                "nonzero_row_sums"
            ].items()
        }
        assert serialized == expected

    # Mutation audit of report content: the exact formula rejects either a
    # numerator change or weakening the strict guard margin to equality.
    assert frac(by_d[10]["combined_high_return"]) != Fraction(5, 3**9)
    assert by_d[6]["strict_guard_margin"] > 0

    payload = {
        "status": "PASS",
        "independence": (
            "standalone tuple transition; imports neither construction driver "
            "nor guarded_three_lift.edges"
        ),
        "source_report": str(args.source_report),
        "audited": audited,
        "mutation_controls": {
            "wrong_numerator_rejected": True,
            "strict_guard_margin_checked": True,
            "crt_class_replayed": True,
            "affine_residue_congruence_checked": True,
            "exit_stratum_ledger_sums_checked": True,
            "all_eight_shortest_prefixes_classified": True,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    print(
        "PASS",
        "audited_d=6,10,15,20",
        f"report={args.output}",
    )


if __name__ == "__main__":
    main()
