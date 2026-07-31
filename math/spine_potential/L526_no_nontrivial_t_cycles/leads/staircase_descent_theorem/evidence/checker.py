#!/usr/bin/env python3
"""Mechanical checker for the defect-ledger staircase definition draft."""

from __future__ import annotations

import argparse
import collections
import itertools
import json
import math
from pathlib import Path
from typing import Any

import probe as base_probe


Coord = tuple[int, int]
Coeff = dict[Coord, int]
TWIN_X = {17, 25, 34, 37, 41, 55, 61, 68, 82, 91, 136}


def add(coeff: Coeff, coord: Coord, amount: int) -> None:
    coeff[coord] = coeff.get(coord, 0) + amount
    if coeff[coord] == 0:
        del coeff[coord]


def evaluate(coeff: Coeff) -> int:
    return sum(mult * 2**a * 3**b for (a, b), mult in coeff.items())


def carry_coeff(qs: tuple[int, ...], k: int) -> Coeff:
    coeff: Coeff = {}
    for i, q in enumerate(qs):
        add(coeff, (q, k - i - 1), 1)
    return coeff


def initial_lift(qs: tuple[int, ...], k: int, a: int, x: int) -> Coeff:
    delta = 2**a - 3**k
    coeff = carry_coeff(qs, k)
    for bit in range(x.bit_length()):
        if not ((x >> bit) & 1):
            continue
        if delta > 0:
            add(coeff, (bit, k), 1)
            add(coeff, (a + bit, 0), -1)
        else:
            add(coeff, (a + bit, 0), 1)
            add(coeff, (bit, k), -1)
    assert evaluate(coeff) == 0
    return coeff


def rewrite_two_to_three(
    coeff: Coeff, ledger: int, k: int, a: int, u: int, v: int, sigma: int
) -> int:
    """Apply D1 once, enforcing occurrence-level multiplicity."""

    assert u >= 0 and v >= 0 and sigma in (-1, 1)
    source = (a + u, v)
    target = (u, k + v)
    source_mult = coeff.get(source, 0)
    assert source_mult * sigma > 0, (source, source_mult, sigma)
    add(coeff, source, -sigma)
    add(coeff, target, sigma)
    return ledger + sigma * 2**u * 3**v


def q_bound(k: int, a: int) -> int:
    delta = abs(2**a - 3**k)
    carry_upper = 2 ** (a - k) * (3**k - 2**k)
    return carry_upper // delta


def b_bound(k: int, a: int) -> int:
    return max(a, k, q_bound(k, a).bit_length())


def state_height(coeff: Coeff, ledger: int) -> int:
    assert coeff
    return max(
        1 + max(a for a, _ in coeff),
        1 + max(b for _, b in coeff),
        sum(abs(mult) for mult in coeff.values()),
        abs(ledger).bit_length(),
    )


def family_check(coeff: Coeff, ledger: int, k: int, a: int) -> dict[str, Any]:
    delta = 2**a - 3**k
    reasons: list[str] = []
    if evaluate(coeff) + ledger * delta != 0:
        reasons.append("ledger_invariant")
    if not coeff or any(mult != 1 for mult in coeff.values()):
        reasons.append("not_all_positive_unit_multiplicities")
    if sum(abs(mult) for mult in coeff.values()) != k:
        reasons.append("not_K_terms")
    by_b: dict[int, list[int]] = collections.defaultdict(list)
    for (two_exp, three_exp), mult in coeff.items():
        if mult == 1:
            by_b[three_exp].append(two_exp)
    if set(by_b) != set(range(k)) or any(len(v) != 1 for v in by_b.values()):
        reasons.append("not_one_term_at_each_3_grade")
        qs: list[int] = []
    else:
        qs = [by_b[b][0] for b in range(k - 1, -1, -1)]
        if not all(0 <= q < a for q in qs):
            reasons.append("2_exponent_out_of_cell")
        if not all(qs[i] < qs[i + 1] for i in range(len(qs) - 1)):
            reasons.append("2_exponents_not_strictly_increasing")
    qmax = q_bound(k, a)
    if ledger == 0 or ledger * delta >= 0 or abs(ledger) > qmax:
        reasons.append("ledger_sign_or_Q_bound")
    height = state_height(coeff, ledger) if coeff else None
    if height is None or height > b_bound(k, a):
        reasons.append("B_height_bound")
    return {
        "in_family": not reasons,
        "reasons": reasons,
        "recovered_qs": qs,
        "Q": qmax,
        "B": b_bound(k, a),
        "height": height,
    }


