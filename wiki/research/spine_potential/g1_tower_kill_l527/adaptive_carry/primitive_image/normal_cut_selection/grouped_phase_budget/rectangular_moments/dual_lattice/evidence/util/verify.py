"""Recheck dual-lattice witnesses without simplex, Gauss reduction, or float tests."""
from exact_checks import require
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
import sys
from first_tests import coefficients, source, word
from transference import sqrtfloor
sys.set_int_max_str_digits(0)
OUT = Path(__file__).resolve().parents[1] / 'assets'

def data_for(kind, N, D):
    if kind == 'periodic':
        w = [1, 1, 1, 0] * 100
    elif kind == 'minus_cycle':
        w = [1, 1, 0] * 200
    else:
        w = word(kind)
    cs = coefficients(w, N + 1)
    weighted = [F(c * 2 ** k, 3 ** k) for k, c in enumerate(cs)]
    beta, acc = ([], F(1))
    for x in weighted:
        acc += x
        beta.append(acc)
    H = [t for t, bit in enumerate(w) if bit][N] + 1
    return (w, weighted, beta[:D + 1], H, source(w[:H]))

def lp_check(rec, weighted, beta, N, D):
    p, q, Gamma = (F(rec['p']), F(rec['q']), F(rec['Gamma']))
    u, lam = (list(map(F, rec['u'])), list(map(F, rec['dual'])))
    require(len(u) == D + 1 and len(lam) == N - D - 1 and (sum(map(abs, u)) == 1), 'len(u) == D + 1 and len(lam) == N - D - 1 and (sum(map(abs, u)) == 1)')
    require(all((sum((u[k] * weighted[k + l] for k in range(D + 1))) == 0 for l in range(1, N - D))), 'all((sum((u[k] * weighted[k + l] for k in range(D + 1))) == 0 for l in range(1, N - D)))')
    residual = [p + q * beta[k] - sum((lam[l - 1] * weighted[k + l] for l in range(1, N - D))) for k in range(D + 1)]
    require(max(map(abs, residual)) == Gamma > 0, 'max(map(abs, residual)) == Gamma > 0')
    require(sum(((p + q * beta[k]) * u[k] for k in range(D + 1))) == Gamma, 'sum(((p + q * beta[k]) * u[k] for k in range(D + 1))) == Gamma')
    if 'image' in rec:
        require(list(map(F, rec['image'])) == [sum(u), sum((x * y for x, y in zip(u, beta)))], "list(map(F, rec['image'])) == [sum(u), sum((x * y for x, y in zip(u, beta)))]")
    return (Gamma, (sum(u), sum((x * y for x, y in zip(u, beta)))))

def primal_check(forms, w, weighted, beta, N, D, H, rho):
    Q = 1 << H
    costs, images, roots = ([], [], [])
    for form in forms:
        a, b, m = (int(form['a']), int(form['b']), int(form['multiple']))
        p = list(map(F, form['coefficients']))
        require(len(p) == D + 1, 'len(p) == D + 1')
        u = [p[D - k] * 2 ** (D - k) * 3 ** k for k in range(D + 1)]
        require(sum(u) == a and sum((x * y for x, y in zip(u, beta))) == b, 'sum(u) == a and sum((x * y for x, y in zip(u, beta))) == b')
        require(all((sum((u[k] * weighted[k + l] for k in range(D + 1))) == 0 for l in range(1, N - D))), 'all((sum((u[k] * weighted[k + l] for k in range(D + 1))) == 0 for l in range(1, N - D)))')
        cost = sum(map(abs, u))
        require(cost == F(form['cost']), "cost == F(form['cost'])")
        L = lcm(*(x.denominator for x in p))
        require(L == int(form['full_gcd']) and gcd(L * a, L * b) == L, "L == int(form['full_gcd']) and gcd(L * a, L * b) == L")
        require(gcd(*(int(L * x) for x in p)) == 1, 'gcd(*(int(L * x) for x in p)) == 1')
        require(a % 6 == 3 and b % 3 and (gcd(a, b) == 1), 'a % 6 == 3 and b % 3 and (gcd(a, b) == 1)')
        require(a * rho + b == m * Q and m != 0, 'a * rho + b == m * Q and m != 0')
        require(form['exact_valuation_at_representative'] == H + (abs(m) & -abs(m)).bit_length() - 1, "form['exact_valuation_at_representative'] == H + (abs(m) & -abs(m)).bit_length() - 1")
        v = form['exact_valuation_on_word']
        if rho in (27, 16063):
            require(v + 1 <= 160, 'v + 1 <= 160')
            require(source(w[:v + 1]) == rho % (1 << v + 1), 'source(w[:v + 1]) == rho % (1 << v + 1)')
        require(v >= H and (a * source(w[:v + 1]) + b) % (1 << v + 1) == 1 << v, 'v >= H and (a * source(w[:v + 1]) + b) % (1 << v + 1) == 1 << v')
        root = -F(b, a)
        require(root.denominator % 3 == 0, 'root.denominator % 3 == 0')
        roots.append(str(root))
        costs.append(cost)
        images.append((a, b))
    require(images[0][0] * images[1][1] - images[1][0] * images[0][1], 'images[0][0] * images[1][1] - images[1][0] * images[0][1]')
    return (F(Q) / max(costs), roots)

