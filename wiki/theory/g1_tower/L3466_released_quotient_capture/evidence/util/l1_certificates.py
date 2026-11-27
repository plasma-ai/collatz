"""Check retained rational primal/dual witnesses without rerunning an LP solver."""

import json
import math
from fractions import Fraction as F
from pathlib import Path

import audit


def fraction(value):
    return F(*value) if isinstance(value, list) else F(value)


def independent_columns(rows):
    reduced, rank = audit.qm.matrix(rows).rref()
    return [
        next(j for j, value in enumerate(row) if value)
        for row in audit.qm.qmat(reduced)[:rank]
    ]


def main():
    qm, ex, ck = audit.qm, audit.ex, audit.ck
    asset = Path(__file__).resolve().parents[1] / 'assets/l1_certificates.json'
    records = json.loads(asset.read_text())
    ck(
        [row['name'] for row in records]
        == ['raw27', 'raw703', 'reset_large', 'cycle1', 'digits20'],
        'complete five-case rational certificate asset',
    )
    for record in records:
        name, D, L = record['name'], record['D'], record['L']
        if name == 'reset_large':
            phi, depths, _ = audit.reset_source(2**20 - 1, 150)
            beta, bank = 3 ** depths[0], 1
        elif name == 'digits20':
            phi, beta, bank = ex.digits(150, bank=243), 243, 1
        else:
            bank = {'raw27': 27, 'raw703': 703, 'cycle1': 1}[name]
            phi, _, _ = audit.odd_source(bank, 150)
            beta = 3
        q = qm.Quotient(phi, D, L, 1, beta, 3, (1, 0, beta))
        ck(q.common_precision == record['e'], 'independent source precision')
        constraints = []
        for k in range(L):
            constraints.append(
                [F(-int(j == k)) for j in range(D + 1)]
                + [F(phi[k - j] if k >= j else 0) for j in range(D + 1)]
            )
        weights = [2**j * 3 ** (D - j) for j in range(D + 1)]
        constraints += [weights + [0] * (D + 1), [0] * (D + 1) + weights]
        pivots = independent_columns(list(map(list, zip(*constraints))))
        C = [constraints[i] for i in pivots]
        costs = {}
        rho = sum(F(z) * F(2, 3) ** j for j, z in enumerate(phi[:L]))
        tau = sum(F(phi[j]) * F(2, 3) ** j for j in range(L - D, L))
        ck(
            rho == fraction(record['rho']) and tau == fraction(record['tau']),
            'finite source tails',
        )
        for cert in record['certificates']:
            v = tuple(map(fraction, cert['v']))
            primal = list(map(fraction, cert['primal']))
            dual = list(map(fraction, cert['dual']))
            cost = fraction(cert['cost'])
            rhs = [F(0)] * L + list(v)
            ck(
                len(primal) == 2 * D + 2 and len(dual) == len(C),
                'certificate dimensions',
            )
            ck(
                all(
                    sum(a * b for a, b in zip(row, primal)) == target
                    for row, target in zip(constraints, rhs)
                ),
                'all primal contact and evaluation equations',
            )
            ck(
                all(
                    abs(sum(dual[i] * C[i][j] for i in range(len(C)))) <= q.weights[j]
                    for j in range(2 * D + 2)
                ),
                'all dual inequalities',
            )
            ck(
                sum(w * abs(z) for w, z in zip(q.weights, primal)) == cost,
                'primal coefficient cost',
            )
            ck(
                sum(dual[i] * rhs[pivots[i]] for i in range(len(C))) == cost,
                'matching dual objective',
            )
            cq = sum(abs(primal[D + 1 + j]) * weights[j] for j in range(D + 1))
            ck(abs(v[0] - rho * v[1]) <= cq * tau, 'finite-tail inequality')
            costs[v] = cost
        f = -beta * bank
        first, second = (F(f), F(1)), tuple(map(F, record['second']))
        first_cost, second_cost = costs[first], costs[second]
        ck(
            first_cost == fraction(record['first_norm'])
            and second_cost == fraction(record['second_norm']),
            'recorded norm values',
        )
        u, v = ex.gauss([[2**q.common_precision, 0], [f, 1]], q.metric)
        ck(u[0] == f * u[1] and abs(u[1]) == 1, 'captured Euclidean first row')
        lower = q.metric(v, v) - q.metric(u, v) ** 2 / q.metric(u, u)
        ck(
            lower == fraction(record['independent_l2_lower_square'])
            and lower > first_cost**2,
            'every independent row exceeds the bank cost',
        )
        ck(
            abs(ex.determinant(first, second)) == 2**q.common_precision,
            'second row completes the bank basis',
        )
        for sign in [-1, 1]:
            neighbor = tuple(second[i] + sign * first[i] for i in range(2))
            ck(costs[neighbor] >= second_cost, 'convex neighboring cost certificate')
        content = math.gcd(int(second[0]), beta * int(second[1]))
        gain = F(2**q.common_precision * ex.oddpart(content)) / second_cost
        ck(
            content == record['full_content']
            and gain == fraction(record['paid_gain'])
            and gain <= bank,
            'full content and the same positive integer ceiling',
        )
    print('Five exact primal/dual certificate families and captured minima verified.')
