"""Exact author evidence for composable source repairs and their restricted failures.

Run from the repository root:
  uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/arithmetic_repairs/main.py

The default runs all checks, with no reduced mode. Dependencies are Python's
standard library, tools.Checker/evidence_parser, local util modules and the
retained literal inputs in assets/native_words.json. It writes no output or
cached success files. Expected runtime is under one minute and memory below
1 GiB. Integer and Fraction obligations survive Python optimization. The
owning proofs establish all-parameter statements; these finite checks do not
prove universal source coverage, Collatz, or an independent verification tier.
"""

import sys

sys.dont_write_bytecode = True

from tools import evidence_parser

from util.checks import (
    algebra_and_residues, frozen_prefixes, native_compositions,
    rational_shadows, single_cost, suffix_cuts_and_controls,
)
from util.model import CHECKER


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    groups = (
        ("variable-run identities and ternary parameters", algebra_and_residues),
        ("native composition and retained original inputs", native_compositions),
        ("single-gadget cost and product identities", single_cost),
        ("frozen-prefix obstructions", frozen_prefixes),
        ("rational denominator entry and phase", rational_shadows),
        ("legal cuts and native controls", suffix_cuts_and_controls),
    )
    for name, check in groups:
        try:
            scope = check()
        except Exception as error:
            CHECKER.check(name, False, repr(error))
            print(f"[FAIL] {name}: {error}", flush=True)
        else:
            CHECKER.check(name, True)
            print(f"[ok] {name}: {scope}", flush=True)
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
