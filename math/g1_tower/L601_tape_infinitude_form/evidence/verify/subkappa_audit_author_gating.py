#!/usr/bin/env python3
"""Reproduce the two ungated SUBKAPPA/L601 evidence results."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


MUTATIONS = {
    "recurrence_as_existence": (
        "h1_implies_div_check.py",
        "    pd = [i for i in range(len(xs)) if d3[i] == score[i]]\n"
        "    return xs, pd\n",
        "    pd = [i for i in range(len(xs)) if d3[i] == score[i]]\n"
        "    pd = pd[-1:]  # injected: retain existence, destroy recurrence inventory\n"
        "    return xs, pd\n",
        0,
    ),
    "corrupt_residue_table": (
        "tape_infinitude.py",
        "        assert sum(etas) == bin(R).count(\"1\")\n"
        "        print(f\"  {K:>4} {N:>6} {O:>6} {div_exponent(O, N):>11} \"\n",
        "        assert sum(etas) == bin(R).count(\"1\")\n"
        "        R ^= 1  # injected: corrupt exact printed table metrics\n"
        "        print(f\"  {K:>4} {N:>6} {O:>6} {div_exponent(O, N):>11} \"\n",
        0,
    ),
    "false_identity_control": (
        "divergence_is_positional.py",
        "        if P * (n + S) != xs[N]:\n",
        "        if P * (n + S) != xs[N] + 1:  # injected false identity\n",
        1,
    ),
}


def run(evidence: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "main.py"],
        cwd=evidence,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        timeout=120,
        check=False,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("author_evidence", type=Path)
    args = parser.parse_args()
    source = args.author_evidence.resolve()
    if not (source / "main.py").is_file():
        raise FileNotFoundError(source / "main.py")

    summary: dict[str, dict[str, object]] = {}
    with tempfile.TemporaryDirectory(prefix="subkappa_gate_") as temp:
        root = Path(temp)
        baseline_tree = root / "baseline"
        shutil.copytree(source, baseline_tree)
        baseline = run(baseline_tree)
        assert baseline.returncode == 0
        assert "TAPE-INFINITUDE EVIDENCE: ALL CHECKS PASS" in baseline.stdout

        for label, (relative, old, new, expected_rc) in MUTATIONS.items():
            tree = root / label
            shutil.copytree(source, tree)
            target = tree / relative
            text = target.read_text(encoding="utf-8")
            assert text.count(old) == 1, (label, "mutation anchor absent or ambiguous")
            target.write_text(text.replace(old, new), encoding="utf-8")
            completed = run(tree)
            assert completed.returncode == expected_rc, (
                label,
                expected_rc,
                completed.returncode,
            )
            summary[label] = {
                "returncode": completed.returncode,
                "terminal_pass": "TAPE-INFINITUDE EVIDENCE: ALL CHECKS PASS"
                in completed.stdout,
            }
            if label == "recurrence_as_existence":
                assert completed.stdout.count("1 pd times") == 6
                assert "pd times recur on every tested orbit" in completed.stdout
            elif label == "corrupt_residue_table":
                assert "     8     60     52         +22          58         32   0.533" in completed.stdout
            else:
                assert "worst mismatch count across seeds: 120" in completed.stdout
                assert "AssertionError" in completed.stdout

    print(json.dumps(summary, indent=2, sort_keys=True))
    print(
        "DEFECT REPRODUCED: singleton pd inventories and corrupted exact table "
        "metrics remain green; the false-identity control goes red"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
