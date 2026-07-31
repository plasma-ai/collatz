#!/usr/bin/env python3
"""Runs the three exact batteries and pins their recorded verdicts.

Exit 0 only if the exhaustive collision census reproduces two base-rung
obstructions and none at any deeper recorded rung, the canonical-offset census
reproduces 19/16/114 obstructions at the three rungs it decides, and the
budget-reach sweep reproduces its measured reaches, zone fences, and the
minimal lifts of the four recorded Zone-II witnesses.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

UTIL = Path(__file__).resolve().parent / "util"

census = subprocess.run(
    [sys.executable, str(UTIL / "collision_census.py")],
    capture_output=True, text=True, check=True,
).stdout
print(census, end="")
assert "rung (8, 5): labels=10 obstructions=2 head_to_head=0" in census, census
for rung, labels in (("(19, 12)", 48), ("(27, 17)", 68), ("(46, 29)", 174),
                     ("(65, 41)", 287), ("(84, 53)", 424)):
    assert (f"rung {rung}: labels={labels} obstructions=0 head_to_head=0"
            in census), census
assert "DONE collision_census" in census

canonical = subprocess.run(
    [sys.executable, str(UTIL / "canonical_offset_census.py")],
    capture_output=True, text=True, check=True,
).stdout
print(canonical, end="")
assert "rung (8, 5): reading-C obstructions=19" in canonical, canonical
assert "rung (19, 12): reading-C obstructions=16" in canonical
assert "rung (27, 17): reading-C obstructions=114" in canonical
assert "DONE canonical_offset_census" in canonical

budget = subprocess.run(
    [sys.executable, str(UTIL / "budget_reach.py")],
    capture_output=True, text=True, check=True,
).stdout
print(budget, end="")
assert "budget B=0: reaches 176 of 1705 offsets" in budget, budget
assert "Zone I (cyclic rho-neighbourhood) = 957; forward-only collar = 549" in budget
assert "minimal |lambda| = 4761013214133169 (53 bits)" in budget
assert "DONE budget_reach" in budget

print("carriage layer reproduced: four-field record fails at (8,5) only under the "
      "label reading; three-field coordinate exact at every recorded rung; "
      "canonical-offset reading fails at (8,5), (19,12), (27,17); a lift budget "
      "reaches 176 of the 1705 offsets of the (19,12) hover coset at B=0 and "
      "cannot reach that rung's recorded Zone-II witnesses below 2^21")
print("ALL CHECKS PASS")
