"""Exact branch rectification, attached-component obstruction and orbit controls.

From the repository root run:
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/branch_rectification/evidence/main.py

Uses Python integers/Fraction, repository tools and retained ancestor helpers.
Full mode replays every finite graph domain on the owning page. Quick mode
omits the ten 20000-state guarded phase tests and two 300-state repair tests.
All target witnesses and complete counterexamples run in both modes. These
finite checks do not prove the ordinary unit-source reachability theorem.
"""
from pathlib import Path
import sys
from tools import Checker, evidence_parser

OWNER = Path(__file__).resolve().parents[2] / 'evidence'
sys.path.insert(0, str(OWNER))
from util.branch_checks import (
    cut_and_local_checks, branch_checks, unit_graph_checks, block_checks,
    detached_checks, component_checks, phase_checks, signed_control_checks,
)


def main():
    args = evidence_parser(__doc__, quick=True).parse_args()
    checker = Checker()
    jobs = [
        ('all available source cuts and exact local unit counterexamples', cut_and_local_checks),
        ('complete source-built branch graphs and retained constructive chains', branch_checks),
        ('complete unit branch kernels with dyadic scaling checks', unit_graph_checks),
        ('all source-attached literal block repairs of widths one through three', block_checks),
        ('detached coordinate repairs and complete inhabited-control failures',
         lambda: detached_checks(guarded=not args.quick)),
        ('source-derived ordinary component probes and full cyclic target witnesses', component_checks),
        ('negative and twin cycle scope plus large signed target', signed_control_checks),
    ]
    if args.quick:
        print('QUICK: guarded whole-phase and two large detached graph tests omitted.')
    else:
        jobs.append(('whole-phase source graphs at the explicit 20000-state guard', phase_checks))
    for label, job in jobs:
        try:
            job()
        except Exception as exc:
            checker.check(label, False, f'{type(exc).__name__}: {exc}')
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
