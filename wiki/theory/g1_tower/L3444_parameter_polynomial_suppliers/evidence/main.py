"""Exact coefficient-kernel, original-bank and root-control checks.

The finite parameter grids do not prove cofinal nonvanishing.
"""

from tools import Checker, evidence_parser
from util import bounds, parameter


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    parameter.CHECKER = bounds.CHECKER = checker
    for control, diagonal in ((False, False), (False, True), (True, False)):
        for degree in (12, 24, 48, 96):
            row = (
                parameter.case(degree, 2, 1, control)
                if diagonal
                else parameter.case(degree, carry_control=control)
            )
            nonzero = [r for r in row['rows'] if not r['zero_evaluation']]
            margins = [r['guaranteed_margin'] for r in nonzero]
            coefficient_bits = [r['coefficient_bits'] for r in nonzero]
            exact_margins = [r['margin'] for r in nonzero if not r['error_infinite']]
            roots = sum(r['error_infinite'] for r in nonzero)
            print(
                f'D={degree}, control={control}, diagonal={diagonal}: '
                f'kernel rank={row["dimension"]}, short rank={row["short_basis_row_rank"]}, '
                f'coefficient bits={min(coefficient_bits)}..{max(coefficient_bits)}, '
                f'guaranteed margins={min(margins)}..{max(margins)}, '
                f'finite exact margins={min(exact_margins)}..{max(exact_margins)}, '
                f'exact root rows={roots}'
            )
    bounds.factor_checks()
    bounds.bank_identity()
    for function in (
        bounds.counting_bounds,
        bounds.digit_control,
        bounds.original_parameter,
        bounds.bursts_and_cycles,
    ):
        rows = function()
        if function == bounds.counting_bounds:
            for row in rows:
                print(
                    f'Count at D={row["D"]}: coefficient bound bits='
                    f'{row["coefficient_bound_bits"]}, '
                    f'raw margin lower bound={row["raw_margin_lower_bound"]}'
                )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
