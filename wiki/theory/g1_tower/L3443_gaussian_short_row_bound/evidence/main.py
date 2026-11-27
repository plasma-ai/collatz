"""Exact author checks for Gaussian size, full-index controls and transport.

All inputs are reconstructed. No finite grid proves root escape.
"""

from tools import Checker, evidence_parser
from util import gaussian


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    gaussian.CHECKER = checker
    for label, function in (
        ('shifted Gaussian transport', gaussian.shifted_transport),
        ('full common content', gaussian.content_test),
        ('rational character counterexample', gaussian.finite_lattice_counterexamples),
        ('bilateral completion', gaussian.theta_completion),
        ('actual images and full-index controls', gaussian.actual_images),
        ('original-bank affine windows', gaussian.affine_window_pullback),
    ):
        rows = function()
        print(f'{label}: {len(rows)} exact cases')
        if label == 'actual images and full-index controls':
            for row in rows:
                print(
                    f'N={row["N"]}: E={row["E"]}, '
                    f'first margin={row["shortest_raw_margin"]}, '
                    f'primitive b bits={row["primitive_b_bits"]}'
                )
        elif label == 'full common content':
            for row in rows:
                print(
                    f'N={row["N"]}: content bits={row["content_bits"]}, '
                    f'common/A_K={row["common_over_AK"]}, '
                    f'index product bits={row["index_product_bits"]}'
                )
        elif label == 'original-bank affine windows':
            for row in rows:
                print(
                    f's={row["prefix_start"]}: E={row["original_error"]}, '
                    f'height bits={row["original_height_bits"]}, '
                    f'margin={row["raw_original_margin"]}'
                )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
