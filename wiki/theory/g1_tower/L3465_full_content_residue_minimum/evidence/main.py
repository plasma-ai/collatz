"""Check the four-candidate guard, all content layers, same-bank witnesses and controls."""

import sys
from pathlib import Path
from tools import evidence_parser

AREA = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(AREA / 'L3463_complete_reset_transport/evidence/util'))
sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import reset_common as base

from fractions import Fraction as F
import content
import prime
import transport_winners


def certificate_square(row):
    e = row['common_source_precision']
    return F(2 ** (2 * (e + 77)), (2 * row['D'] + 2) * row['optimal_normalized_square'])


def main():
    evidence_parser(__doc__).parse_args()
    algebra = prime.algebra()
    base.ck(
        (algebra['checks'], algebra['branches'], algebra['neighbor_selected'])
        == (79404, [419, 121], 20),
        'declared prime-power grid coverage',
    )
    layers = content.small_check()
    base.ck(layers['checks'] == 15334, 'declared content grid coverage')
    data = base.asset()
    for kind, D, L in [('burst', 80, 153), ('burst', 96, 184), ('binary', 80, 153)]:
        phi = base.ex.burst(400) if kind == 'burst' else base.ex.binary(400)
        q = base.qm.Quotient(phi, D, L)
        content.inspect(q, kind, data['M'] if kind == 'burst' else None)
    data, phi, (a, b, bank, T) = base.moved()
    rows = []
    for L in [86, 106, 118, 153]:
        q = base.qm.Quotient(phi, 80, L, a, b, 3, bank, T)
        rec = content.inspect(q, 'moved_' + str(L), data['M'])
        rec['common_source_precision'] = q.common_precision
        rows.append(rec)
        if L == 118:
            prime.inspect(q, 'guard_comparison', data['M'])
    base.ck(
        [r['common_source_precision'] for r in rows] == [102, 122, 134, 169],
        'same-source common precisions',
    )
    base.ck(
        [r['exact_row_precision_before_clearing'] for r in rows]
        == [103, 122, 134, 170],
        'selected row precisions',
    )
    base.ck(
        all(r['selected_layer'] == 69 and r['layer_count'] == 70 for r in rows),
        'all seventy original-prefix content layers',
    )
    squares = [certificate_square(r) for r in rows]
    base.ck(
        2**12 < squares[1] / squares[2] < 2**14,
        'certified gain drops between six and seven bits',
    )
    base.ck(
        2**32 < squares[3] / squares[0] < 2**34,
        'whole block certified gain improves between sixteen and seventeen bits',
    )
    base.ck(
        2**6 < rows[1]['gain_ratio'] / rows[2]['gain_ratio'] < 2**7,
        'actual paid gain also drops',
    )
    old = transport_winners.transport(rows)
    base.ck(
        [(r['original_D'], r['original_L'], r['original_precision']) for r in old]
        == [(147, 153, 180), (147, 173, 199), (147, 185, 211), (147, 220, 247)],
        'same original source windows and precisions',
    )
    base.ck(
        2**90 < old[-1]['gain_ratio'] < 2**91, 'retained original-bank gain interval'
    )
    for name, p, d, g, toll in [
        ('plus', 3, 1, 1, 1),
        ('minus', 3, 2, 1, -1),
        ('five', 5, 2, 3, 7),
    ]:
        phi = [0] * 201
        for j in range(201 // d):
            phi[j * d] = toll * 2 ** (g * j)
        beta = p**d
        base.ck(
            F(toll) / (1 - 2**g * F(2, p) ** d) == -beta, 'exact rational control value'
        )
        q = base.qm.Quotient(phi, 12, 13, 1, beta, p, (1, 0, beta))
        prime.inspect(q, 'control_guard_' + name, 1, known_f=-beta)
        content.inspect(q, 'control_content_' + name, 1, known_f=-beta)
    q = base.qm.Quotient(base.ex.digits(200, bank=243), 40, 73, 1, 243, 3, (1, 0, 243))
    prime.inspect(q, 'bounded_digit_guard', 1, known_f=-243)
    content.inspect(q, 'bounded_digit_content', 1, known_f=-243)
    return base.CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
