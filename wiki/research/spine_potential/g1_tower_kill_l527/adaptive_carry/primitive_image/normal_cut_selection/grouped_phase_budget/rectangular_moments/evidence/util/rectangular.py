"""Optimize the full rectangular quotient before selecting source directions.

Exact quadratic lifts give certified l1 upper costs. No optimality in l1
is asserted. All primitive forms retain the same original source horizon.
"""
from exact_checks import require
from pathlib import Path
import sys, json
from fractions import Fraction as F
from math import gcd, lcm
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(parents=True, exist_ok=True)
from metric_blocks import fm, frac, dump, metric, psd
from slack import DB, G, V, J, cs, word

def dot(K, u, v):
    return sum((F(u[i]) * frac(K[i, j]) * v[j] for i in range(2) for j in range(2)))

def guarded(K):
    u, v = ((1, 0), (0, 1))
    steps = 0
    while True:
        steps += 1
        require(steps < 10000, 'steps < 10000')
        if dot(K, v, v) < dot(K, u, u):
            u, v = (v, u)
        k = cs.combine.near(dot(K, u, v), dot(K, u, u))
        if not k:
            break
        v = cs.add(v, u, -k)
    if not u[0] & 1:
        u, v = (v, u)
    if v[0] & 1:
        v = cs.add(v, u, -1)
    if cs.combine.det(u, v) < 0:
        v = cs.scale(v, -1)
    require(cs.combine.det(u, v) == 1 and u[0] & 1 and (not v[0] & 1), 'cs.combine.det(u, v) == 1 and u[0] & 1 and (not v[0] & 1)')
    a, b = (u[0] % 3, v[0] % 3)
    if a:
        t = next((t for t in (-1, 0, 1) if (b + 2 * t * a) % 3 == 0))
        v = cs.add(v, u, 2 * t)
        witnesses = ((3, 1), (3, -1))
    else:
        require(b, 'b')
        u, v = (cs.add(u, v, 2), cs.add(cs.scale(u, -2), v, -3))
        witnesses = ((3, 1), (3, 2))
    require(cs.combine.det(u, v) == 1 and u[0] & 1 and (v[0] % 6 == 0), 'cs.combine.det(u, v) == 1 and u[0] & 1 and (v[0] % 6 == 0)')
    coeffs = [cs.add(cs.scale(u, a), v, b) for a, b in witnesses]
    require(all((c[0] & 1 and c[0] % 3 == 0 and c[1] % 3 and (gcd(*c) == 1) for c in coeffs)), 'all((c[0] & 1 and c[0] % 3 == 0 and c[1] % 3 and (gcd(*c) == 1) for c in coeffs))')
    return ((u, v), coeffs, steps)

def one(a, b, D, actual_M=None):
    N = b['N']
    require(b['n'] <= D < N, "b['n'] <= D < N")
    H, H0, E, rows = metric(b['f'], D, N)
    Q = 1 << b['H']
    frontier = fm([[1, 0], [-b['rho'], Q]])
    K = frontier.transpose() * H * frontier
    U, coeffs, steps = guarded(K)
    images = frontier * fm(J.cols_to_mat(U))
    optimal = H0.solve(E) * H
    weights = [2 ** i * 3 ** (D - i) for i in range(D + 1)]
    BW = fm([[P[i] * weights[i] for i in range(D + 1)] for P, B in rows])
    W = BW.transpose() * optimal
    require(W.transpose() * W == H, 'W.transpose() * W == H')
    chart = W * images
    target = [[frac(chart[i, j]) for j in range(2)] for i in range(D + 1)]
    ap, _ = G.guarded_chart(a)
    C = V.ex.operator(ap['chartT'], target)[0] * F(ap['denom'], Q)
    lifts = []
    costs = []
    for c in coeffs:
        z = (c[0], Q * c[1] - b['rho'] * c[0])
        require(gcd(*z) == 1 and z[0] & 1 and (z[0] % 3 == 0) and z[1] % 3, 'gcd(*z) == 1 and z[0] & 1 and (z[0] % 3 == 0) and z[1] % 3')
        x = [frac((W * fm([[z[0]], [z[1]]]))[i, 0]) for i in range(D + 1)]
        p = [x[i] / weights[i] for i in range(D + 1)]
        conv = [sum((p[i] * b['f'].get(j - i, 0) for i in range(D + 1))) for j in range(N)]
        require(all((conv[j] == 0 for j in range(D + 1, N))), 'all((conv[j] == 0 for j in range(D + 1, N)))')
        image = (sum(x), sum(x) + sum((conv[i] * weights[i] for i in range(D + 1))))
        require(image == z, 'image == z')
        L = lcm(*(v.denominator for v in p))
        require(gcd(L * z[0], L * z[1]) == L, 'gcd(L * z[0], L * z[1]) == L')
        if actual_M is not None:
            require(actual_M % Q == b['rho'], "actual_M % Q == b['rho']")
            value = abs(z[0] * actual_M + z[1])
        else:
            value = (z[0] * b['src'] + z[1]) % (1 << b['prec'])
        require(value, 'value')
        nu = (value & -value).bit_length() - 1
        require(nu >= b['H'], "nu >= b['H']")
        cost = sum((abs(v) for v in x))
        costs.append(cost)
        lifts.append(dict(image=[str(v) for v in z], cost=str(cost), full_content=str(L), valuation=nu, root_sign=-((z[0] > 0) - (z[0] < 0)) * ((z[1] > 0) - (z[1] < 0)), coefficients=[str(v) for v in p]))
    alpha = 1 + F(b['f'].get(0, 0))
    beta = 1 + sum((F(c * 2 ** j, 3 ** j) for j, c in b['f'].items() if j < N))
    require(beta > alpha, 'beta > alpha')
    free_costs = []
    for r in lifts:
        aa, bb = map(int, r['image'])
        cc = (abs(F(bb) - alpha * aa) + abs(beta * aa - bb)) / (beta - alpha)
        require(cc <= F(r['cost']), "cc <= F(r['cost'])")
        free_costs.append(str(cc))
    gain = F(Q, max(costs))
    if actual_M is not None:
        gamma = actual_M + 1 + sum((F(c * 2 ** j, 3 ** j) for j, c in b['f'].items() if j <= D))
        require(gain <= gamma, 'gain <= gamma')
    rec = dict(N=N, H=b['H'], degree=D, dimension=len(rows), gauss_steps=steps, full_operator=str(C), log_operator=J.lg(C), paired_certified_gain=str(gain), log_gain=J.lg(gain), U=[[str(v) for v in c] for c in U], metric=dump(H), free_costs_same_images=free_costs, lifts=lifts)
    rec['actual_M'] = actual_M
    print('D', D, 'dim', len(rows), 'logC', round(J.lg(C), 6), 'guardgain', round(J.lg(gain), 6), flush=True)
    return rec

def run(kind, N, M, degrees):
    w = word(kind)
    a, b = (DB.setup(w, N), DB.setup(w, M))
    require(a and b, 'a and b')
    result = dict(kind=kind, oldN=N, newN=M, records=[])
    prev = None
    for D in degrees:
        actual_M = int(kind[4:]) if kind.startswith('seed') and b['H'] <= 160 else None
        rec = one(a, b, D, actual_M)
        H = fm([[F(t) for t in row] for row in rec['metric']])
        if prev is not None:
            require(psd(prev - H), 'psd(prev - H)')
        prev = H
        result['records'].append(rec)
        (HERE / ('rectangular_' + kind + '_' + str(N) + '_' + str(M) + '.json')).write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), list(map(int, sys.argv[4:])))
