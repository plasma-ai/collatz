"""Exact window witnesses, carries, record envelopes and finite three-run tests.

The full declared domains are checked by default. No network or cached output
is consumed. Run from the repository root with uv run --no-sync python -O.
"""
from tools import Checker, evidence_parser
from util.windows import check_words, check_carries, check_envelopes, check_controls
from util.three_runs import check_box, check_small_cofactors, check_flat_cells


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for label, operation in (
        ('83 run-occupancy words, two search words and three closed constructions', check_words),
        ('actual carry identities, ordinary-31 return and three closed auxiliary excursions', check_carries),
        ('two sharp record-source envelopes and their exact extremizers', check_envelopes),
        ('seven native controls at four literal-window depths', check_controls),
        ('2949120 three-run cylinders with larger descent exponents', check_box),
        ('small-cofactor three-run paths', check_small_cofactors),
        ('six complete flat-word numerator cells', check_flat_cells),
    ):
        try:
            operation()
            checker.check(label, True)
        except (ValueError, TypeError, KeyError, IndexError, OSError, ZeroDivisionError) as exc:
            checker.check(label, False, str(exc))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
