"""Thin exit-0 driver: the burst-cooldown word witness w* plus the steering
probe.

Runs the independent w* probe (three cycles, exact integers) and asserts the
decisive checks: strict anchor-score descent (all anchors pd in-word), the
1782-bit cylinder lift realized and terminating within the step cap with
every designed dip and episode anchor surviving on the true orbit, and the
two structural mutation controls firing (cooldown gap 29 -> 27 un-pds the
cooldown anchor; deleting the cooldown kills the Q <= 2 dips).  Then runs
steering_probe.py, whose own assertions are exit-determining: the
frontier-digit identity, the 9-cycle steered build with all prescriptions
independently verified, two-gap freedom, and the gap-27 mutation control.
"""

import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent


def main() -> int:
    proc = subprocess.run(
        [sys.executable, str(HERE / "wstar_probe.py"), "--mode", "breadth",
         "--step-cap", "3000000", "--threshold", "50"],
        capture_output=True, text=True, check=True)
    out = json.loads(proc.stdout)
    central, mutations = out["central"], out["mutations"]
    assert central["all_anchor_scores_strictly_decrease"] is True
    assert central["anchors"] == 21 and central["letters"] == 1782
    assert central["prefix_realized"] is True
    assert central["terminated_within_step_cap"] is True
    assert central["ledger_cycles_exact"] == 3
    assert central["coeff5_to4_mutation_fires"] == 3
    assert mutations["gap27_cooldown_loses_pd"] is True
    assert mutations["delete_cooldown_kills_Q_le_2_dip"] is True
    print("w* breadth checks green: strict descent, lift realized+terminated,"
          " ledgers exact, all mutation controls fired")
    subprocess.run(
        [sys.executable, str(HERE / "steering_probe.py")], check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
