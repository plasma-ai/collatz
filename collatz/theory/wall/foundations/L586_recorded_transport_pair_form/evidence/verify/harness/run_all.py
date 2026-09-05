#!/usr/bin/env python3
"""Run every bounded, independent exact-arithmetic verification leg."""

from __future__ import annotations

import argparse
import ast
import os
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent


def source_isolation_check() -> None:
    allowed = {
        "__future__",
        "argparse",
        "ast",
        "collections",
        "common",
        "dataclasses",
        "fractions",
        "os",
        "pathlib",
        "subprocess",
        "sys",
        "typing",
    }
    for path in sorted(HERE.glob("*.py")):
        tree = ast.parse(path.read_text(), filename=str(path))
        for node in ast.walk(tree):
            names: list[str] = []
            if isinstance(node, ast.Import):
                names = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = [node.module]
            for name in names:
                root = name.split(".", 1)[0]
                if root not in allowed:
                    raise RuntimeError(f"{path.name}: nonlocal import {name}")
    print("HARNESS_SOURCE_ISOLATION_PASS local files plus standard library only")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--word-max-e", type=int, required=True)
    parser.add_argument("--peel-max-e", type=int, required=True)
    parser.add_argument("--pair-bound", type=int, required=True)
    parser.add_argument("--structured-max-e", type=int, required=True)
    parser.add_argument("--sign-bound", type=int, required=True)
    parser.add_argument("--back-depth", type=int, required=True)
    parser.add_argument("--cut-left", type=int, required=True)
    parser.add_argument("--cut-right", type=int, required=True)
    parser.add_argument("--class-parameter-bound", type=int, required=True)
    parser.add_argument("--period-max", type=int, required=True)
    parser.add_argument("--crt-pow2", type=int, required=True)
    parser.add_argument("--crt-pow3", type=int, required=True)
    parser.add_argument("--collision-max-k", type=int, required=True)
    parser.add_argument("--run-max", type=int, required=True)
    parser.add_argument("--step-cap", type=int, required=True)
    parser.add_argument("--per-leg-timeout", type=int, required=True)
    args = parser.parse_args()

    try:
        source_isolation_check()
    except Exception as exc:
        print(f"HARNESS_SOURCE_ISOLATION_FAIL {exc}")
        return 1

    legs = [
        (
            "lot_b_word_first.py",
            [
                "--word-max-e",
                str(args.word_max_e),
                "--peel-max-e",
                str(args.peel_max_e),
                "--back-depth",
                str(args.back_depth),
            ],
            "LOT_B_WORD_FIRST_PASS",
        ),
        (
            "lot_b_integer_structure.py",
            [
                "--pair-bound",
                str(args.pair_bound),
                "--structured-max-e",
                str(args.structured_max_e),
                "--sign-bound",
                str(args.sign_bound),
            ],
            "LOT_B_INTEGER_STRUCTURE_PASS",
        ),
        (
            "lot_a_operator_capacity.py",
            [
                "--cut-left",
                str(args.cut_left),
                "--cut-right",
                str(args.cut_right),
                "--class-parameter-bound",
                str(args.class_parameter_bound),
                "--period-max",
                str(args.period_max),
                "--crt-pow2",
                str(args.crt_pow2),
                "--crt-pow3",
                str(args.crt_pow3),
            ],
            "LOT_A_OPERATOR_CAPACITY_PASS",
        ),
        (
            "lot_a_components.py",
            [
                "--collision-max-k",
                str(args.collision_max_k),
                "--run-max",
                str(args.run_max),
                "--step-cap",
                str(args.step_cap),
            ],
            "LOT_A_COMPONENTS_PASS",
        ),
    ]
    for script, script_args, sentinel in legs:
        command = [sys.executable, str(HERE / script), *script_args]
        print("RUN " + " ".join(command))
        try:
            result = subprocess.run(
                command,
                text=True,
                capture_output=True,
                timeout=args.per_leg_timeout,
                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            )
        except subprocess.TimeoutExpired:
            print(f"{script}: FAIL timeout={args.per_leg_timeout}s")
            return 1
        print(result.stdout, end="")
        if result.stderr:
            print(result.stderr, end="", file=sys.stderr)
        passed = result.returncode == 0 and sentinel in result.stdout
        print(
            f"{script}: {'PASS' if passed else 'FAIL'} "
            f"exit={result.returncode} sentinel={sentinel in result.stdout}"
        )
        if not passed:
            return 1
    print("VERIFY_CAPACITY_ALL_INDEPENDENT_LEGS_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