def audit_endpoint(path):
    rec = read_asset(path)
    N, D, H = (rec['N'], rec['D'], rec['H'])
    w, weighted, beta, h, rho = data_for(rec['kind'], N, D)
    require(h == H and rho == int(rec['M']), "h == H and rho == int(rec['M'])")
    Q = 1 << H
    J = F(rec['exact_dual_minimum'])
    cert = rec['dual_minimum_certificate']
    cols = cert['coordinate_columns']
    require(abs(cols[0][0] * cols[1][1] - cols[1][0] * cols[0][1]) == 1, 'abs(cols[0][0] * cols[1][1] - cols[1][0] * cols[0][1]) == 1')
    points = [[Q * c[0] + rho * c[1] + c[1] * beta[0], Q * c[0] + rho * c[1] + c[1] * beta[-1]] for c in cols]
    dot = lambda a, b: sum((x * y for x, y in zip(a, b)))
    vv, vz, zz = (dot(points[0], points[0]), dot(points[0], points[1]), dot(points[1], points[1]))
    perp = zz - vz * vz / vv
    radius2 = F(cert['radius_squared'])
    require(perp > 0 and radius2 >= 2 * J * J, 'perp > 0 and radius2 >= 2 * J * J')
    jb, ib = (sqrtfloor(radius2 / perp), sqrtfloor(radius2 / vv) + 1)
    values = []
    minimizers = []
    for j in range(-jb, jb + 1):
        center = -F(j) * vz / vv
        base = center.numerator // center.denominator
        for i in range(base - ib, base + ib + 2):
            if not (i or j):
                continue
            quad = i * i * vv + 2 * i * j * vz + j * j * zz
            if quad > radius2:
                continue
            l, q = [i * x + j * y for x, y in zip(*cols)]
            p = Q * l + rho * q
            value = max(abs(p + q * beta[0]), abs(p + q * beta[-1]))
            values.append(value)
            if value == J:
                minimizers.append((p, q))
    require(min(values) == J, 'min(values) == J')
    p, q = map(int, rec['minimizing_pin'])
    if rec['kind'] == 'tm' and N in (40, 80):
        require(set(minimizers) == {(p, q), (-p, -q)}, 'set(minimizers) == {(p, q), (-p, -q)}')
    require((p - q * rho) % Q == 0 and max(abs(p + q * beta[0]), abs(p + q * beta[-1])) == J, '(p - q * rho) % Q == 0 and max(abs(p + q * beta[0]), abs(p + q * beta[-1])) == J')
    gain, roots = primal_check(rec['paired_forms'], w, weighted, beta, N, D, H, rho)
    require(gain == F(rec['paired_gain']) and J / 28 <= gain <= J, "gain == F(rec['paired_gain']) and J / 28 <= gain <= J")
    oddgain, oddroots = primal_check(rec['odd_multiple_forms'], w, weighted, beta, N, D, H, rho)
    require(oddgain == F(rec['odd_multiple_paired_gain']), "oddgain == F(rec['odd_multiple_paired_gain'])")
    require(all((int(x['multiple']) % 2 for x in rec['odd_multiple_forms'])), "all((int(x['multiple']) % 2 for x in rec['odd_multiple_forms']))")
    return dict(path=path.name, J=str(J), gain=str(gain), pin_gcd=gcd(p, q), positive_roots=sum((F(r) > 0 for r in roots + oddroots)), roots=roots + oddroots)

