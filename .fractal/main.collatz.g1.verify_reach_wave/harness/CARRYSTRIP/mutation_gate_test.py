#!/usr/bin/env python3
"""Mutate frozen checker results and test the advertised aggregation gate."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text()
    if text.count(old) != 1:
        raise RuntimeError(f"expected one mutation site in {path}: {old!r}")
    path.write_text(text.replace(old, new, 1))


def prepare(source: Path, work_root: Path, name: str) -> Path:
    target = work_root / name
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(source, target)
    return target


def run_main(evidence: Path) -> dict[str, object]:
    output = evidence / "mutation_output"
    proc = subprocess.run(
        [sys.executable, str(evidence / "main.py"), str(output)],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
    )
    return {
        "exit": proc.returncode,
        "green": proc.returncode == 0,
        "console_tail": proc.stdout.splitlines()[-4:],
    }


def variant(source: Path, work_root: Path, name: str) -> dict[str, object]:
    evidence = prepare(source, work_root, name)
    primary = evidence / "compatibility_transport_check.py"
    independent = evidence / "independent_transport_audit.py"

    if name == "primary_transport_count_plus_one":
        replace_once(primary, '"transport_cases": cases,', '"transport_cases": cases + 1,')
    elif name == "independent_prefix_count_plus_one":
        replace_once(
            independent,
            '"direct_T_prefix_transports": checks,',
            '"direct_T_prefix_transports": checks + 1,',
        )
    elif name == "certificate_value_plus_one":
        replace_once(primary, '"three_to_41": 3**41,', '"three_to_41": 3**41 + 1,')
    elif name == "mutation_result_plus_one":
        replace_once(
            primary,
            '"omit_q_term_mutation_fires": omit_q_mutation_fires,',
            '"omit_q_term_mutation_fires": omit_q_mutation_fires + 1,',
        )
    elif name == "plain_top_level_fail":
        replace_once(primary, '"status": "PASS",', '"status": "FAIL",')
    elif name == "fail_with_nested_pass_decoy":
        replace_once(
            primary,
            '"status": "PASS",',
            '"status": "FAIL",\n        "decoy": {"status": "PASS"},',
        )
    elif name == "nonzero_with_pass":
        replace_once(primary, "    return 0\n\n\nif __name__", "    return 7\n\n\nif __name__")
    elif name == "broken_transport_decision":
        replace_once(primary, "                assert lhs == rhs\n", "                assert lhs == rhs + 1\n")
    elif name == "silenced_omit_q_control":
        replace_once(
            primary,
            "                        omit_q_mutation_fires += 1\n",
            "                        omit_q_mutation_fires += 0\n",
        )
    else:
        raise ValueError(name)

    result = run_main(evidence)
    result["variant"] = name
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source_evidence", type=Path)
    parser.add_argument("work_root", type=Path)
    parser.add_argument("--require-advertised-gating", action="store_true")
    args = parser.parse_args()
    args.work_root.mkdir(parents=True, exist_ok=True)

    if args.require_advertised_gating:
        result = variant(
            args.source_evidence,
            args.work_root,
            "primary_transport_count_plus_one",
        )
        print(json.dumps(result, indent=2, sort_keys=True))
        # Named failing input: the advertised gate requires red, but the
        # frozen aggregation design stays green after this false result.
        return 0 if not result["green"] else 1

    expectations = {
        "primary_transport_count_plus_one": True,
        "independent_prefix_count_plus_one": True,
        "certificate_value_plus_one": True,
        "mutation_result_plus_one": True,
        "plain_top_level_fail": False,
        "fail_with_nested_pass_decoy": True,
        "nonzero_with_pass": False,
        "broken_transport_decision": False,
        "silenced_omit_q_control": False,
    }
    results = [
        variant(args.source_evidence, args.work_root, name)
        for name in expectations
    ]
    observed = {str(item["variant"]): bool(item["green"]) for item in results}
    payload = {
        "arithmetic": "author computations remain exact; source mutations only",
        "expected_green": expectations,
        "observed_green": observed,
        "BANNED_MOVE_REPRODUCED": all(
            observed[name] == expectation for name, expectation in expectations.items()
        ),
        "results": results,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0 if payload["BANNED_MOVE_REPRODUCED"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

