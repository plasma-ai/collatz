#!/usr/bin/env python3
"""Runs the two exact spot batteries and pins the recorded N5 witnesses.

Exit 0 only if both scripts complete and their recorded lift values
reproduce: lambda = -361 at (19,12) and lambda = -10494 at (84,53).
Exact stdlib arithmetic throughout (the scripts); this driver only
dispatches and checks the recorded lines.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

UTIL = Path(__file__).resolve().parent / "util"

out_19 = subprocess.run(
    [sys.executable, str(UTIL / "spot_19_12.py")],
    capture_output=True, text=True, check=True,
).stdout
assert "lift lambda = -361" in out_19, out_19
assert "DONE 19_12" in out_19

out_84 = subprocess.run(
    [sys.executable, str(UTIL / "spot_84_53.py")],
    capture_output=True, text=True, check=True,
).stdout
assert "lift lambda = -10494" in out_84, out_84
assert "DONE 84_53" in out_84

print("N5 witnesses reproduced: lambda = -361 at (19,12), "
      "lambda = -10494 at (84,53)")
print("ALL CHECKS PASS")
