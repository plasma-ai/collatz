"""Check source-arc limits and exact cumulative-rounding certificates.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_rounding/evidence/main.py

Inputs: exact words and integers in util/; starts 1 through 149; exponents
18 through 4095 and two exact tail bases; the explicitly bounded native
and rational arc panels; the declared midpoint, half-block and parameter
families. Integer and Fraction arithmetic only. Dependencies: standard
library and the repository Checker. Expected runtime: under a minute on
a development machine. Default is the complete check, without a quick mode.
Limits: author evidence, no unit-source existence theorem, no independent
review, and no verification of the imported effective separation estimate.
Every retained mathematical check remains active under python -O. No cache,
private input, network resource or generated output is required.
"""

from contextlib import redirect_stdout
from io import StringIO

from tools import Checker, evidence_parser
from util import (
    arcs,
    correlation,
    fixtures,
    geometric,
    half_blocks,
    higher_mean,
    linear,
    midpoint,
    parameter,
    size,
    splice_cost,
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    checks = (
        ("finite short-arc reduction, parity increments and order controls", size.main),
        ("proper-arc and no-whole-block witnesses with bounded panels", arcs.main),
        ("all half-block rank choices and complementary-factor control", half_blocks.main),
        ("geometric height checks for both signs and multiplier five", geometric.main),
        ("exact midpoint rounding and complete native controls", midpoint.main),
        ("fixed-signature factor failure and modular correlations", correlation.main),
        ("three/four means and binary-gap coverage obstruction", higher_mean.main),
        ("linear congruence/cap rows and discrete interval counterexample", linear.main),
        ("source construction and all canonical proper-arc costs", splice_cost.main),
        ("complete parameter cells and native repairs", parameter.main),
        ("exact numerical witnesses and full control outcomes", fixtures.main),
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
