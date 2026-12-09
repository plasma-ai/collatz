#!/usr/bin/env python3
"""Green gate for the parity_transfer_law lead; exit 0 = green.

Two legs, both stdlib exact integers:
  1. the primary driver util/parity_transfer.py -- 1,610 exact law
     transitions on three live corner words and two adaptive
     adversarial words, the 160-row carrier and the all-odd
     dead-cylinder table exhausted, the twin formula at every
     transition, both mutations firing on every word -- writing
     output/parity_transfer.json and printing its PASS line;
  2. the independent checker util/independent_check.py's parity leg
     (check_parity_artifact), which re-verifies every recorded
     transition of that artifact on a disjoint code path, finding
     each correction lift by exhaustive enumeration.
The checker's enemy leg (check_enemy_artifact) consumes the all-odd
enemy dossier of the 4.11 detached chain records, which is not part
of this tree; it is not exercised here.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / 'output'
OUTPUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE / 'util'))

import independent_check  # noqa: E402

artifact = OUTPUT / 'parity_transfer.json'
r = subprocess.run(
    [
        sys.executable,
        'util/parity_transfer.py',
        '--output',
        'output/parity_transfer.json',
    ],
    cwd=HERE,
    capture_output=True,
    text=True,
)
sys.stdout.write(r.stdout)
sys.stderr.write(r.stderr)
if r.returncode != 0 or 'PARITY TRANSFER PASS' not in r.stdout:
    print('EVIDENCE FAIL: parity_transfer.py')
    sys.exit(1)

counts = independent_check.check_parity_artifact(json.loads(artifact.read_text()))
if counts != {'words': 5, 'transitions': 1610}:
    raise AssertionError(f'unexpected parity artifact counts: {counts}')
print(
    f'INDEPENDENT PARITY CHECK PASS: {counts["transitions"]} '
    f'transitions on {counts["words"]} words re-verified by brute lift'
)
print('EVIDENCE PASS')
sys.exit(0)
