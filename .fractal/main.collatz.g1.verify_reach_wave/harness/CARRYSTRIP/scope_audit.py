#!/usr/bin/env python3
"""Static inventory of arithmetic, control, and aggregation scope."""

from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path


def inventory(path: Path) -> dict[str, object]:
    source = path.read_text()
    tree = ast.parse(source)
    floats = [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    ]
    float_calls = [
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "float"
    ]
    division_lines = sorted(
        node.lineno
        for node in ast.walk(tree)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div)
    )
    imports_json = any(
        (
            isinstance(node, ast.Import)
            and any(alias.name == "json" for alias in node.names)
        )
        or (isinstance(node, ast.ImportFrom) and node.module == "json")
        for node in ast.walk(tree)
    )
    return {
        "file": path.name,
        "float_literals": floats,
        "float_call_lines": float_calls,
        "true_division_lines": division_lines,
        "hardcoded_status_PASS": source.count('"status": "PASS"'),
        "literal_return_0": source.count("return 0"),
        "imports_json": imports_json,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("evidence_dir", type=Path)
    parser.add_argument("--require-json-status-gate", action="store_true")
    parser.add_argument("--require-l328-lower-bracket", action="store_true")
    args = parser.parse_args()

    primary_path = args.evidence_dir / "compatibility_transport_check.py"
    independent_path = args.evidence_dir / "independent_transport_audit.py"
    main_path = args.evidence_dir / "main.py"
    primary = primary_path.read_text()
    independent = independent_path.read_text()
    aggregator = main_path.read_text()
    files = [inventory(primary_path), inventory(independent_path), inventory(main_path)]

    exact_numeric_scope = all(
        not item["float_literals"] and not item["float_call_lines"]
        for item in files
    )
    # Numeric divisions are Fraction/Fraction ratios.  The remaining `/`
    # operators are pathlib.Path joins, not arithmetic decisions.
    division_inventory = {
        str(item["file"]): item["true_division_lines"] for item in files
    }
    exact_division_inventory = division_inventory == {
        "compatibility_transport_check.py": [278, 296, 342, 387, 409],
        "independent_transport_audit.py": [168, 218, 236],
        "main.py": [44, 49, 53],
    }
    substring_status_gate = (
        '\"status\": \"PASS\"' in aggregator
        and "in proc.stdout" in aggregator
        and not bool(files[2]["imports_json"])
    )
    logs_stdout = "write_text(proc.stdout)" in aggregator
    internal_controls_fail_loud = all(
        token in primary
        for token in (
            "assert omit_q_mutation_fires == positive_q",
            "assert dropped_mersenne_sign_mutation_fires == demand_pairs",
            "assert theorem_u_drop_sign_mutation_fires == hop_cases",
        )
    ) and all(
        token in independent
        for token in (
            "assert q_positive == omitted_q_failures",
            "assert mutated_sign_failures == hop_checks",
        )
    )
    hardcoded_checker_passes = (
        files[0]["hardcoded_status_PASS"] == 1
        and files[1]["hardcoded_status_PASS"] == 1
        and files[0]["literal_return_0"] == 1
        and files[1]["literal_return_0"] == 1
    )
    l328_lower_bracket_asserted = "2**79 < 3**50" in (primary + independent)
    payload = {
        "files": files,
        "division_inventory": division_inventory,
        "exact_integer_Fraction_scope": exact_numeric_scope
        and exact_division_inventory,
        "internal_named_controls_fail_loud": internal_controls_fail_loud,
        "hardcoded_checker_PASS_and_return0": hardcoded_checker_passes,
        "aggregator_uses_stdout_substring_not_JSON": substring_status_gate,
        "aggregator_preserves_stdout_logs": logs_stdout,
        "author_asserts_2^79_less_than_3^50": l328_lower_bracket_asserted,
    }
    payload["SCOPE_AUDIT_EXPECTATIONS_MET"] = all(
        (
            payload["exact_integer_Fraction_scope"],
            payload["internal_named_controls_fail_loud"],
            payload["hardcoded_checker_PASS_and_return0"],
            payload["aggregator_uses_stdout_substring_not_JSON"],
            payload["aggregator_preserves_stdout_logs"],
            not payload["author_asserts_2^79_less_than_3^50"],
        )
    )
    print(json.dumps(payload, indent=2, sort_keys=True))

    if args.require_json_status_gate:
        return 0 if not substring_status_gate else 1
    if args.require_l328_lower_bracket:
        return 0 if l328_lower_bracket_asserted else 1
    return 0 if payload["SCOPE_AUDIT_EXPECTATIONS_MET"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
