"""Thin exit-0 driver for the burst-cooldown word witness w* and steering probe.

Runs the independent w* probe (three cycles, exact integers) and enforces the
decisive checks: strict anchor-score descent (all anchors pd in-word), the
1782-bit cylinder lift realized and terminating within the step cap with
every designed dip and episode anchor surviving on the true orbit, and the
two structural mutation controls firing (cooldown gap 29 -> 27 un-pds the
cooldown anchor; deleting the cooldown kills the Q <= 2 dips).  Then runs
steering_probe.py, whose own checks are exit-determining: the
frontier-digit identity, the 9-cycle steered build with all prescriptions
independently verified, two-gap freedom, and the gap-27 mutation control.
"""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent


def main() -> int:
    """Run wstar_probe.py and steering_probe.py and verify all obligations."""
    proc = subprocess.run(  # noqa: S603 -- local probe script, no shell
        [
            sys.executable,
            str(HERE / 'wstar_probe.py'),
            '--mode',
            'breadth',
            '--step-cap',
            '3000000',
            '--threshold',
            '50',
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    out = json.loads(proc.stdout)
    central, mutations = out['central'], out['mutations']
    if central['all_anchor_scores_strictly_decrease'] is not True:
        raise AssertionError('all_anchor_scores_strictly_decrease was not True')
    if central['anchors'] != 21 or central['letters'] != 1782:
        raise AssertionError(
            f'unexpected anchors/letters: {(central["anchors"], central["letters"])}'
        )
    if central['prefix_realized'] is not True:
        raise AssertionError('prefix_realized was not True')
    if central['terminated_within_step_cap'] is not True:
        raise AssertionError('terminated_within_step_cap was not True')
    if central['ledger_cycles_exact'] != 3:
        raise AssertionError(
            f'expected ledger_cycles_exact == 3, got {central["ledger_cycles_exact"]}'
        )
    if central['coeff5_to4_mutation_fires'] != 3:
        raise AssertionError(
            f'expected coeff5_to4_mutation_fires == 3, '
            f'got {central["coeff5_to4_mutation_fires"]}'
        )
    if mutations['gap27_cooldown_loses_pd'] is not True:
        raise AssertionError('gap27_cooldown_loses_pd was not True')
    if mutations['delete_cooldown_kills_Q_le_2_dip'] is not True:
        raise AssertionError('delete_cooldown_kills_Q_le_2_dip was not True')
    print(
        'w* breadth checks green: strict descent, lift realized+terminated,'
        ' ledgers exact, all mutation controls fired'
    )
    subprocess.run(  # noqa: S603 -- local probe script, no shell
        [sys.executable, str(HERE / 'steering_probe.py')],
        check=True,
    )
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
