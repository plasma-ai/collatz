"""A common correction for the even-state and toll graphs; exact full energy.

No row of the original shifted graph is discarded from the final product.
The finite dictionary is enlarged from separate correlations to their products.
"""
from fractions import Fraction as Q
from pathlib import Path
import json
from sympy import Matrix, Rational
from .exit_tests import R, dot
OUT = Path(__file__).resolve().parents[1] / 'output'

def add(p, q, scale=Q(1)):
    r = dict(p)
    for m, z in q.items():
        r[m] = r.get(m, Q(0)) + scale * z
        if not r[m]:
            del r[m]
    return r

def positive(p):
    return {m: z for m, z in R.corr(p).items() if m[0] > 0}

def value(q):
    return Q(int(q.p), int(q.q))

def solve_trial(n, N, a=3, c=1, degree=1):
    xs = R.orbit(n, a, c, N)
    vs = [(a - 2) * x + c for x in xs]
    Z = {(t, Q(v)): Q(1) for t, v in enumerate(vs[:-1])}
    G = {(t, Q(v)): Q(1) for t, v in enumerate(vs[:-1]) if xs[t] % 2 == 0}
    H = {(t, Q(v + c)): Q(1) for t, v in enumerate(vs[:-1]) if xs[t] % 2 == 0}
    A = {(0, Q(1)): Q(1), (1, Q(a, 2)): Q(-1)}
    residual = R.mul(A, Z)
    rhs = {(0, Q(vs[0])): Q(1), (N, Q(vs[N])): Q(-1)}
    rhs = add(rhs, R.mul({(1, Q(1, 2)): Q(1)}, H))
    rhs = add(rhs, R.mul({(1, Q(a, 2)): Q(1)}, G), Q(-1))
    require(residual == rhs, 'exact mathematical obligation')
    pg, ph = (positive(G), positive(H))
    candidates = [('G', pg), ('H', ph)]
    if degree == 2:
        candidates += [('GG', R.mul(pg, pg)), ('GH', R.mul(pg, ph)), ('HH', R.mul(ph, ph))]
    candidates = [(name, p) for name, p in candidates if p]
    directions, names, images = ([], [], [])
    for name, p in candidates:
        ap, rp = (R.mul(A, p), R.mul(residual, p))
        trial = images + [(ap, rp)]
        mat = Matrix([[Rational(dot(x[0], y[0]) + dot(x[1], y[1])) for y in trial] for x in trial])
        if mat.det():
            names.append(name)
            directions.append(p)
            images.append((ap, rp))
    if not images:
        return dict(n=str(n), N=N, degree=degree, directions=[], energy=str(R.norm(A) + R.norm(residual)))
    gram = Matrix([[Rational(dot(x[0], y[0]) + dot(x[1], y[1])) for y in images] for x in images])
    beta = Matrix([Rational(dot(A, ap) + dot(residual, rp)) for ap, rp in images])
    alpha = [value(q) for q in gram.inv() * beta]
    k = {(0, Q(1)): Q(1)}
    for p, q in zip(directions, alpha):
        k = add(k, p, -q)
    h, hZ = (R.mul(A, k), R.mul(residual, k))
    require(hZ == R.mul(h, Z), 'exact mathematical obligation')
    require(h.get((0, Q(1))) == 1, 'exact mathematical obligation')
    require(all((t > 0 or (t, r) == (0, 1) for t, r in h)), 'exact mathematical obligation')
    E = R.norm(h) + R.norm(hZ)
    Epair = R.norm(k) + R.norm(R.mul(k, G)) + R.norm(R.mul(k, H))
    require(E <= 12 * Epair, 'exact mathematical obligation')
    E0 = R.norm(A) + R.norm(residual)
    expected = E0 - sum((q * value(b) for q, b in zip(alpha, beta)), Q(0))
    require(E == expected, 'exact mathematical obligation')
    return dict(n=str(n), a=a, c=c, N=N, K=len(G), degree=degree, directions=names, direction_terms=[len(p) for p in directions], alpha=list(map(str, alpha)), energy=str(E), energy_decimal=float(E), seed_energy=str(E0), multiplier_norm=str(R.norm(h)), product_norm=str(R.norm(hZ)), terminal_time=max((t for t, _ in hZ)), pair_energy=str(Epair))

def main():
    cases = [(27, 32, 3, 1, 1), (27, 32, 3, 1, 2), (27, 64, 3, 1, 1), (41, 8, 3, 1, 1), (41, 8, 3, 1, 2), (41, 10, 3, 1, 1), (41, 10, 3, 1, 2), (2 ** 20 - 1, 60, 3, 1, 1), (2 ** 20 - 1, 100, 3, 1, 1), (5, 12, 3, -1, 1), (13, 21, 5, 1, 1)]
    data = []
    for n, N, a, c, degree in cases:
        row = solve_trial(n, N, a, c, degree)
        data.append(row)
        print({k: row[k] for k in ('n', 'N', 'degree', 'directions', 'energy_decimal', 'seed_energy', 'direction_terms')}, flush=True)
    (OUT / 'paired_exit.json').write_text(json.dumps(data, indent=2) + '\n')
    return data
if __name__ == '__main__':
    main()

def require(condition, message):
    if not condition:
        raise RuntimeError(message)
