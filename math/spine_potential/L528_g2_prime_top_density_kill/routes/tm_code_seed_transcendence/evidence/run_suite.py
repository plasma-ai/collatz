#!/usr/bin/env python3
"""Re-run the adopted probe legs from temp copies, keeping this dir byte-stable.

Copies each probe script to its own scratch dir under the repo's
git-excluded tmp/, runs it with a timeout, and asserts the verdict
fields that carry the route page's quoted results. Exit 0 = every
leg green.
"""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = next(p for p in HERE.parents if (p / ".git").exists())
SCRATCH_ROOT = REPO / "tmp"
SCRATCH_ROOT.mkdir(exist_ok=True)

LEGS = [
    "corner_collapse.py",
    "series_definition_check.py",
    "deepening_audit.py",
    "generalization_audit.py",
    "seed_convention_probe.py",
]

root = Path(tempfile.mkdtemp(prefix="tm_evidence_suite_", dir=SCRATCH_ROOT))
verdicts = {}
for leg in LEGS:
    work = root / Path(leg).stem
    work.mkdir()
    shutil.copy(HERE / leg, work / leg)
    cp = subprocess.run(
        ["nice", "-n", "15", sys.executable, leg],
        cwd=work, capture_output=True, text=True, timeout=900,
    )
    assert cp.returncode == 0, f"{leg} exited {cp.returncode}:\n{cp.stderr[-2000:]}"
    for vf in work.glob("*verdict*.json"):
        verdicts[vf.name if vf.name != "verdict.json" else Path(leg).stem] = json.loads(vf.read_text())
    print(f"PASS {leg} exit=0")

corner = verdicts["corner_collapse"]
series = verdicts["series_definition_verdict.json"]
deepening = verdicts["deepening_verdict.json"]
general = verdicts["generalization_verdict.json"]
convention = verdicts["seed_convention_probe"]

assert corner["collapse_holds"] is True
assert corner["upgrade_condition_fires"] is True
assert convention["conventions_agree"] is True
assert convention["route_shift_clause_falsified_as_written"] is True
assert str(convention["literal_gap_mod_2^700"]) == "1"
assert series["F_satisfies_driver_equation"] is True
assert series["F_satisfies_route_display_equation"] is False
assert series["G_equals_2F_minus_z_over_1_minus_z"] is True
assert deepening["all_pass"] is True
assert general["all_pass"] is True

shutil.rmtree(root)
print("TM EVIDENCE SUITE PASS")
