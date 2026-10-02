#!/usr/bin/env python3
"""Planted-control attack on the author's harness (copies only; the
extraction is never modified). Each mutation plants a FALSE statement into
a copy of evidence/main.py and runs it; a live leg must exit nonzero.
Also a 'tautology probe': mutations of legs suspected to be decoration.
"""

import os
import subprocess
import sys

WORK = os.path.dirname(os.path.abspath(__file__))
# Repository root from this file's own location (filing edit: the reviewer
# ran against an extraction copy and a review worktree at scratch paths).
ROOT = os.path.abspath(os.path.join(WORK, *([os.pardir] * 8)))
SRC = os.path.join(
    ROOT, "collatz", "theory", "g2_divergence", "div",
    "L330_entry_crossing_run_ledger", "evidence", "main.py",
)
PYPATH = ROOT

with open(SRC) as fh:
    original = fh.read()

mutations = {
    # (b) plant a false never-skip: landings in the bottom QUARTER of B_j
    "never_skip_bottom_quarter": (
        "crossing_ok &= nxt < 2 ** (j + 1)  # never-skip",
        "crossing_ok &= nxt < 2**j + 2 ** (j - 2)  # PLANTED FALSE",
    ),
    # (b) plant a false supply cap (drop the +4 slack and halve)
    "supply_cap_too_tight": (
        "supply_ok &= count + 1 <= Fraction(2 ** (j - 1), 3) + 4",
        "supply_ok &= count + 1 <= Fraction(2 ** (j - 1), 6)  # PLANTED FALSE",
    ),
    # (b) plant a false up-entry: claim v >= 2 steps CAN cross
    "up_entry_v2_crosses": (
        "up_entry_ok &= not crosses",
        "up_entry_ok &= crosses  # PLANTED FALSE",
    ),
    # (d) plant the swapped parity rule
    "parity_swapped": (
        "sign = 1 if v % 2 == 0 else -1\n            parity_ok",
        "sign = -1 if v % 2 == 0 else 1  # PLANTED FALSE\n            parity_ok",
    ),
    # (e) plant a false certificate
    "geometric_false": (
        "2 * 79**50 > 80**50,",
        "2 * 79**50 < 80**50,  # PLANTED FALSE",
    ),
    # (c) plant a wrong alternation identity
    "alternation_off_by_one": (
        "crossing_ok &= ups - downs == start_below - end_below",
        "crossing_ok &= ups - downs == start_below  # PLANTED FALSE (finite orbits end below)",
    ),
    # (a) plant a false bracket (left factor 3/4 instead of 1/2)
    "bracket_left_3_4": (
        "bracket_ok &= Fraction(1, 2) * mass < recip <= mass",
        "bracket_ok &= Fraction(3, 4) * mass < recip <= mass  # PLANTED FALSE?",
    ),
    # TAUTOLOGY PROBE: remove the excursion identity line entirely; if the
    # remaining alternation line already implies it, nothing changes (that
    # is expected -- probe documents redundancy, not a defect of the claim)
    "excursion_line_removed": (
        "crossing_ok &= ups == excursions - end_below",
        "pass  # excursion identity removed (probe)",
    ),
}

results = {}
for name, (old, new) in mutations.items():
    assert old in original, f"anchor missing for {name}"
    mutated = original.replace(old, new)
    path = os.path.join(WORK, f"mutant_{name}.py")
    with open(path, "w") as fh:
        fh.write(mutated)
    proc = subprocess.run(
        [sys.executable, path, "--quick"],
        cwd=WORK,
        env={**os.environ, "PYTHONPATH": PYPATH, "PYTHONDONTWRITEBYTECODE": "1"},
        capture_output=True,
        text=True,
    )
    fails = [ln for ln in proc.stdout.splitlines() if "[FAIL]" in ln]
    results[name] = (proc.returncode, fails)
    print(f"{name}: exit={proc.returncode}; failing legs: {fails if fails else 'none'}")

print()
print("expected nonzero exit for every PLANTED FALSE mutant; excursion_line_removed and bracket_left_3_4 are probes")
