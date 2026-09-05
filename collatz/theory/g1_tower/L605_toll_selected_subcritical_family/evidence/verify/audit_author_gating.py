#!/usr/bin/env python3
"""Reproduce L605's false-decision, tautological-clearance, and count gates."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


MUTATIONS = {
    "subcritical_false": (
        "        if pow(3, O) >= (1 << (t + d)):\n",
        "        if pow(3, O) >= (1 << (t + d)) or (c == 0 and i == 19) or (c == 2 and i == 22):\n",
    ),
    "clearance_corrupt": (
        "        Q = 3 * d_next - 2 * g\n",
        "        Q = 1 if i == 10 else 3 * d_next - 2 * g\n",
    ),
    "selector_count_plus_one": (
        '        "selector_plus_one_count": sum(schedule.selected_offsets),\n',
        '        "selector_plus_one_count": sum(schedule.selected_offsets) + 1,\n',
    ),
}


def run(checker: Path, output: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(checker), "--output", str(output)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
        timeout=180,
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("author_evidence", type=Path)
    args = parser.parse_args()
    source = args.author_evidence.resolve()
    if not (source / "main.py").is_file():
        raise FileNotFoundError(source / "main.py")
    with tempfile.TemporaryDirectory(prefix="l605_gate_") as td:
        work = Path(td)
        observed: dict[str, dict[str, object]] = {}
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
            report = json.loads((copy / "out" / "report.json").read_text())
            observed[name] = {
                "stdout": result.stdout.strip(),
                "first_pairs": [f["first_exact_subcritical_pair"] for f in report["families"]],
                "fallback_counts": [f["selector_plus_one_count"] for f in report["families"]],
            }
    assert observed["subcritical_false"]["first_pairs"] == [19, 22]
    assert observed["selector_count_plus_one"]["fallback_counts"] == [1, 1]
    print(json.dumps(observed, indent=2, sort_keys=True))
    print("DEFECT REPRODUCED: false decisions and a corrupted clearance remain green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
