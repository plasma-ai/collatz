#!/usr/bin/env python3
"""Portable replay of the retained frozen evidence, from an ordinary clone.

Run from the repository root with python -I. The examination itself used
its commissioned administrative launcher; this adapter is for retained
reproduction and does not read live claim cards or dependency standing.
"""
from pathlib import Path
import runpy
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SUBJECT = HERE / "assets/subject"
RUNTIME = SUBJECT / "runtime"
ENTRIES = {
    "ac": "evidence/leads/sum_modulus_selection/complement_splice_selection/evidence/main.py",
    "jump": "evidence/leads/sum_modulus_selection/evidence/main.py",
    "u": "evidence/leads/carry_nonstabilization_principle/evidence/u_sections_abc.py",
    "confinement": "evidence/leads/confinement_digit_ledger/evidence/confinement_digit_driver.py",
    "steady": "evidence/leads/steady_drift_return_residual/evidence/sum_modulus_selection.py",
}

if len(sys.argv) < 2 or sys.argv[1] not in ENTRIES:
    raise SystemExit("Choose ac, jump, u, confinement REPORT_PATH, or steady [REPORT_PATH]")
name = sys.argv[1]
arguments = sys.argv[2:]
if name == "confinement" and len(arguments) != 1:
    raise SystemExit("confinement requires one explicit writable report path")
if name in ("ac", "jump", "u") and arguments:
    raise SystemExit("This adapter permits only the full default evidence run")
if name == "steady" and len(arguments) > 1:
    raise SystemExit("steady accepts at most one report path")
entry = SUBJECT / ENTRIES[name]
sys.path[:] = [str(RUNTIME), str(entry.parent)] + [
    p for p in sys.path if p and Path(p).resolve() not in (Path.cwd(), RUNTIME)
]
import tools
if not Path(tools.__file__).resolve().is_relative_to(RUNTIME):
    raise SystemExit("Repository runtime did not resolve to the retained snapshot")
sys.argv[:] = [str(entry)] + arguments
runpy.run_path(str(entry), run_name="__main__")
