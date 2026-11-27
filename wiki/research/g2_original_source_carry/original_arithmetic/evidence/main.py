"""Exact evidence for fixed-original arithmetic and finite continuation limits.

Run from the repository root:
uv run --no-sync python -O wiki/research/g2_original_source_carry/original_arithmetic/evidence/main.py

The default replays the complete declared finite domain, with no cached outputs,
private files, network or discovery search. Inputs are explicit integers/formulas
in the local helpers and the retained run_clearing original_bank.json fixture.
Integer/Fraction arithmetic and the shared Checker make all failures fatal under
Python -O. One thread, under 2 GiB; expected runtime under five minutes.

Checks include 1025 fixed sources and their 13 cheapest original representatives,
1040 complete depth evaluations, exact finite real/CRT tests, signed and coupled
Newton carries, all-length zero-lift exponent certificates, five fourteen-block
changed-count trees, 345 actual-source cuts, seven paid Mersenne depth witnesses,
the complete finite language-overlap table, and six native control cycles.
Infinite statements rely on the written proofs, not these finite checks.
No independent review, complete-minimum supplier or L528 solution is claimed.
"""
from pathlib import Path
import sys
from tools import evidence_parser

sys.path.insert(0,str(Path(__file__).resolve().parent / 'util'))
from common import CHECKER, EvidenceFailure
from bank import check_bank
from bank_depth import check_depth
from rational import check_rational
from newton import check_newton
from coupled import check_coupled
from transport import check_transport
from controls import check_controls

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    try:
        print('Checking fixed original bank and same-member complete depth',flush=True)
        check_depth(check_bank())
        print('Checking finite real and two-sided integer guards',flush=True)
        check_rational()
        print('Checking signed Newton rows and zero-lift counterfamilies',flush=True)
        check_coupled(check_newton())
        print('Checking changed-count transport, switches and complete-depth witnesses',flush=True)
        check_transport()
        print('Checking native signed and quinary controls',flush=True)
        check_controls()
    except EvidenceFailure as exc:
        print('Failed obligation:',exc)
    return CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
