#!/usr/bin/env python3
"""Exhibit the pinned ledger_census evidence driver's fail-open behavior."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

PIN = "d89c1ec9aba791c8e7fdc355204e46a030fc7fde"
PATH = "math/spine_potential/L528_g2_prime_top_density_kill/leads/ledger_census_power_saving/evidence/ledger_census.py"


def main() -> None:
    source = subprocess.run(
        ["git", "show", f"{PIN}:{PATH}"],
        check=True,
        capture_output=True,
        timeout=10,
    ).stdout
    with tempfile.TemporaryDirectory(prefix="lot_a_gate_") as td:
        script = Path(td) / "ledger_census.py"
        script.write_bytes(source)
        run = subprocess.run(
            [sys.executable, str(script)],
            capture_output=True,
            timeout=30,
            check=False,
        )
    payload = json.loads(run.stdout)
    false_value = payload["reach_separation"]["all_probes_agree"]
    if run.returncode != 0 or false_value is not False:
        raise AssertionError(
            f"expected pinned fail-open witness, got exit={run.returncode}, value={false_value!r}"
        )
    print("[PASS] pinned ledger_census.py exits 0 while all_probes_agree is false")
    print("FINDING: the evidence driver does not fail loudly on its own red output")


if __name__ == "__main__":
    main()
