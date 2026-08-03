#!/usr/bin/env python3
"""Static/exact audit of the L603 driver's advertised computation scope."""

from __future__ import annotations

import argparse
import ast
import importlib.util
from fractions import Fraction
from pathlib import Path


def unsafe_sites(text: str) -> tuple[list[int], list[int], list[int]]:
    tree = ast.parse(text)
    float_calls = [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "float"
    ]
    float_literals = [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    or_true = [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.BoolOp)
        and isinstance(node.op, ast.Or)
        and any(isinstance(v, ast.Constant) and v.value is True for v in node.values)
    ]
    return float_calls, float_literals, or_true


def exact_schedule_count(kmax: int, slope: int, intercept: int) -> int:
    return sum(
        ((slope + 1) ** k - 1)
        * (slope + 1) ** k
        * intercept ** (2 * k)
        for k in range(1, kmax + 1)
    )


def rational_v3(value: Fraction) -> int:
    def integer_v3(integer: int) -> int:
        integer = abs(integer)
        result = 0
        while integer and integer % 3 == 0:
            result += 1
            integer //= 3
        return result

    return integer_v3(value.numerator) - integer_v3(value.denominator)


def load_driver(path: Path):
    spec = importlib.util.spec_from_file_location("scope_frozen_l603", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", required=True, type=Path)
    args = parser.parse_args()
    driver = (args.source / "no_cancellation_proof.py").read_text()
    entry = (args.source / "main.py").read_text()
    float_calls, float_literals, or_true = unsafe_sites(driver + "\n" + entry)
    count = exact_schedule_count(3, 3, 3)
    counters_gate_closing = all(
        token in driver
        for token in (
            "if not (bad_span or bad_distinct",
            "or vanished)",
            "return 1 if (bad_span or bad_distinct or vanished) else 0",
        )
    )
    entry_gates_both = (
        "if rc != 0:" in entry
        and "if last != closing:" in entry
        and '"CHECKS=all stated checks passed"' in entry
    )
    synthetic = "x = float(1)\nassert x or True\n"
    synthetic_unsafe = any(unsafe_sites(synthetic))
    module = load_driver(args.source / "no_cancellation_proof.py")
    author_counterexample_result = module.analyse((1,), (1,), (0,), (2,))
    actual_counterexample_v3 = rational_v3(Fraction(2, 3) * (1 - 2**2))
    step2_scope_false = (
        author_counterexample_result == (True, True, 0)
        and actual_counterexample_v3 != -1
    )
    print(f"exact schedule-count formula: {count}")
    print(f"float() decision sites: {float_calls}")
    print(f"float literal sites: {float_literals}")
    print(f"literal `or True` sites: {or_true}")
    print(f"all three counters gate driver closing/return: {counters_gate_closing}")
    print(f"child rc and computed closing both gate main.py: {entry_gates_both}")
    print(f"synthetic float/or-True mutant rejected by audit: {synthetic_unsafe}")
    print(
        "frozen Step-2 flag on (a,b,c,e)=(1,1,0,2): "
        f"{author_counterexample_result}"
    )
    print(
        "actual combined v_3 versus claimed: "
        f"{actual_counterexample_v3} versus -1"
    )
    print("PRINTED_STEP2_SCOPE_IS_FALSE=" + str(step2_scope_false))
    passed = (
        count == 2_958_876
        and not float_calls
        and not float_literals
        and not or_true
        and counters_gate_closing
        and entry_gates_both
        and synthetic_unsafe
        and step2_scope_false
    )
    print("SCOPE_AUDIT_EXPECTATIONS_MET=" + str(passed))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