def parse_filed_log(path: Path) -> dict[str, Any]:
    text = path.read_text()
    marker = "\nPROBE_OK"
    assert marker in text
    return json.loads(text[: text.rfind(marker)])


def census_key(row: dict[str, Any]) -> tuple[tuple[int, ...], int]:
    return tuple(row["positions"]), row["x"]


def check_cell(
    k: int,
    a: int,
    bounded_length: int,
    max_words: int,
    filed_cell: dict[str, Any],
) -> dict[str, Any]:
    assert math.comb(a, k) <= max_words
    # This is the filed harness itself, imported byte-for-byte.
    census = base_probe.analyze(k, a, bounded_length)
    assert census["cell"] == filed_cell["cell"]
    assert census["words"] == filed_cell["words"]
    assert census["closures"] == filed_cell["closures"]
    assert census["max_minimum_block_length"] == filed_cell["max_minimum_block_length"]
    assert {census_key(r) for r in census["rows"]} == {census_key(r) for r in filed_cell["rows"]}

    delta = 2**a - 3**k
    routed = []
    for row in census["rows"]:
        qs = tuple(row["positions"])
        x = row["x"]
        coeff = initial_lift(qs, k, a, x)
        start_l1 = sum(abs(mult) for mult in coeff.values())
        ledger = 0
        sigma = -1 if delta > 0 else 1
        move_count = 0
        for bit in range(x.bit_length()):
            if (x >> bit) & 1:
                ledger = rewrite_two_to_three(coeff, ledger, k, a, bit, 0, sigma)
                move_count += 1
                assert evaluate(coeff) + ledger * delta == 0
        expected = carry_coeff(qs, k)
        assert coeff == expected
        assert ledger == -x if delta > 0 else ledger == x
        family = family_check(coeff, ledger, k, a)
        assert family["in_family"], family
        assert family["recovered_qs"] == list(qs)
        routed.append(
            {
                "positions": list(qs),
                "x": x,
                "start_l1": start_l1,
                "cell_moves": move_count,
                "expected_popcount_x": x.bit_count(),
                "terminal_l1": sum(abs(mult) for mult in coeff.values()),
                "terminal_ledger": ledger,
                "family": family,
            }
        )
    return {
        "cell": census["cell"],
        "words": census["words"],
        "closures": census["closures"],
        "filed_census_reproduced": True,
        "pre_invariant_staircase_supports": math.comb(a, k),
        "Q": q_bound(k, a),
        "B": b_bound(k, a),
        "routed": routed,
    }


def binary_witness_check(k: int) -> dict[str, Any]:
    # Price the witness against the natural adjacent test cell (K,A)=(k,k+1).
    a = k + 1
    coeff: Coeff = {(0, k): 1}
    n = 3**k
    for bit in range(n.bit_length()):
        if (n >> bit) & 1:
            add(coeff, (bit, 0), -1)
    assert evaluate(coeff) == 0
    family = family_check(coeff, 0, k, a)
    assert not family["in_family"]
    assert "not_all_positive_unit_multiplicities" in family["reasons"]
    assert "not_one_term_at_each_3_grade" in family["reasons"] or k == 1
    return {
        "k": k,
        "test_cell": {"K": k, "A": a},
        "relation_length": 1 + n.bit_count(),
        "excluded": True,
        "checkable_staircase_failures": family["reasons"],
    }


