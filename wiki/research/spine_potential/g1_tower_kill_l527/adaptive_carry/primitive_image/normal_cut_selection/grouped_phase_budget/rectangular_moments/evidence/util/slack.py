"""Exact real quotient after one extra degree, at a fixed contact order.

All candidate vertices of the two-dimensional rational lift fiber are checked.
This is a finite optimization, never an H1 asymptotic assertion.
"""
from exact_checks import require
from pathlib import Path
import sys
from fractions import Fraction as F
from math import gcd, lcm
import json
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
UTIL = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/evidence/util'
sys.path.insert(0, str(UTIL))
import selector_test as S
DB, G, V, J, cs = (S.DB, S.G, S.V, S.J, S.cs)
OUT = Path(__file__).resolve().parent.parent / 'output'
OUT.mkdir(parents=True, exist_ok=True)

def optimize(T, scale, z):
    prev = [(0, 0)] + T
    cur = T + [(0, 0)]
    K = [(p[0] - q[0], p[1] - q[1]) for p, q in zip(prev, cur)]
    b = [p[0] * z[0] + p[1] * z[1] for p in prev]
    best = sum((abs(x) for x in b))
    bestden, u_num, witness, vertices = (1, (0, 0), None, 0)
    for i, (ai, bi) in enumerate(K):
        if not (ai or bi):
            continue
        for j in range(i):
            aj, bj = K[j]
            det = ai * bj - bi * aj
            if not det:
                continue
            den = abs(det)
            sign = 1 if det > 0 else -1
            u0 = sign * (-b[i] * bj + bi * b[j])
            u1 = sign * (-ai * b[j] + b[i] * aj)
            total = 0
            for (a, c), k in zip(K, b):
                total += abs(k * den + a * u0 + c * u1)
                if total * bestden > best * den:
                    break
            else:
                vertices += 1
                if total * bestden < best * den:
                    best, bestden = (total, den)
                    u_num, witness = ((u0, u1), (i, j))
    u = tuple((F(v, bestden) for v in u_num))
    x = [F(k) + a * u[0] + c * u[1] for (a, c), k in zip(K, b)]
    require(sum((abs(v) for v in x)) == F(best, bestden), 'sum((abs(v) for v in x)) == F(best, bestden)')
    require(sum(x) == scale * z[0], 'sum(x) == scale * z[0]')
    return ([v / scale for v in x], u, witness, vertices)

def check_lift(chart, z, x):
    d, N = (chart['n'] + 1, chart['N'])
    f = chart['f']
    weights = [2 ** i * 3 ** (d - i) for i in range(d + 1)]
    p = [v / w for v, w in zip(x, weights)]
    pp = [sum((p[i] * f.get(k - i, 0) for i in range(d + 1))) for k in range(N)]
    require(all((pp[k] == 0 for k in range(d + 1, N))), 'all((pp[k] == 0 for k in range(d + 1, N)))')
    a = sum((p[i] * weights[i] for i in range(d + 1)))
    b = a + sum((pp[i] * weights[i] for i in range(d + 1)))
    require((a, b) == z, '(a, b) == z')
    L = lcm(*(v.denominator for v in p))
    require(all(((L * v).denominator == 1 for v in p)), 'all(((L * v).denominator == 1 for v in p))')
    require(gcd(L * z[0], L * z[1]) == L, 'gcd(L * z[0], L * z[1]) == L')
    norm = sum((abs(v) for v in x))
    require(norm <= J.norms.cost(chart, z), 'norm <= J.norms.cost(chart, z)')
    value = (z[0] * chart['src'] + z[1]) % (1 << chart['prec'])
    require(value, 'value')
    nu = (value & -value).bit_length() - 1
    require(nu >= chart['H'], "nu >= chart['H']")
    require(z[0] & 1 and z[0] % 3 == 0 and z[1] % 3, 'z[0] & 1 and z[0] % 3 == 0 and z[1] % 3')
    return dict(cost=str(norm), content_hex=hex(L), content_v2=(L & -L).bit_length() - 1, exact_valuation=nu, guard=True, primitive=True, p=[str(v) for v in p])

def word(kind):
    if kind == 'tm':
        return DB.make_word('tm', 120)[0]
    if kind == 'burst':
        return DB.make_word('burst', 120)[0]
    if kind.startswith('seed'):
        M = int(kind[4:])
        x, result = (M, [])
        for _ in range(160):
            bit = x & 1
            result.append(bit)
            x = (3 * x + 1) // 2 if bit else x // 2
        result += [0]
        for d in range(16, 80):
            result += [1] * d + [0]
        return result
    raise ValueError(kind)

def run(kind, Ns):
    w = word(kind)
    records = []
    for N in Ns:
        chart = DB.setup(w, N)
        if chart is None:
            print('nonnormal', kind, N, flush=True)
            continue
        paid, _ = G.guarded_chart(chart)
        T, scale = V.signed_matrix(chart)
        for j, coeff in enumerate(paid['coeffs']):
            z = (coeff[0], (1 << chart['H']) * coeff[1] - chart['rho'] * coeff[0])
            old = J.norms.cost(chart, z)
            x, u, active, count = optimize(T, scale, z)
            lift = check_lift(chart, z, x)
            new = F(lift['cost'])
            record = dict(kind=kind, N=N, H=chart['H'], j=j, z=[str(a) for a in z], old_cost=str(old), new_cost=str(new), ratio=str(new / old), log_saving=J.lg(old / new), fiber_parameters=[str(v) for v in u], active=active, inspected_best_vertices=count, **lift)
            records.append(record)
            print(kind, N, j, 'H', chart['H'], 'saved', round(J.lg(old / new), 6), 'old_gain', round(chart['H'] - J.lg(old), 5), 'new_gain', round(chart['H'] - J.lg(new), 5), flush=True)
        (OUT / ('slack_' + kind + '.json')).write_text(json.dumps(records, indent=2) + '\n')
    return records
if __name__ == '__main__':
    run(sys.argv[1], list(map(int, sys.argv[2:])))
