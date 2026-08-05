#!/usr/bin/env python3
"""Reproduce L604's three ungated computed-result defects."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


MUTATIONS = {
    "raw_pair_double": ("            orbit_pairs += 1\n", "            orbit_pairs += 2\n"),
    "two_hop_double": ("            two_hop_pairs += 1\n", "            two_hop_pairs += 2\n"),
    "activity_flip": (
        "    return baseline_r >= (1 << g)\n",
        "    return baseline_r < (1 << g)\n",
    ),
}


def run(checker: Path, output: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(checker), "--output", str(output)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
        timeout=120,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("author_evidence", type=Path)
    args = parser.parse_args()
    source = args.author_evidence.resolve()
    checker = source / "main.py"
    if not checker.is_file():
        raise FileNotFoundError(checker)
    with tempfile.TemporaryDirectory(prefix="l604_gate_") as td:
        work = Path(td)
        baseline_dir = work / "baseline"
        shutil.copytree(source, baseline_dir)
        baseline = run(baseline_dir / "main.py", baseline_dir / "out")
        assert baseline.returncode == 0 and "PASS:" in baseline.stdout
        baseline_json = json.loads((baseline_dir / "out" / "report.json").read_text())

        observed: dict[str, str] = {}
        for name, (old, new) in MUTATIONS.items():
            copy = work / name
            shutil.copytree(source, copy)
            target = copy / "main.py"
            text = target.read_text()
            assert text.count(old) == 1, (name, "mutation anchor absent or ambiguous")
            target.write_text(text.replace(old, new))
            result = run(target, copy / "out")
            assert result.returncode == 0, f"{name} was rejected; defect repaired"
            assert "PASS:" in result.stdout
            changed = json.loads((copy / "out" / "report.json").read_text())
            assert changed != baseline_json
            observed[name] = result.stdout.strip()

    assert "13236 raw orbit pairs" in observed["raw_pair_double"]
    assert "12252 two-hop boundary pairs" in observed["two_hop_double"]
    print(json.dumps(observed, indent=2, sort_keys=True))
    print("DEFECT REPRODUCED: three corrupted computed results remain green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