def audit_contact(path):
    rec = read_asset(path)
    N, D, H = (rec['N'], rec['D'], rec['H'])
    w, weighted, beta, h, rho = data_for(rec['kind'], N, D)
    require(h == H and rho == int(rec['rho']), "h == H and rho == int(rec['rho'])")
    Q = 1 << H
    J = F(rec['exact_dual_minimum'])
    for r in rec['lp_certificates']:
        p, q = (int(r['p']), int(r['q']))
        require((p or q) and (p - q * rho) % Q == 0, '(p or q) and (p - q * rho) % Q == 0')
    verified = [lp_check(r, weighted, beta, N, D) for r in rec['lp_certificates']]
    require(min((x[0] for x in verified)) == J, 'min((x[0] for x in verified)) == J')
    require(any(([r['p'], r['q']] == rec['minimizing_pin'] and F(r['Gamma']) == J for r in rec['lp_certificates'])), "any(([r['p'], r['q']] == rec['minimizing_pin'] and F(r['Gamma']) == J for r in rec['lp_certificates']))")
    require([int(rec['source_lp_certificate']['p']), int(rec['source_lp_certificate']['q'])] == [rho, 1], "[int(rec['source_lp_certificate']['p']), int(rec['source_lp_certificate']['q'])] == [rho, 1]")
    require(lp_check(rec['source_lp_certificate'], weighted, beta, N, D)[0] >= J, "lp_check(rec['source_lp_certificate'], weighted, beta, N, D)[0] >= J")
    from flint import fmpq_mat
    fm = lambda x: fmpq_mat([[str(y) for y in row] for row in x])
    A = fm([[weighted[k + l] for l in range(1, N - D)] for k in range(D + 1)])
    V = fm([[1, beta[k]] for k in range(D + 1)])
    projected = V - A * (A.transpose() * A).solve(A.transpose() * V)
    C = V.transpose() * projected
    cols = rec['ellipse']['reduced_coordinate_columns']
    require(abs(cols[0][0] * cols[1][1] - cols[1][0] * cols[0][1]) == 1, 'abs(cols[0][0] * cols[1][1] - cols[1][0] * cols[0][1]) == 1')
    Y = fm([[Q * c[0] + rho * c[1] for c in cols], [c[1] for c in cols]])
    G = Y.transpose() * C * Y
    vv, vz, zz = (F(str(G[0, 0])), F(str(G[0, 1])), F(str(G[1, 1])))
    require([[str(vv), str(vz)], [str(vz), str(zz)]] == rec['ellipse']['reduced_gram'], "[[str(vv), str(vz)], [str(vz), str(zz)]] == rec['ellipse']['reduced_gram']")
    perp = zz - vz * vz / vv
    radius2 = F(rec['ellipse']['radius_squared'])
    require(perp > 0 and radius2 >= (D + 1) * J * J, 'perp > 0 and radius2 >= (D + 1) * J * J')
    jb, ib = (sqrtfloor(radius2 / perp), sqrtfloor(radius2 / vv) + 1)
    seen = 0
    for j in range(-jb, jb + 1):
        center = -F(j) * vz / vv
        base = center.numerator // center.denominator
        for i in range(base - ib, base + ib + 2):
            if gcd(i, j) != 1:
                continue
            quad = i * i * vv + 2 * i * j * vz + j * j * zz
            if quad > (D + 1) * J * J:
                continue
            l, q = [i * x + j * y for x, y in zip(*cols)]
            p = Q * l + rho * q
            if q < 0 or (q == 0 and p < 0):
                continue
            seen += 1
            require(max((abs(p * image[0] + q * image[1]) for _, image in verified)) >= J, 'max((abs(p * image[0] + q * image[1]) for _, image in verified)) >= J')
    require(rec['primal_lift'] == 'least_quadratic', "rec['primal_lift'] == 'least_quadratic'")
    for form in rec['paired_forms'] + rec['odd_multiple_forms']:
        u = projected * C.solve(fm([[int(form['a'])], [int(form['b'])]]))
        form['coefficients'] = [str(F(str(u[D - k, 0])) / (2 ** k * 3 ** (D - k))) for k in range(D + 1)]
    gain, roots = primal_check(rec['paired_forms'], w, weighted, beta, N, D, H, rho)
    require(gain == F(rec['paired_gain']) and gain <= J, "gain == F(rec['paired_gain']) and gain <= J")
    oddgain, oddroots = primal_check(rec['odd_multiple_forms'], w, weighted, beta, N, D, H, rho)
    require(oddgain == F(rec['odd_multiple_paired_gain']), "oddgain == F(rec['odd_multiple_paired_gain'])")
    require(all((int(x['multiple']) % 2 for x in rec['odd_multiple_forms'])), "all((int(x['multiple']) % 2 for x in rec['odd_multiple_forms']))")
    return dict(path=path.name, J=str(J), gain=str(gain), final_ellipse_vectors=seen, positive_roots=sum((F(r) > 0 for r in roots + oddroots)), roots=roots + oddroots)

