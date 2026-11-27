"""Source-preserving polynomial smoothing, with exact full-content checks."""
from exact_checks import require
from pathlib import Path
import sys, json
from fractions import Fraction as F
from math import comb, gcd, lcm
HERE = Path(__file__).resolve().parent.parent / 'output'
HERE.mkdir(parents=True, exist_ok=True)
from slack import DB, G, V, J, cs, word

def conv(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out

def smooth(T, r):
    cols = [conv([row[j] for row in T], r) for j in range(2)]
    return list(zip(*cols))

def lift(S, z, r):
    T, scale = V.signed_matrix(S)
    d = S['n'] + len(r) - 1
    require(d < S['N'], "d < S['N']")
    den = sum(r)
    raw = conv([cs.dot(t, z) for t in T], r)
    x = [F(t, scale * den) for t in raw]
    p = [x[i] / (2 ** i * 3 ** (d - i)) for i in range(d + 1)]
    b = [sum((p[i] * S['f'].get(j - i, 0) for i in range(d + 1))) for j in range(S['N'])]
    require(all((b[j] == 0 for j in range(d + 1, S['N']))), "all((b[j] == 0 for j in range(d + 1, S['N'])))")
    weights = [2 ** i * 3 ** (d - i) for i in range(d + 1)]
    a = sum(x)
    image = (a, a + sum((b[i] * weights[i] for i in range(d + 1))))
    require(image == z, 'image == z')
    L = lcm(*(v.denominator for v in p))
    require(all(((L * v).denominator == 1 for v in p)), 'all(((L * v).denominator == 1 for v in p))')
    require(gcd(L * z[0], L * z[1]) == L, 'gcd(L * z[0], L * z[1]) == L')
    value = (z[0] * S['src'] + z[1]) % (1 << S['prec'])
    require(value, 'value')
    nu = (value & -value).bit_length() - 1
    require(nu >= S['H'], "nu >= S['H']")
    require(z[0] & 1 and z[0] % 3 == 0 and z[1] % 3, 'z[0] & 1 and z[0] % 3 == 0 and z[1] % 3')
    cost = sum((abs(t) for t in x))
    require(cost <= J.norms.cost(S, z), 'cost <= J.norms.cost(S, z)')
    return dict(pair=[str(v) for v in z], degree=d, contact=S['N'], cost=str(cost), full_content=str(L), valuation=nu, coefficients=[str(v) for v in p])

def filters(m):
    yield ('identity', [1])
    for s in sorted({1, 2, 4, 8, max(1, m // 4), max(1, m // 2), m - 1}):
        if 0 < s < m:
            yield ('box' + str(s), [1] * (s + 1))
            yield ('binomial' + str(s), [comb(s, i) for i in range(s + 1)])
    r = [1]
    for d in range(2, m + 1):
        if len(r) + d - 2 > m - 1:
            break
        r = conv(r, [1] * d)
        yield ('multibox' + str(d), r)

def run(kind, N, M):
    w = word(kind)
    a, b = (DB.setup(w, N), DB.setup(w, M))
    require(a and b, 'a and b')
    ap, _ = G.guarded_chart(a)
    bp, _ = G.guarded_chart(b)
    records = []
    slope = V.ex.operator(ap['chartT'], [(bp['U'][0][0], bp['U'][1][0])])[0] * F(ap['denom'], 1 << b['H'])
    base = None
    best = None
    for name, r in filters(b['n']):
        target = smooth(bp['chartT'], r)
        C = V.ex.operator(ap['chartT'], target)[0] * F(ap['denom'], bp['denom'] * sum(r))
        if base is None:
            base = C
        require(C <= base, 'C <= base')
        require(C >= slope, 'C >= slope')
        rec = dict(filter=name, slack=len(r) - 1, weights=r, cost=str(C), log_cost=J.lg(C), saved_bits=J.lg(base / C))
        records.append(rec)
        if best is None or C < F(best['cost']):
            best = rec
        print(kind, N, M, name, 'logC', round(J.lg(C), 6), 'saved', round(J.lg(base / C), 6), flush=True)
    r = best['weights']
    lifts = []
    for c in bp['coeffs']:
        z = (c[0], (1 << b['H']) * c[1] - b['rho'] * c[0])
        lifts.append(lift(b, z, r))
    result = dict(kind=kind, oldN=N, newN=M, oldH=a['H'], newH=b['H'], fixed_image_slope_floor=str(slope), all_lift_saving_ceiling_bits=J.lg(base / slope), records=records, best=best, full_lifts=lifts)
    (HERE / ('smoothing_' + kind + '_' + str(N) + '_' + str(M) + '.json')).write_text(json.dumps(result, indent=2) + '\n')
    print('BEST', kind, N, M, best['filter'], round(best['saved_bits'], 6), flush=True)
    print('ANY SAME-IMAGE LIFT saving at most', round(J.lg(base / slope), 6), 'bits', flush=True)
if __name__ == '__main__':
    run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]))
