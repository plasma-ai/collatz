"""Exact retained finite checks; output is diagnostic, never a premise."""
from common import ASSETS, OUTPUT, require, load_basis
from pathlib import Path
import sys, json
from math import gcd, isqrt, log2
from fractions import Fraction
from flint import fmpz_mat, fmpz_poly, fmpq_poly, fmpq
HERE = ASSETS
from pencil import coords, polypair, hnf, M
from common import norm2, egcd
sys.set_int_max_str_digits(0)

def exact_svp(rows):
    n = len(rows)
    G = [[sum((x * y for x, y in zip(a, b))) for b in rows] for a in rows]
    mu = [[Fraction(0) for _ in rows] for _ in rows]
    gso = []
    for i in range(n):
        for j in range(i):
            mu[i][j] = (G[i][j] - sum((mu[i][l] * mu[j][l] * gso[l] for l in range(j)))) / gso[j]
        gso.append(Fraction(G[i][i]) - sum((mu[i][l] ** 2 * gso[l] for l in range(i))))
    radius2 = min((G[i][i] for i in range(n)))
    coeff = [0] * n
    best = radius2
    witness = None
    count = nodes = 0

    def visit(i, rem):
        nonlocal best, witness, count, nodes
        nodes += 1
        if i < 0:
            count += 1
            if any(coeff):
                v = [sum((coeff[j] * rows[j][l] for j in range(n))) for l in range(len(rows[0]))]
                vv = sum((x * x for x in v))
                require(vv <= radius2, 'vv <= radius2')
                if vv <= best:
                    best = vv
                    witness = v
            return
        z = sum((mu[j][i] * coeff[j] for j in range(i + 1, n)))
        aa, bb = (z.numerator, z.denominator)
        rr = rem / gso[i]
        R = isqrt(rr.numerator * bb * bb // rr.denominator)
        for q in range(-((R + aa) // bb), (R - aa) // bb + 1):
            coeff[i] = q
            rest = rem - (q + z) ** 2 * gso[i]
            require(rest >= 0, 'rest >= 0')
            visit(i - 1, rest)
        coeff[i] = 0
    visit(n - 1, Fraction(radius2))
    require(witness is not None, 'witness is not None')
    return {'minimum_norm2': str(best), 'radius2': str(radius2), 'points_including_zero': count, 'nodes': nodes, 'witness': list(map(str, witness))}

def main(k):
    T = 4 ** k - 1
    c = (T - 1) // 2
    b = 2 * k + 21
    h = c + b
    m = (b - 1) // 2
    dat = json.loads((ASSETS / f'pencil_{k}.json').read_text())
    d = int(dat['d'])
    ds = int(dat['delta']) // 2
    m0, m1, n0, n1 = map(int, dat['pencil'])
    V = [tuple((fmpz_poly(p) for p in U)) for U in dat['minimal_pair']]
    N1, N2 = map(norm2, V)
    D2 = Fraction(4 * (c + 2) ** 2 * N1 * N2, int(dat['delta']) ** 2)
    ri = pow((m0 * n1 - m1 * n0) % d, -1, d)

    def coord(U, length=b):
        z = coords(U, *V, T, length)
        require(all((x % 2 == 0 for x in z)), 'all((x % 2 == 0 for x in z))')
        return [x // 2 for x in z]

    def rec(z):
        ell = len(z) // 2
        f, j = (fmpz_poly(z[:ell]), fmpz_poly(z[ell:]))
        out = []
        for a in range(2):
            pp = f * V[0][a] + j * V[1][a]
            require(all((int(x) % ds == 0 for x in pp.coeffs())), 'all((int(x) % ds == 0 for x in pp.coeffs()))')
            out.append(pp // ds)
        return tuple(out)

    def allchecks(z):
        ell = len(z) // 2
        u = [ri * (n1 * z[i] - m1 * z[ell + i]) % d for i in range(ell)]
        v = [ri * (-n0 * z[i] + m0 * z[ell + i]) % d for i in range(ell)]
        return [v[0], u[-1]] + [(v[i] - u[i - 1]) % d for i in range(1, ell)]

    def check_content(z):
        require(not any(allchecks(z)), 'not any(allchecks(z))')
        r = gcd(*z)
        if not r:
            return
        primitive = [x // r for x in z]
        e = d // gcd(d, *allchecks(primitive))
        require(r % e == 0, 'r % e == 0')
        U = rec(z)
        actual = gcd(*(int(x) for P in U for x in P.coeffs()))
        require(actual == r // e, 'actual == r // e')
    shift = []
    for i in range(b - 1):
        rr = [0] * (2 * b)
        rr[i] = m0
        rr[i + 1] = m1
        rr[b + i] = n0
        rr[b + i + 1] = n1
        shift.append(rr)
    dI = [[d * int(i == j) for j in range(2 * b)] for i in range(2 * b)]
    total_checks = 0
    for sign in (1, -1):
        L = hnf(dI + [[x + sign * y for x, y in zip(shift[i], shift[b - 2 - i])] for i in range(m)])
        require(len(L) == 2 * b, 'len(L) == 2 * b')
        for z in L:
            check_content(z)
            U = rec(z)
            vv = [[z[i], z[b + i]] for i in range(b)]
            previous = [[0, 0], [0, 0]]
            pieces = []
            rebuilt = [fmpz_poly([]), fmpz_poly([])]
            for i in range(m):
                e0 = [x - y for x, y in zip(vv[i], previous[1])]
                e1 = [sign * x - y for x, y in zip(vv[b - 1 - i], previous[0])]
                zz = [e0[0], e1[0], e0[1], e1[1]]
                require(not any(allchecks(zz)), 'not any(allchecks(zz))')
                W = rec(zz)
                require(norm2(W) <= 2 * b * D2 * norm2(U), 'norm2(W) <= 2 * b * D2 * norm2(U)')
                pp = fmpz_poly([int(j == i) + sign * int(j == b - 2 - i) for j in range(b - 1)])
                for a in range(2):
                    rebuilt[a] += pp * W[a]
                pieces.append(W)
                previous = [e0, e1]
            centre = [vv[m][a] - previous[1][a] - sign * previous[0][a] for a in range(2)]
            require(all((x % d == 0 for x in centre)), 'all((x % d == 0 for x in centre))')
            Z = rec(centre)
            require(norm2(Z) <= 2 * b * D2 * norm2(U), 'norm2(Z) <= 2 * b * D2 * norm2(U)')
            pp = fmpz_poly([int(j == m) for j in range(m + 1)])
            for a in range(2):
                rebuilt[a] += pp * Z[a]
            require(tuple(rebuilt) == U, 'tuple(rebuilt) == U')
            total_checks += 1
    L2 = hnf([[d * int(i == j) for i in range(4)] for j in range(4)] + [[m0, m1, n0, n1]])
    small = [rec(z) for z in L2]
    n = c + 2
    rows = [[int(U[0][i]) for i in range(n + 1)] + [int(U[1][i]) for i in range(n)] for U in small]
    rows = [list(map(int, rr)) for rr in fmpz_mat(rows).lll().tolist()]
    certificate = exact_svp(rows)
    low = 0.5 * log2(int(certificate['minimum_norm2']))
    dlog = 0.5 * (log2(D2.numerator) - log2(D2.denominator))
    pj = json.loads((HERE / f'projective_{k}.json').read_text())
    W = tuple((fmpz_poly(list(map(int, p))) for p in pj['best']['output']))
    lift = int(pj['best']['same_class_lift_content'])
    check_content(coord(tuple((lift * p for p in W))))
    scalar = int(pj['best']['scalar'])
    RR = fmpz_mat([[d, 0], [scalar, 1]]).lll()
    rrows = [list(map(int, rr)) for rr in RR.tolist()]
    candidates = [(max(abs(scalar), 1), scalar, 1)]
    for aa in range(-8, 9):
        for bb in range(-8, 9):
            p, q = [aa * rrows[0][j] + bb * rrows[1][j] for j in range(2)]
            if p and q and (gcd(q, d) == 1):
                gg = gcd(p, q)
                p //= gg
                q //= gg
                require((p - q * scalar) % d == 0, '(p - q * scalar) % d == 0')
                candidates.append((max(abs(p), abs(q)), p, q))
    _, p, q = min(candidates)
    require((p - q * scalar) % d == 0, '(p - q * scalar) % d == 0')
    seedrow = load_basis(k)['P'][0]
    U = polypair(seedrow, h)
    wrow = [int(W[0][i]) for i in range(h + 1)] + [int(W[1][i]) for i in range(h)]
    smith = fmpz_mat([seedrow, wrow]).snf()
    minors_gcd = abs(int(smith[0, 0] * smith[1, 1]))
    require(minors_gcd > 0, 'minors_gcd > 0')
    combination_contents = []
    for sgn in (1, -1):
        E = tuple((p * uu + sgn * q * ww for uu, ww in zip(U, W)))
        cc = gcd(*(int(x) for pp in E for x in pp.coeffs()))
        require(minors_gcd % cc == 0, 'minors_gcd % cc == 0')
        combination_contents.append(str(cc))
    result = {'k': k, 'b': b, 'full_signed_basis_checks': total_checks, 'D2_bound': [str(D2.numerator), str(D2.denominator)], 'log_D_bound': dlog, 'low_grade_svp': certificate, 'low_grade_min_log': low, 'signed_min_lower_log': low - dlog - 0.5 * log2(2 * b), 'transverse_graph_min_lower_log': low - dlog - 0.5 * log2(2 * b) - 1, 'projective_scalar_rational_lift': [str(p), str(q)], 'scalar_lift_log': log2(max(abs(p), abs(q))), 'coefficient_wedge_gcd': str(minors_gcd), 'desymmetrization_contents': combination_contents}
    OUTPUT.joinpath((HERE / f'decomposition_{k}.json').name).write_text(json.dumps(result, indent=2) + '\n')
    print({key: value for key, value in result.items() if key not in ('D2_bound', 'low_grade_svp', 'projective_scalar_rational_lift')}, flush=True)
if __name__ == '__main__':
    main(int(sys.argv[1]))
