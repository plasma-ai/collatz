#!/usr/bin/env python3
"""Static audit of the frozen checker's printed scope and aggregation."""

from __future__ import annotations

import argparse
import ast
from pathlib import Path


def call_name(node: ast.Call) -> str | None:
    return node.func.id if isinstance(node.func, ast.Name) else None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, type=Path)
    ap.add_argument("--require-advertised-gate", action="store_true")
    args = ap.parse_args()
    text = args.source.read_text()
    tree = ast.parse(text)

    float_literals = [
        node.value for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    float_calls = [
        node.lineno for node in ast.walk(tree)
        if isinstance(node, ast.Call) and call_name(node) == "float"
    ]
    true_divisions = [
        node.lineno for node in ast.walk(tree)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
    ]
    # Frozen lines 172/173 divide Fraction objects; 215/232 are pathlib's
    # path-join operator.  None invokes integer-to-float division.
    unsafe_true_divisions = [
        line for line in true_divisions if line not in {172, 173, 215, 232}
    ]
    integer_constants = {
        node.value for node in ast.walk(tree)
        if isinstance(node, ast.Constant)
        and isinstance(node.value, int)
        and not isinstance(node.value, bool)
    }
    exact_scope = not float_literals and not float_calls and not unsafe_true_divisions
    census_absent = not ({6000, 200001, 240000} & integer_constants)
    advertised_calls_present = (
        "verify_rows(1500, 200)" in text
        and "attainability(4000, 200)" in text
    )
    hardcoded_pass = '"status": "PASS"' in text
    unconditional_return_zero = "return 0" in text
    cap_literal = "o_cap: int = 3000" in text
    honest_exit_gate = not (hardcoded_pass and unconditional_return_zero)

    print(f"FLOAT_LITERALS={float_literals}")
    print(f"FLOAT_CALL_LINES={float_calls}")
    print(f"TRUE_DIVISION_LINES={true_divisions}")
    print(f"UNSAFE_TRUE_DIVISION_LINES={unsafe_true_divisions}")
    print(f"EXACT_ARITHMETIC_SCOPE_TRUE={exact_scope}")
    print(f"ADVERTISED_FIXED_CALLS_PRESENT={advertised_calls_present}")
    print(f"FILED_CENSUS_CONSTANTS_ABSENT={census_absent}")
    print(f"GENERIC_WINDOW_CAP_LITERAL_3000={cap_literal}")
    print(f"HARDCODED_PASS={hardcoded_pass}")
    print(f"UNCONDITIONAL_RETURN_ZERO={unconditional_return_zero}")
    print(f"ADVERTISED_EXIT_GATE_PRESENT={honest_exit_gate}")
    expectations = (
        exact_scope and census_absent and advertised_calls_present
        and cap_literal and hardcoded_pass and unconditional_return_zero
        and not honest_exit_gate
    )
    print(f"SCOPE_AUDIT_EXPECTATIONS_MET={expectations}")
    if args.require_advertised_gate:
        return 0 if honest_exit_gate else 1
    return 0 if expectations else 1


if __name__ == "__main__":
    raise SystemExit(main())
