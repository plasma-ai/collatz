"""Exact author evidence for L5296 and its decoder limits.

Run from the repository root:
  uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/paired_arithmetic/main.py

Checks finite affine precision, ordinary-source reconstruction, 24 selected
integer contact forms, exact coefficient/source ceilings, endpoint carry
identities, complete stated finite physical-word supports and native unequal
factor witnesses. Dependencies: Python integers/Fraction, installed sympy,
tools.Checker, local util and exact assets. The full default takes a few seconds
and less than 1 GiB. No private state, random external inputs or network is used.
Finite checks do not prove the unbounded recurrence argument or any global
Collatz supplier. Every obligation survives python -O. Outputs are disposable.
"""
import sys
sys.dont_write_bytecode=True
from tools import evidence_parser
from util.model import CHECKER
from util import contact, native


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    for name,fn in (("contact, carry and finite ceilings",contact.run),
                    ("precision and native factor repairs",native.run)):
        try:
            fn()
        except Exception as error:
            CHECKER.check(name,False,repr(error))
            print("[FAIL]",name,repr(error),flush=True)
        else:
            CHECKER.check(name,True)
            print("[ok]",name,flush=True)
    return CHECKER.finish()


if __name__=="__main__":
    raise SystemExit(main())
