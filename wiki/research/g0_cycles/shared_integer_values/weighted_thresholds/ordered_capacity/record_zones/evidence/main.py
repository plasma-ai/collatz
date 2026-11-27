"""Check exact row zones, scalar failures, rank cuts and literal-path gluing.

All arithmetic obligations use integers or Fraction. Decimal diagnostic fields
are not consumed. The default checks the complete declared finite domains.
"""
from tools import Checker, evidence_parser
from util import zones, rank, gluing


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker = Checker()
    for label,check in [
        ('86 exact row-zone certificates',zones.classification),
        ('adaptive-depth shadows and pure rank failures',zones.adaptive_depths),
        ('positive controls and negative-forcing boundary',zones.positive_controls),
        ('three scalar counterexamples and both signs',rank.scalar_counterexamples),
        ('global rank identities and normalized integer controls',rank.rank_controls),
        ('two full-depth seam constructions with separate recomputation',gluing.shadow_checks),
        ('first-collision capacity counterexample and ordinary calibration',gluing.failed_first_collisions),
        ('prescribed inverse budgets on both exact finite domains',gluing.inverse_budget_checks),
        ('failed minimal-total coupling and its specified search domain',gluing.budget_coupling_checks),
    ]:
        try:
            check()
            checker.check(label,True)
        except (ValueError,TypeError,KeyError,IndexError,OSError,ZeroDivisionError) as exc:
            checker.check(label,False,str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
