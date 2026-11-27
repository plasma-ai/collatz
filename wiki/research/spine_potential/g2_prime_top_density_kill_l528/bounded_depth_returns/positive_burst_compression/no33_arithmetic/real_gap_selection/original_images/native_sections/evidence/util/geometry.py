"""Exact witnesses for polynomial geometry, relative escape and fibre obstructions."""

import json
import random
from pathlib import Path

from flint import fmpq_mat, fmpz_mat, fmpz_poly, nmod_mat

from util.model import delta, exponents, kernel, norm, originals, price, profiles, require, restore, word

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
T = fmpz_poly([0, 1])


def load(name):
    return json.loads((ASSETS / name).read_text())


def weights(n):
    lo, hi = profiles(n)
    return [b - a for a, b in zip(lo, hi)]


def degree(v, w):
    return max((p.degree() - w[k], k) for k, p in enumerate(v) if p)


def check_row(n, bits, data):
    v = list(map(fmpz_poly, data))
    require(len(v) == 2 * n + 1, 'complete polynomial row')
    e = exponents(n, bits)
    for a in range(n):
        require(not sum((T ** e[a][k] * p for k, p in enumerate(v)), fmpz_poly([])),
                'exact imposed polynomial identity')
    return v


def determinant(rows):
    a = [row[:] for row in rows]
    prior, sign = fmpz_poly([1]), 1
    for k in range(len(a) - 1):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return fmpz_poly([])
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j], rem = divmod(a[i][j] * a[k][k] - a[i][k] * a[k][j], prior)
                require(not rem, 'exact Bareiss division')
        prior = a[k][k]
    return sign * a[-1][-1]


def order(p):
    return next(j for j in range(p.degree() + 1) if p[j])


def initial(e, cols):
    m = len(cols)
    tau = sum(e[a][k] for a, k in enumerate(cols))
    f0, f1 = 1, 1
    for a in range(m - 1):
        k, l = cols[a:a + 2]
        flat = e[a][l] + e[a + 1][k] == e[a][k] + e[a + 1][l]
        f0, f1 = f1, f1 - int(flat) * f0
    p = determinant([[T ** e[a][k] for k in cols] for a in range(m)])
    require(p[tau] == f1 and (not p or order(p) >= tau), 'path matching coefficient and tropical minimum')
    return tau, p


