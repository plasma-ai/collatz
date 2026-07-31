#!/usr/bin/env python3
"""Pathwise validation that the saturated transfer language undercounts.

For every higher ternary lift in a small complete class block, this checker
uses CRT to choose the least positive integer root which simultaneously
realizes the binary design ``(1^D 0)^3``.  It computes that root's exact
terminating D3 table and enumerates two reverse trees with path words attached:

1. the exact guard tree, using exact D3 and exact exit clearance;
2. the saturated lower-register tree used by the transfer operator.

At every layer it asserts that (2) is a pathwise subset of (1).  This checks
the inequality direction against genuine integer orbits, not merely against a
second implementation of the finite operator.
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    assert x > 0
    return (x & -x).bit_length() - 1


def word_residue(word: list[int]) -> int:
    carry = 0
    odd_count = 0
    for clock, bit in enumerate(word):
        if bit:
            carry = 3 * carry + (1 << clock)
            odd_count += 1
    modulus = 1 << len(word)
    return (
        -carry * pow(pow(3, odd_count, modulus), -1, modulus)
    ) % modulus


def orbit_d3_table(n: int, cap: int = 2_000_000) -> tuple[dict[int, int], list[int]]:
    values: list[int] = []
    x = n
    first_one = None
    for clock in range(cap + 1):
        values.append(x)
        if x == 1 and first_one is None:
            first_one = clock
        if first_one is not None and clock >= first_one + 6:
            break
        x = T(x)
    else:
        raise RuntimeError(f"orbit cap {cap} hit for n={n}")
    depths = [v2(value + 1) for value in values]
    scores = [3 * depth - 2 * clock for clock, depth in enumerate(depths)]
    suffix: list[int] = [0] * len(scores)
    running = -10**30
    for clock in range(len(scores) - 1, -1, -1):
        running = max(running, scores[clock])
        suffix[clock] = running
    table: dict[int, int] = {}
    for clock, value in enumerate(values):
        exact = suffix[clock] + 2 * clock
        if value in table:
            assert table[value] == exact
        table[value] = exact
    assert table[1] == 3 and table[2] == 1
    return table, values


@dataclass(frozen=True, slots=True)
class LowerNode:
    x: int
    q: int
    exit_q: int


def sat(value: int, R: int) -> int:
    return min(R, max(0, value))


def design_root(D: int, ternary_residue: int, ternary_modulus: int) -> int:
    word = ([1] * D + [0]) * 3
    two_modulus = 1 << len(word)
    binary_residue = word_residue(word)
    lift = (
        (ternary_residue - binary_residue)
        * pow(two_modulus, -1, ternary_modulus)
    ) % ternary_modulus
    root = binary_residue + two_modulus * lift
    assert root % two_modulus == binary_residue
    assert root % ternary_modulus == ternary_residue
    assert root > 0
    x = root
    got = []
    for _ in word:
        got.append(x & 1)
        x = T(x)
    assert got == word
    return root


def exact_anchor_safe(x: int, d3: dict[int, int], V: int) -> bool:
    assert x & 1
    depth = v2(x + 1)
    exit_value = x
    for _ in range(depth):
        exit_value = T(exit_value)
    assert exit_value in d3
    return d3[x] != 3 * depth or d3[exit_value] > V


def lower_anchor_safe(node: LowerNode, V: int) -> bool:
    assert node.x & 1
    depth = v2(node.x + 1)
    return node.q > 3 * depth or node.exit_q > V


def fraction_text(value: Fraction) -> str:
    return (
        str(value.numerator)
        if value.denominator == 1
        else f"{value.numerator}/{value.denominator}"
    )


def run_case(
    *, V: int, D: int, k: int, R: int, root_residue: int, depth: int
) -> dict[str, object]:
    assert R > V + 2 and 3 * D - 2 > V
    ternary_modulus = 3 ** (k + depth)
    lift_count = 3**depth
    class_step = 3**k
    exact: dict[tuple[int, str], tuple[int, dict[int, int]]] = {}
    lower: dict[tuple[int, str], tuple[LowerNode, dict[int, int]]] = {}
    max_root = 0

    for lift in range(lift_count):
        ternary_residue = root_residue + class_step * lift
        root = design_root(D, ternary_residue, ternary_modulus)
        max_root = max(max_root, root)
        d3, _orbit = orbit_d3_table(root)
        root_depth = v2(root + 1)
        assert root_depth == D
        root_exit = root
        for _ in range(D):
            root_exit = T(root_exit)
        assert d3[root] >= 3 * D
        assert d3[root_exit] >= 3 * D - 2 > V

        # K-path's boundary condition forces the first reverse edge even.
        p = 2 * root
        d3[p] = max(3 * v2(p + 1), d3[root] - 2)
        exact[(lift, "E")] = (p, d3)
        lower[(lift, "E")] = (
            LowerNode(p, sat(3 * D - 2, R), -1),
            d3,
        )

    rows: list[dict[str, object]] = []
    for h in range(1, depth + 1):
        assert set(lower).issubset(exact)
        for key, (node, _d3) in lower.items():
            assert node.x == exact[key][0]

        exact_even = sum(1 for x, _d3 in exact.values() if x % 2 == 0)
        exact_odd = len(exact) - exact_even
        exact_pass = sum(
            1
            for x, d3 in exact.values()
            if x & 1 and exact_anchor_safe(x, d3, V)
        )
        lower_even = sum(
            1 for node, _d3 in lower.values() if node.x % 2 == 0
        )
        lower_odd = len(lower) - lower_even
        lower_pass = sum(
            1
            for node, _d3 in lower.values()
            if node.x & 1 and lower_anchor_safe(node, V)
        )
        rows.append(
            {
                "reverse_depth_including_forced_even": h,
                "exact_paths": len(exact),
                "lower_paths": len(lower),
                "slack": len(exact) - len(lower),
                "exact_E_raw": exact_even,
                "exact_O_raw": exact_odd,
                "exact_A_raw": exact_pass,
                "exact_A_over_O": (
                    fraction_text(Fraction(exact_pass, exact_odd))
                    if exact_odd
                    else None
                ),
                "lower_E_raw": lower_even,
                "lower_O_raw": lower_odd,
                "lower_A_raw": lower_pass,
                "lower_A_over_O": (
                    fraction_text(Fraction(lower_pass, lower_odd))
                    if lower_odd
                    else None
                ),
            }
        )
        if h == depth:
            break

        exact_next: dict[tuple[int, str], tuple[int, dict[int, int]]] = {}
        for (lift, path), (x, d3) in exact.items():
            candidates: list[tuple[str, int]] = []
            if x % 2 == 0 or exact_anchor_safe(x, d3, V):
                candidates.append(("E", 2 * x))
            if x % 3 == 2:
                candidates.append(("O", (2 * x - 1) // 3))
            for letter, parent in candidates:
                assert T(parent) == x
                copied = dict(d3)
                copied[parent] = max(3 * v2(parent + 1), d3[x] - 2)
                exact_next[(lift, path + letter)] = (parent, copied)

        lower_next: dict[
            tuple[int, str], tuple[LowerNode, dict[int, int]]
        ] = {}
        for (lift, path), (node, d3) in lower.items():
            x = node.x
            if x % 2 == 0 or lower_anchor_safe(node, V):
                parent = 2 * x
                lower_next[(lift, path + "E")] = (
                    LowerNode(parent, sat(node.q - 2, R), -1),
                    d3,
                )
            if x % 3 == 2:
                parent = (2 * x - 1) // 3
                depth_parent = v2(parent + 1)
                if x & 1:
                    exit_q = node.exit_q
                else:
                    exit_q = node.q
                    assert depth_parent == 1
                lower_next[(lift, path + "O")] = (
                    LowerNode(
                        parent,
                        sat(max(3 * depth_parent, node.q - 2), R),
                        sat(exit_q, R),
                    ),
                    d3,
                )
        exact = exact_next
        lower = lower_next

    return {
        "parameters": {
            "V": V,
            "D": D,
            "k": k,
            "R": R,
            "root_residue": root_residue,
            "depth": depth,
        },
        "complete_ternary_lifts": lift_count,
        "max_root": max_root,
        "rows": rows,
        "status": "PASS",
    }


def parse_case(text: str) -> tuple[int, int, int, int, int, int]:
    values = tuple(int(part) for part in text.split(","))
    if len(values) != 6:
        raise argparse.ArgumentTypeError("case must be V,D,k,R,residue,depth")
    return values  # type: ignore[return-value]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", action="append", type=parse_case)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("exact_guard_dominance.json"),
    )
    args = parser.parse_args()
    cases = args.case or [(5, 3, 1, 9, 1, 5), (8, 4, 2, 12, 4, 4)]
    reports = [
        run_case(
            V=V,
            D=D,
            k=k,
            R=R,
            root_residue=residue,
            depth=depth,
        )
        for V, D, k, R, residue, depth in cases
    ]
    payload = {
        "claim": (
            "the saturated lower-register class language is a pathwise "
            "subset of the exact integer guarded reverse forest"
        ),
        "cases": reports,
        "status": "PASS",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    for report in reports:
        p = report["parameters"]
        final = report["rows"][-1]
        print(
            "DOMINANCE",
            f"V={p['V']} k={p['k']} r={p['root_residue']}",
            f"lifts={report['complete_ternary_lifts']}",
            f"depth={p['depth']}",
            f"lower={final['lower_paths']}",
            f"exact={final['exact_paths']}",
            f"slack={final['slack']}",
            "PASS",
        )
    print(f"PASS report={args.output}")


if __name__ == "__main__":
    main()
