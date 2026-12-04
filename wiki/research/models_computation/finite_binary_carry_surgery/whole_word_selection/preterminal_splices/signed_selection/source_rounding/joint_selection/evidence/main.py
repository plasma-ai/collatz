"""Check joint source selection, native constructions and exact failed inputs.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/joint_selection/evidence/main.py

Inputs: literal words and integer witnesses in util/fixtures.py; all signature
counts for k=2 through 4000 with an exact analytic-tail base; the complete
1287-half-word library for signature (13,8); the declared eight complete native
source constructions; and the five bounded new-factor collision signatures.
Integer and Fraction arithmetic only. Dependencies: standard library and the
repository Checker. Expected runtime: under one minute. Default is the complete
check, without a quick mode. Every failure remains active under python -O.
Scope: author evidence for conditional algebra, finite constructions and exact
counterexamples. No unit-source existence, independent review, verification of
Rhin's published estimate, or unbounded collision-distance theorem is claimed.
There is no cache, private input, generated output or network dependency.
"""

from contextlib import redirect_stdout
from io import StringIO

from util import bounded, fixtures

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    checks = (
        ("exact count exceptions and analytic tail base", bounded.count),
        (
            "whole-arc and paired-factor algebra with balanced windows",
            fixtures.identities,
        ),
        (
            "shared-factor payment leaves a native cofactor unpaid",
            bounded.local_counter,
        ),
        ("two-site joint payment and canonical ordinary seed cost", fixtures.two_site),
        (
            "source-derived doubled construction and all native controls",
            fixtures.source_construction,
        ),
        (
            "complete small native source doubled-signature obstruction",
            fixtures.complete_control,
        ),
        (
            "centred height failure and ordinary unit return counterexamples",
            fixtures.false_inputs,
        ),
        ("bounded new-factor collision position distances", fixtures.collision_scope),
    )
    for label, check in checks:
        try:
            with redirect_stdout(StringIO()):
                check()
        except Exception as exc:
            checker.check(f"{label}: {exc}", False)
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
