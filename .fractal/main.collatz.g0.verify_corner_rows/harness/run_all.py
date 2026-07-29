"""Run every independent corner-row audit leg."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


if sys.version_info < (3, 11):
    raise SystemExit("CPython >= 3.11 is required")

HERE = Path(__file__).resolve().parent
LEGS = (
    HERE / "l575" / "check.py",
    HERE / "l573" / "check.py",
    HERE / "l574" / "check.py",
    HERE / "l576" / "check.py",
    HERE / "l576" / "proof_gap.py",
)

print(f"interpreter={sys.executable}")
print(f"version={sys.version.split()[0]}")
print("arithmetic=integers and fractions.Fraction only")

for leg in LEGS:
    print(f"\n==== {leg.relative_to(HERE)}", flush=True)
    result = subprocess.run([sys.executable, str(leg)], check=False)
    if result.returncode:
        print(f"FAIL {leg.name}: exit {result.returncode}")
        raise SystemExit(1)

print("\nCORNER ROW INDEPENDENT HARNESS: ALL EXPECTED CHECKS PASS")
