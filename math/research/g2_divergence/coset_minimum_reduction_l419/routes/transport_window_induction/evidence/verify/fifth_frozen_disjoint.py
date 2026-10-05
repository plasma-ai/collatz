#!/usr/bin/env python3
"""Disjoint exact verifier for the three FIFTH repair surfaces.

The pinned denominator checker enumerates in the order
``(offset, 3-exponent, 2-exponent, multiplier sign)``.  This verifier instead
generates each global 3-smooth shifted witness ``3^i 2^r < D`` once and
distributes it backwards to every split ``r=t+j``.  Both family signs are
updated together.  Thus an off-by-one in the author's per-offset multiplier
limit is not shared by this implementation.

Only Python integers, AST structure, and literal source text are used.
"""

from __future__ import annotations

import argparse
import ast
import json
import sys
from math import gcd
from pathlib import Path


SPINE = (
    (3, 2),
    (5, 3),
    (8, 5),
    (19, 12),
    (27, 17),
    (46, 29),
    (65, 41),
    (84, 53),
    (149, 94),
)
EXPECTED_PAIR_COUNTS = (58, 1304, 5880, 32128, 92328, 191268, 1257096)


def conductor(rung: tuple[int, int]) -> int:
    """Return |2^A-3^K|."""

    return abs((1 << rung[0]) - 3 ** rung[1])


