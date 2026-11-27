"""Check the full evaluation-kernel gradient covariance and block metric comparison."""

import sys
from pathlib import Path
from tools import evidence_parser

AREA = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(AREA / 'L3463_complete_reset_transport/evidence/util'))
sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import reset_common as base

import gradient
import degree_checks
import block_checks


def main():
    evidence_parser(__doc__).parse_args()
    for label, phi in [('burst', base.ex.burst(306)), ('binary', base.ex.binary(400))]:
        for D, L, r in [(40, 65, 4), (60, 105, 4), (80, 145, 5), (96, 172, 6)]:
            gradient.inspect(phi, D, L, r, 1, 27, label)
    _, phi, (a, b, bank, T) = base.moved()
    for L, r in [(86, 20), (106, 12), (145, 8), (86, 67)]:
        gradient.inspect(phi, 80, L, r, a, b, 'moved', bank, T)
    for label, phi, D, L, b in [
        ('cycle', [2**j for j in range(101)], 2, 3, 3),
        ('binary', base.ex.binary(400), 37, 74, 27),
    ]:
        row = degree_checks.inspect(phi, D, L, 1, b, label)
        base.ck(
            row['lower_degree_energy'] == 0 and row['remaining'] == 0,
            'zero lower energy and residual variance control',
        )
    row = degree_checks.inspect(base.ex.binary(400), 60, 113, 1, 27, 'binary')
    base.ck(row['actual_squared_price'] > 2**4, 'one contact costs more than two bits')
    row = block_checks.inspect(base.ex.burst(306), 80, 145, 5, 5, 1, 27, 'burst')
    base.ck(
        row['directed_multiplier_cost_cap_bits'] == 196.5
        and row['exact_metric_dyadic_cost_bits'] == 3.5,
        'degree-slack relaxation loses the needed bound',
    )
    return base.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
