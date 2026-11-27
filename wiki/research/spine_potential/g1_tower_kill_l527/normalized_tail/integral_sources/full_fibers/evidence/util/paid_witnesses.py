"""Reconstruct retained source pairs and their exact weighted norm coordinates."""

import json
from math import floor, log2
from pathlib import Path

from flint import fmpq_mat, fmpz_mat

from boundary import conv, pair_record, setup, v2, weighted_graph
from checks import require


def run(quick=False):
    path = Path(__file__).resolve().parents[1] / 'assets/paid_pairs.json'
    data = json.loads(path.read_text())
    results = []
    for item in data:
        D, L = item['D'], item['L']
        if quick and D not in (32, 64):
            continue
        mode = item.get('mode', 'raw')
        c, pre, sign = setup('thue', 10 * L + 200)
        require(sign == 1, 'literal positive sign')
        rows = item['selected']
        require(len(rows) == 2, 'two retained actual rows')
        for row in rows:
            actual = pair_record(row['B'], c, D, L, pre[2], pre)
            for field in ('A', 'B', 'image', 'gcd', 'V', 'raw_cost'):
                require(
                    actual[field] == row[field],
                    f'reconstruct paid row {D},{mode},{field}',
                )
            if mode == 'couple':
                A, B = row['A'], row['B']
                bm = sum((-1) ** j * a for j, a in enumerate(B))
                require(sum(B) == bm, 'coupled even boundary value')
                require(
                    5 * bm
                    - 6 * sum(j * a for j, a in enumerate(B))
                    - 6 * sum(j * a for j, a in enumerate(A))
                    - 3 * sum((-1) ** j * a for j, a in enumerate(A))
                    == 0,
                    'coupled rational derivative equation',
                )
            bits = item.get('certified_margin_bits', floor(actual['paid_margin']))
            exp = actual['V'] - bits
            require(
                2 ** max(exp, 0) * int(actual['gcd'])
                > 2 ** max(-exp, 0) * int(actual['raw_cost']),
                'exact retained margin threshold',
            )
        I = fmpz_mat([[int(row['gcd']) * x for x in row['image']] for row in rows])
        require(bool(I.det()), 'independent retained evaluated rows')
        if mode == 'raw':
            det = [
                a - b
                for a, b in zip(
                    conv(rows[0]['B'], rows[1]['A'], 2 * D + 1),
                    conv(rows[0]['A'], rows[1]['B'], 2 * D + 1),
                )
            ]
            require(
                not any(det[: 2 * D]) and det[-1] != 0, 'endpoint monomial determinant'
            )
        rec = dict(D=D, L=L, mode=mode, margin=min(row['paid_margin'] for row in rows))
        if mode == 'raw':
            K = fmpz_mat([row['B'] for row in rows])
            G = weighted_graph(K, c, D, pre)
            R = fmpq_mat(I).inv() * fmpq_mat(G)
            A = sum(abs(R[1, j]) for j in range(R.ncols()))
            total = 0
            for alpha, weight in sorted(
                (R[0, j] / R[1, j], abs(R[1, j])) for j in range(R.ncols()) if R[1, j]
            ):
                total += weight
                if 2 * total >= A:
                    break
            B = sum(abs(R[0, j] - alpha * R[1, j]) for j in range(R.ncols()))
            require(B > 0, 'positive transverse norm')
            for u, v in [
                (1, 0),
                (0, 1),
                (1, 1),
                (1, -1),
                (int(alpha.denominator), -int(alpha.numerator)),
                (-2, 3),
            ]:
                price = sum(abs(u * R[0, j] + v * R[1, j]) for j in range(R.ncols()))
                bound = B * abs(u) + A * abs(v + alpha * u)
                require(
                    bound / 3 <= price <= bound, 'weighted median norm inequalities'
                )
            center = [int(alpha.denominator), -int(alpha.numerator)]
            require(all(x > 0 for x in center), 'positive root-free real center')
            coordinates = fmpq_mat([center]) * fmpq_mat(I).inv()
            rec.update(
                A=str(A),
                B=str(B),
                alpha=str(alpha),
                center_denominator_bits=center[0].bit_length(),
                center_min_v2=min(
                    v2(int(x.numerator)) - v2(int(x.denominator))
                    for x in coordinates
                    if x
                ),
                log2_A=log2(int(A.numerator)) - log2(int(A.denominator)),
                log2_B=log2(int(B.numerator)) - log2(int(B.denominator)),
            )
        results.append(rec)
    return results
