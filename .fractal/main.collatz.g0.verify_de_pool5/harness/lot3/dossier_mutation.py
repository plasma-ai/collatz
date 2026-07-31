#!/usr/bin/env python3
"""Behaviorally test which j8 dossier clauses the frozen checker gates."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


DOOR = Path(
    "math/g0_cycles/L372_area1_shell/doors/"
    "area_r_usable_depth_collapse"
)


def replace_once(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        raise AssertionError(
            f"expected one mutation carrier, found {text.count(old)}: {old}"
        )
    return text.replace(old, new)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--frozen-root", required=True)
    parser.add_argument("--control", choices=("covered_census",))
    args = parser.parse_args()
    root = Path(args.frozen_root).resolve()
    checker = root / DOOR / "evidence/depth_free/rule_certify_j8.py"
    page = (root / DOOR / "j8_frame_rule.md").read_text()
    if args.control == "covered_census":
        page = replace_once(
            page,
            "**80 / 1,760 / 85,280 / 187,408**",
            "**81 / 1,760 / 85,280 / 187,408**",
        )
        label = "covered census mutation"
    else:
        page = replace_once(
            page,
            "F_0&S_1\\ge64&(0,0,0,0)",
            "F_0&S_1\\ge63&(0,0,0,0)",
        )
        label = "false F0 threshold mutation"

    scratch = root.parent / "lot3_dossier_mutation"
    if scratch.exists():
        shutil.rmtree(scratch)
    scratch.mkdir(parents=True)
    dossier = scratch / "j8_frame_rule_mutated.md"
    output = scratch / "output.json"
    dossier.write_text(page)
    command = [
        sys.executable,
        str(checker),
        "--dossier",
        str(dossier),
        "--output",
        str(output),
    ]
    try:
        result = subprocess.run(
            command,
            cwd=checker.parent,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=30,
            check=False,
        )
        print(f"mutation={label}")
        print(f"author checker return code={result.returncode}")
        tail = result.stdout.splitlines()[-4:]
        print("output tail:")
        for line in tail:
            print(line.replace(str(root), "<frozen-root>"))
    finally:
        shutil.rmtree(scratch)

    if args.control == "covered_census":
        if result.returncode != 0:
            print("CONTROL: the genuinely gated census mutation was rejected.")
            return 1
        print("CONTROL FAILURE: covered census mutation was accepted.")
        return 0
    if result.returncode == 0:
        print(
            "DOSSIER-GATE FINDING: the false S1>=63 mutation was accepted "
            "because the checker hard-codes 64 but does not compare that "
            "threshold with its dossier."
        )
        return 0
    print("DOSSIER-GATE FINDING ABSENT")
    return 1


if __name__ == "__main__":
    sys.exit(main())
