"""Correlated cyclic rounding, native failures and literal unit consumers.

From the repository root:
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/main.py

Python integers/Fraction and exact radical comparisons; repository Checker;
ancestor arithmetic helpers and assets. Full mode replays all declared small
graphs and the eight 2000-state guarded mirror traversals. Quick mode omits
only those guarded traversals. Both modes check the complete inhabited
counterexample, its repaired witness, all unit finite counterexamples and
the mandatory cycle controls. Typical runtime is under two minutes, with
less than 2 GiB memory. Guard exhaustion is reported as incompleteness,
never absence. No check proves joint-unit-source target existence.
"""
from pathlib import Path
import sys
from tools import Checker, evidence_parser

OWNER=Path(__file__).resolve().parents[2]/'evidence'
sys.path.insert(0,str(OWNER))
from util.rounding_checks import (
    graph_checks,scaled_counterexample,threshold_and_trap_checks,
    binary_checks,adjacent_and_controls,model_and_empty_checks,
)


def main():
    args=evidence_parser(__doc__,quick=True).parse_args()
    checker=Checker()
    if args.quick:print('QUICK: eight guarded mirror traversals omitted; all complete counterexamples retained.')
    jobs=[
        ('complete inhabited graph failure and exact source-built repaired witness',scaled_counterexample),
        ('declared baseline and correlated-sweep finite domains',lambda:graph_checks(guarded=not args.quick)),
        ('exact signed thresholds, paired squeeze and source-reachable fixed branch',threshold_and_trap_checks),
        ('cyclic binary rounding, complete unit counterexamples and forcing-size bound',binary_checks),
        ('adjacent-edge classification first tests and all named cycle controls',adjacent_and_controls),
        ('residue dependencies, exact minimum descent and complete empty controls',model_and_empty_checks),
    ]
    for label,job in jobs:
        try:job()
        except Exception as exc:checker.check(label,False,f'{type(exc).__name__}: {exc}')
        else:checker.check(label,True)
    return checker.finish()


if __name__=='__main__':raise SystemExit(main())