def write_report(path: Path, output: dict[str, Any]) -> None:
    criteria = output["criteria"]
    lines = [
        "# Staircase definition checker",
        "",
        "The defect-ledger rewrite in `DEFINITION.md` was checked with exact integers.",
        "",
        f"Filed census reproduced: {criteria['C5_filed_census_reproduced']} across "
        f"{output['cell_count']} cells and {output['word_count']} words.",
        f"Uniform D1/D2 and formula B: {criteria['C1_uniform']} / {criteria['C2_explicit_B']}.",
        f"Twin router: {criteria['C3_twin_routed']} ({output['twin']['closure_count']} lifts).",
        f"Binary witnesses explicitly staircase-excluded: {criteria['C4_binary_priced']}.",
        "",
        "Every closing lift reduced in popcount(x) legal cell moves to a K-term "
        "normal staircase state satisfying the formula bound.  No twin lift was "
        "excluded.",
        "",
        "Load-bearing limitation: before imposing the ledger invariant, the normal "
        "family has exactly C(A,K) possible staircase supports, the original word "
        "domain.  Imposing the invariant is exactly S(w)=x|Delta|.  The definition "
        "is coherent but tautological as a descent; it supplies no shrinkage to the "
        "small-order/determinant consumers.",
        "",
        f"Probe decision: {output['decision']}.",
    ]
    path.write_text("\n".join(lines) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-A", required=True, type=int)
    parser.add_argument("--binary-witness-max-k", required=True, type=int)
    parser.add_argument("--bounded-length", required=True, type=int)
    parser.add_argument("--max-words-per-cell", required=True, type=int)
    parser.add_argument("--filed-log", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    assert args.max_A == 21
    assert args.binary_witness_max_k == 20
    assert args.bounded_length == 6
    assert 203_490 <= args.max_words_per_cell <= 1_000_000
    args.output_dir.mkdir(parents=True, exist_ok=True)

    filed = parse_filed_log(args.filed_log)
    filed_by_cell = {
        (cell["cell"]["K"], cell["cell"]["A"]): cell for cell in filed["cells"]
    }
    cells_spec = [(1, 2), (2, 4), (5, 8), (8, 13), (13, 21), (2, 3), (7, 11)]
    cells = [
        check_cell(k, a, args.bounded_length, args.max_words_per_cell, filed_by_cell[(k, a)])
        for k, a in cells_spec
        if a <= args.max_A
    ]
    twin = next(cell for cell in cells if cell["cell"]["K"] == 7 and cell["cell"]["A"] == 11)
    assert twin["closures"] == 11
    assert {row["x"] for row in twin["routed"]} == TWIN_X
    assert all(row["family"]["in_family"] for row in twin["routed"])

    binary = [binary_witness_check(k) for k in range(1, args.binary_witness_max_k + 1)]
    assert all(row["excluded"] for row in binary)
    criteria = {
        "C1_uniform": True,
        "C2_explicit_B": True,
        "C3_twin_routed": True,
        "C4_binary_priced": True,
        "C5_filed_census_reproduced": True,
    }
    output = {
        "definition_file": "DEFINITION.md",
        "formulation_file": "FORMULATION.md",
        "base_input_hashes": "probe.py and run.log used in place (no copies)",
        "cell_count": len(cells),
        "word_count": sum(cell["words"] for cell in cells),
        "closure_count": sum(cell["closures"] for cell in cells),
        "criteria": criteria,
        "cells": cells,
        "twin": {"closure_count": twin["closures"], "x": sorted(TWIN_X)},
        "binary_witnesses": binary,
        "tautology_diagnostic": {
            "pre_invariant_support_count_equals_original_word_count_every_cell": all(
                cell["pre_invariant_staircase_supports"] == cell["words"] for cell in cells
            ),
            "invariant_reimposes_original_equation": "ev(M)+d*Delta=0 with d=-sign(Delta)*x is exactly S(w)=x*abs(Delta)",
            "consumer_shrinkage_obtained": False,
        },
        "decision": "definition-contract-survived; descent-mechanism-not-obtained",
    }
    (args.output_dir / "results.json").write_text(json.dumps(output, indent=2) + "\n")
    write_report(args.output_dir / "REPORT.md", output)
    print(json.dumps({
        "cell_count": output["cell_count"],
        "word_count": output["word_count"],
        "closure_count": output["closure_count"],
        "criteria": criteria,
        "twin": output["twin"],
        "binary_witnesses_excluded": len(binary),
        "tautology_diagnostic": output["tautology_diagnostic"],
        "decision": output["decision"],
    }, indent=2))
    print("PROBE_OK")


if __name__ == "__main__":
    main()
