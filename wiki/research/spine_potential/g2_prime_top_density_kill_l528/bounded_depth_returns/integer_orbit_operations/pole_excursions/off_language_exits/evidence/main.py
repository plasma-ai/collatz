"""Exact guarded departures, phase failures, and later-exit evidence.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/evidence/main.py

Integer and Fraction arithmetic. Required comparison inputs are in
assets/half_phase_comparison_inputs.json; all other finite sources are
reconstructed from explicit words and residue lifts. Checks 618 terminal
integers, 381 small guarded completions, four G departures, three H bad
futures, two eleven-phase failures, four nested departures, complete future
exit selection, exact original prices and controls. All finite outputs are
regenerated before consumption. Infinite claims use the separate proofs.
No ordinary divergent orbit, universal exit, or acquisition is supplied.
Allow a few minutes and less than 2 GiB. Full default; no quick mode.
"""
from contextlib import redirect_stdout
from pathlib import Path
from tools import evidence_parser
from util import (half_phase, later_exits, guarded_departure, phase_palette,
                  nested_exits, first_exit)
from util.arithmetic import CHECKER

HERE = Path(__file__).resolve().parent

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = HERE/'output'
    output.mkdir(exist_ok=True)
    with (output/'replay.txt').open('w') as log:
        for module in (half_phase, later_exits, guarded_departure,
                       phase_palette, nested_exits, first_exit):
            with redirect_stdout(log):
                module.main()
            print(module.__name__+': passed')
    return CHECKER.finish()

if __name__ == '__main__':
    raise SystemExit(main())