def audit_actual_root_price(path):
    rec = read_asset(path)
    kind, N, D, H = (rec['kind'], rec['N'], rec['D'], rec['H'])
    w, weighted, beta, h, rho = data_for(kind, N, D)
    require(h == H and rho == int(kind[4:]), 'h == H and rho == int(kind[4:])')
    Q = 1 << H
    original = read_asset(OUT / f'dual_{kind}_{N}_{D}.json.gz')
    certificate = dict(p=str(rho), q='1', Gamma=original['Gamma'], u=original['u'], dual=[str(F(x) / F(scale)) for x, scale in zip(original['lambda_scaled'], original['column_scales'])])
    J, _ = lp_check(certificate, weighted, beta, N, D)
    root = list(map(F, original['root_lift']))
    require(sum(root) == 1 and sum((x * y for x, y in zip(root, beta))) == -rho, 'sum(root) == 1 and sum((x * y for x, y in zip(root, beta))) == -rho')
    require(all((sum((root[k] * weighted[k + l] for k in range(D + 1))) == 0 for l in range(1, N - D))), 'all((sum((root[k] * weighted[k + l] for k in range(D + 1))) == 0 for l in range(1, N - D)))')
    price = sum(map(abs, root)) * J / Q
    require(price == F(rec['relative_root_price']) < 1, "price == F(rec['relative_root_price']) < 1")
    require(J == F(rec['exact_dual_minimum']), "J == F(rec['exact_dual_minimum'])")
    gain, roots = primal_check(rec['paired_forms'], w, weighted, beta, N, D, H, rho)
    require(gain == F(rec['paired_gain']) and J / 28 <= gain <= J, "gain == F(rec['paired_gain']) and J / 28 <= gain <= J")
    oddgain, oddroots = primal_check(rec['odd_multiple_forms'], w, weighted, beta, N, D, H, rho)
    require(oddgain == F(rec['odd_multiple_paired_gain']), "oddgain == F(rec['odd_multiple_paired_gain'])")
    return dict(path=path.name, J=str(J), gain=str(gain), relative_root_price=str(price), positive_roots=sum((F(r) > 0 for r in roots + oddroots)), roots=roots + oddroots)

def read_asset(path):
    import gzip
    with gzip.open(path, 'rt') as handle:
        return json.load(handle)
