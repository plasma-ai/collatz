"""Replay all five-reversal dual bounds using rational arithmetic only."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

K = 5
NC = 2 * K + 2


def exact_coeff():
    r = F(8, 5)
    out = []
    for j in range(K):
        edges = [(j + 1 + 2 * ell) % K for ell in range(K)]
        row = []
        for q, i in enumerate(edges):
            c = [F(0)] * NC
            c[2 * K] = 1
            c[K + (i + 1) % K] -= 1
            c[i] += r - 1
            for ell in edges[q + 1:]:
                c[(ell - 1) % K] += r
                c[ell] += r
                c[K + ell] -= 1
                c[K + (ell + 1) % K] -= 1
            row.append(c)
        out.append(row)
    return out


def program(choice):
    coeff = exact_coeff()
    rows = []
    rhs = []
    row = [F(0)] * NC
    row[K:2 * K] = [F(1)] * K
    rows.append(row)
    rhs.append(F(2))
    rows.append([-x for x in row])
    rhs.append(-F(79, 50))
    for i in range(K):
        row = [F(0)] * NC
        row[i] = 1
        row[K + i] = -1
        row[2 * K] = 1
        rows.append(row)
        rhs.append(F(0))
    for j, q in enumerate(choice):
        row = [-x for x in coeff[j][q]]
        row[-1] = 1
        rows.append(row)
        rhs.append(F(0))
    eq = [F(1)] * K + [F(0)] * (K + 2)
    objective = [F(0)] * NC
    objective[-1] = -1
    return rows, rhs, eq, objective


def check_dual(choice, u, v):
    rows, rhs, eq, objective = program(choice)
    if len(u) != len(rows) or any(value > 0 for value in u):
        raise ValueError(('invalid inequality dual', choice))
    residual = [objective[i] - sum(u[j] * rows[j][i] for j in range(len(rows)))
                - v * eq[i] for i in range(NC)]
    if residual[-1] != 0 or any(value < 0 for value in residual[:-1]):
        raise ValueError(('invalid reduced costs', choice))
    bound = sum(value * rhs_i for value, rhs_i in zip(u, rhs)) + v
    if bound < F(6, 125):
        raise ValueError(('insufficient dual bound', choice, str(bound)))
    return bound


def verify():
    data = json.loads((Path(__file__).resolve().parents[1] / 'assets/five_reversal_duals.json').read_text())
    if data['k'] != K or len(data['selector_dual']) != K ** K:
        raise ValueError('Incomplete selector domain')
    if not (3 ** 50 > 2 ** 79 and 3 ** 5 < 2 ** 8):
        raise ValueError('Logarithm window failed')
    pool = data['duals']
    minimum = F(100)
    for index, choice in enumerate(product(range(K), repeat=K)):
        certificate = pool[data['selector_dual'][index]]
        u = [F(value) for value in certificate[:-1]]
        v = F(certificate[-1])
        minimum = min(minimum, check_dual(choice, u, v))
    if minimum != F(6, 125):
        raise ValueError('Unexpected minimum certified margin')
    print('Exact selector domain:', K ** K, '; minimum bound on -epsilon:', minimum)
