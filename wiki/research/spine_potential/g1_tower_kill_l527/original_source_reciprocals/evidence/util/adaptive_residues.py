"""Exact complete-lattice coefficient minima at three and four poles."""

from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm
from .arithmetic import minimize_one_parameter as minimize_line, outside, val
from .checking import require

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def xgcd(a, b):
    if b == 0:
        return abs(a), 1 if a >= 0 else -1, 0
    g, x, y = xgcd(b, a % b)
    return g, y, x - (a // b) * y


def row_reduction(row):
    """Columns U with row*U=(gcd(row),0,...,0), det(U)=+/-1."""
    size = len(row)
    columns = [[int(i == j) for i in range(size)] for j in range(size)]
    current = list(row)
    for j in range(1, size):
        x, y = current[0], current[j]
        if x == y == 0:
            continue
        g, s, t = xgcd(x, y)
        first, other = columns[0], columns[j]
        columns[0] = [s * u + t * v for u, v in zip(first, other)]
        columns[j] = [-(y // g) * u + (x // g) * v for u, v in zip(first, other)]
        current[0], current[j] = g, 0
    if current[0] < 0:
        columns[0] = [-x for x in columns[0]]
        current[0] = -current[0]
    require([dot(row, column) for column in columns] == [current[0]] + [0] * (size - 1), 'adaptive_residues.row_reduction: [dot(row, column) for column in columns] == [current[0]] + [0] * (size - 1)')
    return current[0], columns


def combine(basis, coefficients):
    return [sum(coefficients[j] * basis[j][i] for j in range(len(basis)))
            for i in range(len(basis[0]))]


def gs(basis):
    stars, norms, mu = [], [], []
    for i, vector in enumerate(basis):
        star = [F(x) for x in vector]
        row = [F(0)] * len(basis)
        for j in range(i):
            row[j] = dot(vector, stars[j]) / norms[j]
            star = [x - row[j] * y for x, y in zip(star, stars[j])]
        stars.append(star)
        norms.append(dot(star, star))
        mu.append(row)
        require(norms[-1] > 0, 'adaptive_residues.gs: norms[-1] > 0')
    return stars, norms, mu


def nearest(x):
    return (x + F(1, 2)).numerator // (x + F(1, 2)).denominator


def lll(basis):
    basis = [list(b) for b in basis]
    k, steps = 1, 0
    while k < len(basis):
        steps += 1
        require(steps < 10000, 'adaptive_residues.lll: steps < 10000')
        for j in range(k - 1, -1, -1):
            _, _, mu = gs(basis)
            q = nearest(mu[k][j])
            if q:
                basis[k] = [x - q * y for x, y in zip(basis[k], basis[j])]
        _, norms, mu = gs(basis)
        if norms[k] >= (F(3, 4) - mu[k][k - 1] ** 2) * norms[k - 1]:
            k += 1
        else:
            basis[k], basis[k - 1] = basis[k - 1], basis[k]
            k = max(1, k - 1)
    return basis, steps


def setup(fixture, size, kind):
    p = fixture["multiplier"]
    raw = fixture["banks"][:size]
    w = [val(x, p) for x in raw]
    n = [x // p**v for x, v in zip(raw, w)]
    e = [s - v for s, v in zip(fixture["S"][:size], w)]
    clocks = fixture["N"][:size]
    emin, terminal = min(e), max(clocks)
    scale = F(p**emin, 2**terminal) if emin >= 0 else F(1, p**(-emin) * 2**terminal)
    f = [p**(ee - emin) * 2**(terminal - nn) for ee, nn in zip(e, clocks)]
    bank_lcm = lcm(*(abs(x) for x in n))
    z = [ff * (bank_lcm // nn) for ff, nn in zip(f, n)]
    reciprocal = [scale * F(ff, nn) for ff, nn in zip(f, n)]
    require(reciprocal == [1 / (fixture['M'] + q) for q in fixture['Q'][:size]], "adaptive_residues.setup: reciprocal == [1 / (fixture['M'] + q) for q in fixture['Q'][:size]]")
    if kind == "bank":
        _, columns = row_reduction(n)
        basis = [[nn * b for nn, b in zip(n, column)] for column in columns[1:]]
    else:
        q = [zz - z[0] for zz in z[1:]]
        d, columns = row_reduction(q)
        factor = bank_lcm // gcd(bank_lcm, d)
        columns[0] = [factor * x for x in columns[0]]
        basis = [[-sum(column)] + column for column in columns]
    for c in basis:
        require(sum(c) == 0 and dot(z, c) % bank_lcm == 0, 'adaptive_residues.setup: sum(c) == 0 and dot(z, c) % bank_lcm == 0')
        if kind == "bank":
            require(all((cc % nn == 0 for cc, nn in zip(c, n))), 'adaptive_residues.setup: all((cc % nn == 0 for cc, nn in zip(c, n)))')
    sorted_r = sorted(reciprocal)
    half = size // 2
    dual = sum(sorted_r[-half:]) - sum(sorted_r[:half])
    require(dual > 0, 'adaptive_residues.setup: dual > 0')
    return dict(p=p, n=n, e=e, N=clocks, emin=emin, T=terminal, scale=scale,
                L=bank_lcm, z=z, R=reciprocal, basis=basis, dual=dual, kind=kind)


def image_integer(data, c):
    top = dot(data["z"], c)
    require(top % data['L'] == 0, "adaptive_residues.image_integer: top % data['L'] == 0")
    return top // data["L"]


def canonical(data, c):
    j = image_integer(data, c)
    if not j:
        return None
    if j < 0:
        c, j = [-x for x in c], -j
    return (max(abs(x) for x in c), j, sum(abs(x) for x in c), tuple(c))


def initial_candidates(data, basis):
    candidates = [canonical(data, c) for c in basis]
    n = data["n"]
    for i in range(len(n)):
        for j in range(i + 1, len(n)):
            c = [0] * len(n)
            c[i], c[j] = 1, -1
            if data["kind"] == "bank":
                factor = lcm(abs(n[i]), abs(n[j]))
            else:
                value = data["R"][i] - data["R"][j]
                factor = outside(value.denominator, data["p"])
            c = [factor * x for x in c]
            candidates.append(canonical(data, c))
    return min(x for x in candidates if x is not None)


def rank_two_minimum(data, basis):
    images = [image_integer(data, c) for c in basis]
    index, columns = row_reduction(images)
    particular = combine(basis, columns[0])
    zero = combine(basis, columns[1])
    require(image_integer(data, particular) == index, 'adaptive_residues.rank_two_minimum: image_integer(data, particular) == index')
    require(image_integer(data, zero) == 0, 'adaptive_residues.rank_two_minimum: image_integer(data, zero) == 0')
    first = minimize_line(particular, zero, [1] * len(particular))
    best = min(initial_candidates(data, basis), canonical(data, first))
    count = int(F(best[0]) * data["dual"] / (data["scale"] * index))
    require(count <= 100000, 'adaptive_residues.rank_two_minimum: count <= 100000')
    for multiple in range(1, count + 1):
        base = [multiple * x for x in particular]
        candidate = minimize_line(base, zero, [1] * len(base))
        best = min(best, canonical(data, candidate))
    return best, dict(image_classes=count, enumeration_nodes=0, image_index=index)


def rank_three_minimum(data, basis):
    best = initial_candidates(data, basis)
    _, norms, mu = gs(basis)
    dimension, ambient = len(basis), len(basis[0])
    coordinates = [0] * dimension
    nodes = 0

    def recurse(level, partial):
        nonlocal best, nodes
        nodes += 1
        require(nodes <= 1000000, 'adaptive_residues.recurse: nodes <= 1000000', 'Exact enumeration exceeded its exact enumeration cap')
        limit = ambient * best[0] ** 2
        remaining = F(limit) - partial
        if remaining < 0:
            return
        if level < 0:
            c = combine(basis, coordinates)
            if max(abs(x) for x in c) <= best[0]:
                candidate = canonical(data, c)
                if candidate is not None:
                    best = min(best, candidate)
            return
        center = -sum(F(coordinates[j]) * mu[j][level] for j in range(level + 1, dimension))
        radius_square = remaining / norms[level]
        radius = isqrt(radius_square.numerator // radius_square.denominator) + 1
        middle = nearest(center)
        require(radius <= 1000000, 'adaptive_residues.recurse: radius <= 1000000', 'Enumeration interval exceeded its exact cap')
        for distance in range(radius + 2):
            choices = (middle,) if distance == 0 else (middle - distance, middle + distance)
            for coordinate in choices:
                term = norms[level] * (F(coordinate) - center) ** 2
                if term <= remaining:
                    coordinates[level] = coordinate
                    recurse(level - 1, partial + term)
        coordinates[level] = 0

    recurse(dimension - 1, F(0))
    return best, dict(image_classes=None, enumeration_nodes=nodes,
                      image_index=gcd(*(image_integer(data, c) for c in basis)))


def result(fixture, size, kind):
    data = setup(fixture, size, kind)
    basis, steps = lll(data["basis"])
    if len(basis) == 2:
        best, metadata = rank_two_minimum(data, basis)
    else:
        best, metadata = rank_three_minimum(data, basis)
    height, j, l1, c = best
    c = list(c)
    require(sum(c) == 0, 'adaptive_residues.result: sum(c) == 0')
    require(image_integer(data, c) == j, 'adaptive_residues.result: image_integer(data, c) == j')
    h = gcd(*(abs(x) for x in c))
    primitive = [x // h for x in c]
    primitive_value = data["scale"] * F(j, h)
    denominator_outside = outside(primitive_value.denominator, data["p"])
    require(gcd(h, 2 * data['p']) == 1, "adaptive_residues.result: gcd(h, 2 * data['p']) == 1")
    require(denominator_outside == h // gcd(h, j), 'adaptive_residues.result: denominator_outside == h // gcd(h, j)')
    paid_height = (height // h) * denominator_outside
    require(F(paid_height) * data['dual'] >= data['scale'], "adaptive_residues.result: F(paid_height) * data['dual'] >= data['scale']")
    require(F(sum((abs(x) for x in primitive)) * denominator_outside) * (max(data['R']) - min(data['R'])) >= 2 * data['scale'], "adaptive_residues.result: F(sum((abs(x) for x in primitive)) * denominator_outside) * (max(data['R']) - min(data['R'])) >= 2 * data['scale']")
    if kind == "outside":
        require(gcd(h, j) == 1, 'adaptive_residues.result: gcd(h, j) == 1')
        require(denominator_outside == h, 'adaptive_residues.result: denominator_outside == h')
        require(paid_height == height, 'adaptive_residues.result: paid_height == height')
    if kind == "bank":
        b = [cc // nn for cc, nn in zip(c, data["n"])]
        require(gcd(*(abs(x) for x in b)) == 1, 'adaptive_residues.result: gcd(*(abs(x) for x in b)) == 1')
        require(sum((nn * bb for nn, bb in zip(data['n'], b))) == 0, "adaptive_residues.result: sum((nn * bb for nn, bb in zip(data['n'], b))) == 0")
        # The full-source affine root identity, with every original clock retained.
        lam = [F(fixture["multiplier"]**ee, 2**nn) for ee, nn in zip(data["e"], data["N"])]
        carry = [F(nn) - ll * fixture["M"] for nn, ll in zip(data["n"], lam)]
        require(fixture['M'] * dot(b, lam) + dot(b, carry) == 0, "adaptive_residues.result: fixture['M'] * dot(b, lam) + dot(b, carry) == 0")
    else:
        b = None
    if fixture["name"] in ("seed_seven", "minus_cycle", "five_cycle"):
        # Independent direct search at the returned tiny coefficient height.
        brute = None
        for prefix in product(range(-height, height + 1), repeat=size - 1):
            cc = list(prefix) + [-sum(prefix)]
            if abs(cc[-1]) > height:
                continue
            if kind == "bank" and any(x % n for x, n in zip(cc, data["n"])):
                continue
            if dot(data["z"], cc) % data["L"]:
                continue
            candidate = canonical(data, cc)
            if candidate is not None:
                brute = candidate if brute is None else min(brute, candidate)
        require(brute[:3] == best[:3], 'adaptive_residues.result: brute[:3] == best[:3]')
    record = dict(fixture=fixture["name"], poles=size, lattice=kind,
                  minimum_height=height, minimum_height_bits=height.bit_length(),
                  image_integer=j, image_integer_bits=j.bit_length(),
                  coefficients=c, bank_weights=b, residue_content=h,
                  primitive_coefficients=primitive, primitive_height=height // h,
                  primitive_image=str(primitive_value), primitive_image_numerator=primitive_value.numerator,
                  primitive_image_denominator=primitive_value.denominator,
                  outside_denominator=denominator_outside,
                  fully_paid_height=paid_height, fully_paid_height_bits=paid_height.bit_length(),
                  unscaled_image=str(data["scale"] * j),
                  source_dual_lower=str(data["scale"] / data["dual"]),
                  image_quantum=str(data["scale"]),
                  source_m=fixture["M"], original_clocks=data["N"], ternary_exponents=data["e"],
                  lll_steps=steps, **metadata)
    return record


def run(fixtures):
    records = []
    for fixture in fixtures:
        for size in (3, 4):
            for kind in ('bank', 'outside'):
                record = result(fixture, size, kind)
                records.append(record)
    for fixture in fixtures:
        rows = [r for r in records if r['fixture'] == fixture['name']]
        for size in (3, 4):
            bank = next((r for r in rows if r['poles'] == size and r['lattice'] == 'bank'))
            out = next((r for r in rows if r['poles'] == size and r['lattice'] == 'outside'))
            require(out['minimum_height'] <= bank['fully_paid_height'], "adaptive_residues.run: out['minimum_height'] <= bank['fully_paid_height']")
        for kind in ('bank', 'outside'):
            smaller = next((r for r in rows if r['poles'] == 3 and r['lattice'] == kind))
            larger = next((r for r in rows if r['poles'] == 4 and r['lattice'] == kind))
            require(larger['minimum_height'] <= smaller['minimum_height'], "adaptive_residues.run: larger['minimum_height'] <= smaller['minimum_height']")
    return records