def relative_initial():
    rng = random.Random(99)
    checks = 0
    for n in range(2, 9):
        for _ in range(6):
            bits = word(n, 'zero')
            for j in range(6 * n, 9 * n):
                bits[j] = rng.randrange(2)
            e = exponents(n, bits)
            for c in (0, n // 2, n):
                initial(e, list(range(c, c + n + 1)))
                checks += 1
            initial(e, sorted(rng.sample(range(2 * n + 1), n + 1)))
            checks += 1
    require(checks == 168, 'complete stated initial-minor domain')
    data = load('relative_initial.json')['witness']
    n, c, bits = data['n'], data['c'], data['prefix']
    require((n, c) == (16, 15), 'retained native resonance support')
    pols = [[] for _ in range(c)] + data['polynomials'] + [[] for _ in range(n - c)]
    v = check_row(n, bits, pols)
    e = exponents(n, bits)
    u = sum((T ** e[n][k] * p for k, p in enumerate(v)), fmpz_poly([]))
    require(min(e[n][k] + order(p) for k, p in enumerate(v) if p) == 0, 'individual relative order zero')
    require(order(u) == 3 and [int(u[j]) for j in range(3, 11)] == [-3, -21, -50, 1, 261, 534, 40, -1649],
            'native resonance exact initial terms')
    tau, det = initial(e, list(range(c, c + n + 1)))
    require(tau == 328 and order(det) == 333 and det[333] == 3, 'extended determinant resonance')
    for b, depth, paid in ((3, 7, True), (5, 6, False)):
        z, d, _ = restore(n, bits, pols, b)
        require(d == 648 and delta(n, bits, z, b) == depth, 'complete degree and relative native depth')
        first, second = originals(n, bits, z, b)
        bill, precision = price(n, z, b)
        require(first != 129 * second and abs(first - 129 * second) <= bill,
                'complete original escape and direct price')
        require((bill < precision) == paid, 'ternary payment and native-five negative control')


def constant_fibres():
    cases = load('weighted_sections.json')
    for n, label, cutoff, want in ((6, 'mask21845', 7, 8), (10, 'expensive', 2, 1)):
        case = next(c for c in cases if (c['n'], c['label'], c['cutoff']) == (n, label, cutoff))
        pols = case['basis']
        caps = [max(len(v[k]) for v in pols) for k in range(2 * n + 1)]
        b = fmpz_mat([[c for k, p in enumerate(v) for c in p + [0] * (caps[k] - len(p))] for v in pols])
        constants = fmpz_mat([[p[0] if p else 0 for p in v] for v in pols])
        h = constants.hnf()
        active = [i for i in range(h.nrows()) if any(h[i, j] for j in range(h.ncols()))]
        free = list(range(1, 2 * n, 2)) + [2 * n]
        image = fmpz_mat([[h[i, j] for j in free] for i in active])
        require(len(active) == n + 1 and abs(int(image.det())) == want, 'exact constant image index')
        if n == 6:
            target = fmpq_mat([[0, 1, 0, 0, 0, 0, 0]])
            coordinates = target * fmpq_mat(image).inv()
            require(any(coordinates[0, j].denominator != 1 for j in range(n + 1)),
                    'prescribed small constant has no integral lift')
            require(nmod_mat(image, 3).rank() == n + 1, 'constant image still spans the native fibre')
            continue
        data = load('constant_fibre.json')
        require(data['caps'] == caps, 'retained coefficient flattening')
        witness = next(r for r in data['rows'] if r['free_column'] == 20)
        x = fmpz_mat([[int(c) for c in witness['lift_coefficients']]])
        z = fmpz_mat([[int(c) for c in witness['shift_generator']]])
        coords = fmpq_mat(x) * fmpq_mat(b.transpose()) * fmpq_mat(b * b.transpose()).inv()
        require(all(coords[0, j].denominator == 1 for j in range(coords.ncols()))
                and coords * fmpq_mat(b) == fmpq_mat(x), 'exact integral affine lift membership')
        offsets, at = [], 0
        for cap in caps:
            offsets.append(at)
            at += cap
        require([int(x[0, j]) for j in offsets] == [0] * 20 + [1], 'prescribed e20 constant vector')
        zero = kernel(constants.transpose()) * b
        require(zero.nrows() == 1 and (zero == z or zero == -z), 'primitive full zero-constant generator')
        xx, xz, zz = int((x * x.transpose())[0, 0]), int((x * z.transpose())[0, 0]), int((z * z.transpose())[0, 0])
        require(2 * abs(xz) <= zz and xx > 21 * 2 ** 840, 'exact closest-lift lower bound')
        e = exponents(n, case['prefix'])
        useful = [v for v in pols if sum(p[0] for k, p in enumerate(v) if p and e[n][k] == 0) % 3]
        require(any(max(sum(abs(c) for c in p) for p in v) < 2 ** 43
                    and norm(n, restore(n, case['prefix'], v)[0]) < 2 ** 45 for v in useful),
                'same complete box has an inexpensive unrestricted native-unit row')


    repair = load('degree_three_lift.json')
    require(repair['prefix'] == word(10, 'expensive'), 'degree-three repair prefix')
    polys = repair['polynomials']
    check_row(10, repair['prefix'], polys)
    require([p[0] if p else 0 for p in polys] == [0] * 20 + [1], 'same e20 affine fibre')
    z, d, mass = restore(10, repair['prefix'], polys)
    require(d == 3 and mass < 2 ** 43, 'exact extra-degree repair price')
    require(delta(10, repair['prefix'], z) == 0, 'extra-degree repair native escape')
    bill, precision = price(10, z)
    require(bill < precision, 'extra-degree repair full ternary payment')


def gaussian_rows(n):
    g = [fmpz_poly([1])]
    for m in range(1, n + 1):
        g = [(g[j] if j < len(g) else fmpz_poly([]))
             + (T ** (m - j) * g[j - 1] if j else fmpz_poly([])) for j in range(m + 1)]
    result = []
    for j in range(n + 1):
        v = [fmpz_poly([]) for _ in range(2 * n + 1)]
        for l in range(n + 1):
            v[j + l] = (-1) ** (n - l) * T ** ((l - j) ** 2 // 4) * g[l]
        result.append(v)
    return result


def degree_obstruction():
    for n in range(2, 13):
        bits, w = word(n, 'zero'), weights(n)
        for j, v in enumerate(gaussian_rows(n)):
            data = [list(map(int, p.coeffs())) for p in v]
            check_row(n, bits, data)
            require(degree(v, w)[0] == -j * (n - j), 'Gaussian weighted degree')
            require(max(sum(abs(c) for c in p) for p in data) <= 2 ** n, 'Gaussian coefficient mass')
            require(delta(n, bits, restore(n, bits, data)[0]) == 0, 'Gaussian native escape')
    n, bits, w, cutoff = 4, word(4, 'right'), weights(4), 5
    stable = gaussian_rows(n)[1:]
    for v in stable:
        check_row(n, bits, [list(map(int, p.coeffs())) for p in v])
    require(fmpz_mat([[int(p(2)) for p in v] for v in stable]).rank() == 4, 'four independent stable directions')
    e = exponents(n, bits)
    slots = [(j, k) for k in range(9) for j in range(cutoff + w[k] + 1)]
    height = max(cutoff + w[k] + e[a][k] for a in range(n) for k in range(9)) + 1
    mat = nmod_mat(n * height, len(slots), 1000003)
    for col, (j, k) in enumerate(slots):
        for a in range(n):
            mat[(j + e[a][k]) * n + a, col] = 1
    require(len(slots) - mat.rank() == 34, 'complete cutoff-five rational dimension')
    data = load('gaussian_sections.json')['right_n4']['circuit_coefficients'] + [[] for _ in range(4)]
    v = check_row(n, bits, data)
    require(v[0] and degree(v, w)[0] == 6, 'new fifth direction first appears at degree six')


def circuit_quotients():
    for filename in ('circuit_reduction.json', 'local_saturation.json'):
        for case in load(filename):
            n, label = case['n'], case['label']
            bits, w = word(n, label), weights(n)
            rows = [check_row(n, bits, data) for data in case['polynomials']]
            leads = [degree(v, w) for v in rows]
            require(len(rows) == n + 1 and len({k for _, k in leads}) == n + 1,
                    'distinct weighted leading positions and rational independence')
            for data in case['polynomials']:
                z = restore(n, bits, data)[0]
                require(delta(n, bits, z) <= 12 * n + 2, 'retained reduction keeps useful native escape')
            if n == 6:
                require(any(degree(v, w)[0] == 1 and delta(n, bits, restore(n, bits, data)[0]) == 4
                            and norm(n, restore(n, bits, data)[0]) < 2 ** 7
                            for v, data in zip(rows, case['polynomials'])), 'finite degree-one repair')
                continue
            total = sum(d for d, _ in leads)
            expected = {'mask237124727': 1501, 'expensive': 1578}
            if filename == 'local_saturation.json':
                expected = {'mask237124727': 1496, 'expensive': 1545}
                for at in (0, 1, -1):
                    require(fmpz_mat([[int(p(at)) for p in v] for v in rows]).rank() == n + 1,
                            'no remaining relation at the three tested linear factors')
            else:
                cutoff = 0 if label.startswith('mask') else 2
                full = next(c for c in load('weighted_sections.json')
                            if (c['n'], c['label'], c['cutoff']) == (n, label, cutoff))
                const = fmpz_mat([[p[0] if p else 0 for p in v] for v in full['basis']])
                require(const.rank() == n + 1, 'complete cutoff spans the rational module')
                minimal_sum = (n + 1) * (cutoff + 1) - len(full['basis'])
                require(total - minimal_sum == (1507 if cutoff == 0 else 1557), 'polynomial quotient dimension')
            require(total == expected[label], 'exact circuit degree sum')