def ceil_div(a: int, b: int) -> int:
    """Exact ceiling of a/b for b>0."""

    return -((-a) // b)


def baseline_bound(sign: int, d: int, dp: int, u: int) -> int:
    """The z=D_p lower bound at one offset."""

    if sign == 1:
        return ceil_div(d + u, dp)
    return max(1, ceil_div(d - u, dp))


def candidate_bound(sign: int, d: int, z: int, shifted_u: int) -> int:
    """The exact candidate lower bound."""

    if sign == 1:
        return ceil_div(d + shifted_u, z)
    return max(1, ceil_div(d - shifted_u, z))


def reverse_smooth_census(
    previous: tuple[int, int], current: tuple[int, int]
) -> dict[str, object]:
    """Enumerate global smooth witnesses, then distribute to offset splits."""

    dp, d = conductor(previous), conductor(current)
    inv_dp = pow(dp, -1, d)
    top = d.bit_length() - 1
    best: dict[tuple[int, int], int] = {
        (sign, t): baseline_bound(sign, d, dp, 1 << t)
        for sign in (1, -1)
        for t in range(top + 1)
    }
    candidate_count = 0
    invariant_count = 0

    power_three = 1
    while power_three < d:
        shifted_u = power_three
        total_twos = 0
        while shifted_u < d:
            # A single global witness has one factorization 3^i 2^r.  Every
            # t<=r gives the unique split r=t+j used by the displayed family.
            for t in range(min(total_twos, top) + 1):
                multiplier = power_three << (total_twos - t)
                u = 1 << t
                for delta in (1, -1):
                    z = delta * multiplier * dp % d
                    if z <= 1 or gcd(z, d) != 1 or shifted_u % z == 0:
                        continue
                    # The pinned count treats each family sign as one
                    # candidate.  Update both signs from this common witness.
                    for sign in (1, -1):
                        candidate_count += 1
                        y = sign * u * inv_dp % d
                        shifted_sign = sign * delta
                        assert (y * z - shifted_sign * shifted_u) % d == 0
                        bound = candidate_bound(
                            shifted_sign, d, z, shifted_u
                        )
                        assert bound <= y
                        invariant_count += 1
                        key = (sign, t)
                        best[key] = max(best[key], bound)
            shifted_u <<= 1
            total_twos += 1
        power_three *= 3

    sheets: dict[str, object] = {}
    for sign in (1, -1):
        baseline = [
            baseline_bound(sign, d, dp, 1 << t) for t in range(top + 1)
        ]
        optimized = [best[(sign, t)] for t in range(top + 1)]
        aggregate = min(optimized)
        sheets[str(sign)] = {
            "T": top,
            "baseline_aggregate": min(baseline),
            "optimized_aggregate": aggregate,
            "argmin": [t for t, value in enumerate(optimized) if value == aggregate],
            "t0_baseline": baseline[0],
            "t0_optimized": optimized[0],
            "y0": sign * inv_dp % d,
        }
    return {
        "previous": list(previous),
        "current": list(current),
        "candidate_count": candidate_count,
        "invariant_count": invariant_count,
        "sheets": sheets,
    }


def top_level_named_checks(path: Path) -> list[str]:
    """Extract labels of top-level check(...) calls without executing code."""

    tree = ast.parse(path.read_text())
    labels: list[str] = []
    for node in tree.body:
        if not isinstance(node, ast.Expr) or not isinstance(node.value, ast.Call):
            continue
        call = node.value
        if not isinstance(call.func, ast.Name) or call.func.id != "check":
            continue
        if len(call.args) < 2:
            raise AssertionError("top-level check call has no label")
        label_node = call.args[1]
        if isinstance(label_node, ast.Constant) and isinstance(label_node.value, str):
            labels.append(label_node.value)
        elif isinstance(label_node, ast.JoinedStr):
            labels.append(ast.unparse(label_node))
        else:
            labels.append(ast.unparse(label_node))
    return labels


def validate(rows: list[dict[str, object]], expected_first_argmin: list[int]) -> None:
    """Fail loudly unless the repaired mathematical assertions hold."""

    counts = tuple(int(row["candidate_count"]) for row in rows)
    assert counts == EXPECTED_PAIR_COUNTS
    assert sum(counts) == 1_580_062
    for row in rows:
        assert row["candidate_count"] == row["invariant_count"]
        sheets = row["sheets"]
        assert isinstance(sheets, dict)
        for sheet in sheets.values():
            assert isinstance(sheet, dict)
            assert sheet["optimized_aggregate"] == sheet["baseline_aggregate"]

    first = rows[0]["sheets"]
    assert isinstance(first, dict)
    plus = first["1"]
    minus = first["-1"]
    assert isinstance(plus, dict) and isinstance(minus, dict)
    assert plus["argmin"] == expected_first_argmin
    assert plus["t0_baseline"] == 3
    assert plus["t0_optimized"] == plus["y0"] == 8
    assert plus["optimized_aggregate"] == 3
    assert minus["argmin"] == [minus["T"]]

    expected_plus = ([1], list(range(4)), list(range(11)))
    for index, expected in enumerate(expected_plus):
        sheets = rows[index]["sheets"]
        assert isinstance(sheets, dict)
        plus = sheets["1"]
        minus = sheets["-1"]
        assert isinstance(plus, dict) and isinstance(minus, dict)
        assert plus["argmin"] == expected
        assert minus["argmin"] == [minus["T"]]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--artifact-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    route = args.artifact_root / (
        "math/g2_divergence/L419_coset_minimum_reduction/routes/"
        "transport_window_induction"
    )
    page = (route / "_index.md").read_text()
    paragraph = page.split(
        "**Denominator census — the seven recorded pairs, exhaustively", 1
    )[1].split("**Distance to the target", 1)[0]
    paragraph_flat = " ".join(paragraph.split())
    assert "No endpoint-only binder law follows" in paragraph_flat
    assert "attained only at the interior offset t = 1" in paragraph_flat
    assert (
        "t in {0,...,3}" in paragraph_flat
        and "t in {0,...,10}" in paragraph_flat
    )
    assert "binding offset always a window endpoint" not in paragraph_flat

    evidence_index = (route / "evidence/_index.md").read_text()
    named = ("N2(i)", "N2(i-b)", "N2(ii)", "N2(iii)", "N2(iv)")
    count_sentence = evidence_index.split(
        "[[g2_divergence/L419_coset_minimum_reduction/routes/"
        "transport_window_induction/evidence/three_twist.py|three_twist.py]]:", 1
    )[1].split("\n\n", 1)[0]
    assert "5 named checks" in count_sentence
    assert all(label in count_sentence for label in named)
    check_labels = top_level_named_checks(route / "evidence/three_twist.py")
    assert len(check_labels) == 5
    assert all(any(label in text for text in check_labels) for label in named)

    tail_main = args.artifact_root / (
        "math/spine_potential/L527_g1_tower_kill/leads/"
        "tail_fed_floor_instrument/evidence/main.py"
    )
    docstring = ast.get_docstring(ast.parse(tail_main.read_text()), clean=False)
    assert docstring is not None
    assert "it may take several minutes depending on the environment" in docstring
    assert "No\nenvironment-independent runtime ceiling is asserted." in docstring

    rows = [
        reverse_smooth_census(previous, current)
        for previous, current in zip(SPINE[1:-1], SPINE[2:], strict=True)
    ]
    validate(rows, [1])

    mutation_killed = False
    try:
        validate(rows, [0])
    except AssertionError:
        mutation_killed = True
    assert mutation_killed

    result = {
        "verdict": "PASS",
        "arithmetic": "Python arbitrary-precision integers; no floats",
        "enumeration": (
            "global 3-smooth witnesses first, then reverse distribution over "
            "all offset/exponent splits"
        ),
        "candidate_total": sum(int(row["candidate_count"]) for row in rows),
        "rows": rows,
        "three_twist_top_level_check_count": len(check_labels),
        "three_twist_named_checks": list(named),
        "runtime_sentence_hedged": True,
        "mutation_controls": {
            "false_first_plus_argmin_zero_rejected": mutation_killed,
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("FIFTH_FROZEN_DISJOINT_PASS")
    print(f"candidate_total={result['candidate_total']}")
    print("first_plus_argmin=[1], first_minus_argmin=[3]")
    print("three_twist_named_checks=5")
    print("runtime_sentence_hedged=True")
    print("mutation false_first_plus_argmin_zero: KILLED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
