"""Full-constraint support and exhaustive lattice certificate verification.

No quotient optimizer, nullspace basis, hull search or lattice reduction is
used. Every obligation is an explicit check, including under Python -O.
"""

import gzip
import json
import math
from pathlib import Path

import flint

from tools import Checker

Q = flint.fmpq
CHECK = Checker(quiet=True)
HOME = Path(__file__).resolve().parents[1]
CASES = json.loads((HOME / 'assets' / 'cases.json').read_text())


def require(name, condition):
    if not CHECK.check(name, bool(condition)):
        raise ArithmeticError(name)


def asset(path):
    with gzip.open(path, 'rt') as stream:
        return json.load(stream)


def case_word(kind, requested_length):
    # Only retained letters are returned. No unobserved next bit is supplied.
    case = max(
        (x for x in CASES if x['family'] == kind), key=lambda x: len(x['prefix'])
    )
    return list(map(int, case['prefix'])), case['rational_seed'], case['a'], case['eta']


def series(letters):
    odd = 0
    for bit in letters:
        if bit:
            odd += 1
        else:
            yield odd


def residue(letters, bits, a, eta):
    require('residue uses only available letters', bits <= len(letters))
    modulus = 2**bits
    deposits = odds = 0
    for t, bit in enumerate(letters[:bits]):
        if bit:
            deposits = a * deposits % modulus
            odds += 1
        else:
            deposits = (deposits + eta * 2**t) % modulus
    return -deposits * pow(a**odds, -1, modulus) % modulus


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


def floor(x):
    return int(x.numerator) // int(x.denominator)


def ceil(x):
    return -floor(-x)


def full_space(kind, n, N):
    w, _, a, eta = case_word(kind, 4096)
    f = {}
    for e, j in enumerate(series(w)):
        if j > N + 1:
            break
        f[j] = f.get(j, 0) + eta * 2**e
    weights = [2**i * a ** (n - i) for i in range(n + 1)]
    A = [
        [Q(f.get(j - i, 0), weights[i]) for i in range(n + 1)] for j in range(n + 1, N)
    ]
    b = [
        sum((Q(weights[j] * f.get(j - i, 0), weights[i]) for j in range(i, n + 1)))
        for i in range(n + 1)
    ]
    return (A, b)


def in_rowspan(row, A):
    return flint.fmpq_mat(A + [row]).rank() == (flint.fmpq_mat(A).rank() if A else 0)


def polygons(path):
    data = asset(path)
    total = 0
    for p in data:
        A, b = full_space(p['kind'], p['n'], p['N'])
        rr, rank = flint.fmpq_mat(A).rref()
        pivots = [next((j for j in range(p['n'] + 1) if rr[i, j])) for i in range(rank)]
        free = [j for j in range(p['n'] + 1) if j not in pivots]

        def row_in_A(row):
            return all(
                (
                    row[j] == sum((row[pivots[i]] * rr[i, j] for i in range(rank)))
                    for j in free
                )
            )

        vertices = [tuple((Q(*x) for x in v)) for v in p['vertices']]
        require('polygon vertices are planar', all(len(v) == 2 for v in vertices))
        supports = {}
        for c in p['support_queries']:
            lam = c['lam']
            x = [Q(*v) for v in c['p']]
            u = [Q(*v) for v in c['dual']]
            h = Q(*c['h'])
            require(
                'full support certificate dimensions',
                len(lam) == 2 and len(x) == len(u) == p['n'] + 1,
            )
            require(
                'all((dot(row, x) == 0 for row in A))',
                all((dot(row, x) == 0 for row in A)),
            )
            functional = [lam[0] + lam[1] * v for v in b]
            require('dot(functional, x) == 1', dot(functional, x) == 1)
            require(
                'sum(map(abs, x)) == h and all((abs(v) <= 1 for v in u))',
                sum(map(abs, x)) == h and all((abs(v) <= 1 for v in u)),
            )
            require(
                'row_in_A([v - h * t for v, t in zip(u, functional)])',
                row_in_A([v - h * t for v, t in zip(u, functional)]),
            )
            vertex = (sum(x) / h, dot(b, x) / h)
            require(
                "vertex == tuple((Q(*v) for v in c['vertex']))",
                vertex == tuple((Q(*v) for v in c['vertex'])),
            )
            supports[tuple(lam)] = (1 / h, vertex)
            total += 1
        require(
            'all((v in [s[1] for s in supports.values()] for v in vertices))',
            all((v in [s[1] for s in supports.values()] for v in vertices)),
        )
        require(
            "len(vertices) >= 4 and len(p['facets']) == len(vertices)",
            len(vertices) >= 4 and len(p['facets']) == len(vertices),
        )
        for i, f in enumerate(p['facets']):
            lam, bb = (tuple(f['lam']), Q(*f['b']))
            require(
                'bb > 0 and supports[lam][0] == bb', bb > 0 and supports[lam][0] == bb
            )
            require(
                'dot(lam, vertices[i]) == dot(lam, vertices[(i + 1) % len(vertices)]) == bb',
                dot(lam, vertices[i])
                == dot(lam, vertices[(i + 1) % len(vertices)])
                == bb,
            )
            require(
                'all((dot(lam, v) <= bb for v in vertices))',
                all((dot(lam, v) <= bb for v in vertices)),
            )
            v = vertices[i]
            q = vertices[(i + 1) % len(vertices)]
            r = vertices[(i + 2) % len(vertices)]
            require(
                'det((q[0] - v[0], q[1] - v[1]), (r[0] - q[0], r[1] - q[1])) > 0',
                det((q[0] - v[0], q[1] - v[1]), (r[0] - q[0], r[1] - q[1])) > 0,
            )
        area = (
            sum(
                (
                    det(vertices[i], vertices[(i + 1) % len(vertices)])
                    for i in range(len(vertices))
                )
            )
            / 2
        )
        require("area == Q(*p['area']) > 0", area == Q(*p['area']) > 0)
    print(
        f'{path}: {len(data)} complete polygons, {total} full-constraint support witnesses passed'
    )
    return data


def selection(path, poly_data, formal=None):
    data = asset(path) if formal is None else formal
    by_key = {(p['kind'], p['n']): p for p in poly_data}
    total = 0
    for entry in data:
        p = by_key[entry['kind'], entry['n']]
        vertices = [tuple((Q(*x) for x in v)) for v in p['vertices']]
        facets = [([Q(lam) for lam in f['lam']], Q(*f['b'])) for f in p['facets']]

        def norm(z):
            return max((dot(lam, z) / b for lam, b in facets))

        B = entry['bits']
        w, seed, a, eta = case_word(entry['kind'], max(4096, B + 128))
        rho = residue(w, B if formal is None else B - 1, a, eta)
        if formal is None:
            require("rho == entry['rho']", rho == entry['rho'])
            require(
                "[row['V'] for row in entry['rows']] == list(range(B))",
                [row['V'] for row in entry['rows']] == list(range(B)),
            )
        else:
            require(
                "entry['rho'] % 2 ** (B - 1) == rho % 2 ** (B - 1)",
                entry['rho'] % 2 ** (B - 1) == rho % 2 ** (B - 1),
            )
            rho = entry['rho']
            seed = None
            require(
                "[row['V'] for row in entry['rows']] == [B - 1]",
                [row['V'] for row in entry['rows']] == [B - 1],
            )
        for row in entry['rows']:
            V = row['V']
            z = tuple(row['z'])
            h = Q(*row['h'])
            require('coset direction is planar', len(z) == 2)
            require(
                'math.gcd(*z) == 1 and norm(z) == h', math.gcd(*z) == 1 and norm(z) == h
            )
            require(
                '(z[0] * rho + z[1]) % 2 ** (V + 1) == 2 ** V',
                (z[0] * rho + z[1]) % 2 ** (V + 1) == 2**V,
            )
            require("Q(*row['gain']) == Q(2 ** V) / h", Q(*row['gain']) == Q(2**V) / h)
            require('not V or z[0] % 2', not V or z[0] % 2)
            off = row['offset']
            b1, b2 = row['basis']
            require(
                'complete planar offset and lattice basis',
                len(off) == len(b1) == len(b2) == 2,
            )
            require(
                '(off[0] * rho + off[1]) % 2 ** (V + 1) == 2 ** V',
                (off[0] * rho + off[1]) % 2 ** (V + 1) == 2**V,
            )
            require('not V or off[0] % 2', not V or off[0] % 2)
            for bv in (b1, b2):
                require(
                    '(bv[0] * rho + bv[1]) % 2 ** (V + 1) == 0',
                    (bv[0] * rho + bv[1]) % 2 ** (V + 1) == 0,
                )
                require('not V or bv[0] % 2 == 0', not V or bv[0] % 2 == 0)
            require(
                'abs(det(b1, b2)) == (2 ** (V + 2) if V else 2)',
                abs(det(b1, b2)) == (2 ** (V + 2) if V else 2),
            )
            H = Q(*row['initial_bound'])
            require('h <= H', h <= H)
            width = max((abs(det(v, b1)) for v in vertices))
            c, d = (det(off, b1), det(b2, b1))
            ends = sorted([(-H * width - c) / d, (H * width - c) / d])
            lo, hi = (ceil(ends[0]), floor(ends[1]))
            require(
                "row['transverse_interval'] == [lo, hi]",
                row['transverse_interval'] == [lo, hi],
            )
            excluded = row.get('excluded_linear')
            omitted = row.get('excluded_transverse_lines', [])
            require(
                "sorted([cc['k2'] for cc in row['lines']] + omitted) == list(range(lo, hi + 1))",
                sorted([cc['k2'] for cc in row['lines']] + omitted)
                == list(range(lo, hi + 1)),
            )
            if excluded is not None:
                require('root functional is planar', len(excluded) == 2)
                require('dot(excluded, z) != 0', dot(excluded, z) != 0)
                for k2 in omitted:
                    vv = tuple((off[j] + k2 * b2[j] for j in (0, 1)))
                    require(
                        'dot(excluded, vv) == dot(excluded, b1) == 0',
                        dot(excluded, vv) == dot(excluded, b1) == 0,
                    )
            else:
                require('not omitted', not omitted)
            minima = []
            for cc in row['lines']:
                v = tuple((off[j] + cc['k2'] * b2[j] for j in (0, 1)))
                real_min = abs(det(v, b1)) / width
                require(
                    "real_min == Q(*cc['real_min'])", real_min == Q(*cc['real_min'])
                )
                lower = []
                upper = []
                for lam, bb in facets:
                    aa, bb0 = (dot(lam, b1) / bb, dot(lam, v) / bb)
                    if aa > 0:
                        upper.append((real_min - bb0) / aa)
                    elif aa < 0:
                        lower.append((real_min - bb0) / aa)
                    else:
                        require('bb0 <= real_min', bb0 <= real_min)
                left, right = (max(lower), min(upper))
                require(
                    "left == Q(*cc['left']) <= right == Q(*cc['right'])",
                    left == Q(*cc['left']) <= right == Q(*cc['right']),
                )
                ks = (
                    [ceil(left)]
                    if ceil(left) <= floor(right)
                    else [floor(left), ceil(left)]
                )
                if excluded is not None:
                    slope, intercept = (dot(excluded, b1), dot(excluded, v))
                    require('slope or intercept', slope or intercept)
                    if slope:
                        bad = -Q(intercept) / slope
                        if bad.denominator == 1:
                            bad = int(bad)
                            ks = sorted(
                                set([k for k in ks if k != bad] + [bad - 1, bad + 1])
                            )
                require("ks == cc['integers']", ks == cc['integers'])
                options = [
                    (norm(tuple((v[j] + k * b1[j] for j in (0, 1)))), k) for k in ks
                ]
                hh, k = min(options)
                require("hh == Q(*cc['h'])", hh == Q(*cc['h']))
                require("cc['chosen'] in ks", cc['chosen'] in ks)
                zz = tuple((v[j] + cc['chosen'] * b1[j] for j in (0, 1)))
                require(
                    "norm(zz) == hh and tuple(cc['z']) == zz",
                    norm(zz) == hh and tuple(cc['z']) == zz,
                )
                require(
                    'excluded is None or dot(excluded, zz) != 0',
                    excluded is None or dot(excluded, zz) != 0,
                )
                minima.append(hh)
            require('min(minima) == h', min(minima) == h)
            raw = [(a - 2) * z[0], eta * z[0] + z[1]]
            g = math.gcd(*raw)
            require(
                "g == row['original_content'] and [x // g for x in raw] == row['original_primitive']",
                g == row['original_content']
                and [x // g for x in raw] == row['original_primitive'],
            )
            if seed:
                require(
                    'z[0] * seed[0] + z[1] * seed[1] != 0',
                    z[0] * seed[0] + z[1] * seed[1] != 0,
                )
            total += 1
        best = max(entry['rows'], key=lambda r: Q(*r['gain']))
        require(
            "entry['best'] == {k: best[k] for k in ('V', 'z', 'h', 'gain')}",
            entry['best'] == {k: best[k] for k in ('V', 'z', 'h', 'gain')},
        )
    if formal is None:
        print(
            f'{path}: {len(data)} global finite-prefix optima, {total} exact-valuation coset minima passed'
        )
    else:
        print(f'{path}: {total} formal next-bit coset minima passed')


def roots(path, poly_data):
    data = asset(path)
    count = 0
    formal = []
    for entry in data:
        A, b = full_space(entry['kind'], entry['n'], entry['N'])
        w, seed, a, eta = case_word(entry['kind'], max(4096, entry['bits'] + 128))
        n, B = (entry['n'], entry['bits'])
        weights = [2**i * a ** (n - i) for i in range(n + 1)]
        keys = ['minimum_lift', 'exact_bit_best_lift']
        if 'nonzero_minimum_lift' in entry:
            keys.append('nonzero_minimum_lift')
        for key in keys:
            c = entry[key]
            z, P, k = (c['z'], c['P'], c['content'])
            h = Q(*c['h'])
            require(
                'integer lift has its full stated degree',
                len(z) == 2 and len(P) == n + 1,
            )
            x = [Q(P[i] * weights[i], k) for i in range(n + 1)]
            u = [Q(*v) for v in c['dual']]
            require('integer lift dual has full dimension', len(u) == n + 1)
            require(
                'k > 0 and math.gcd(*z) == 1 and (math.gcd(k * z[0], k * z[1]) == k)',
                k > 0 and math.gcd(*z) == 1 and (math.gcd(k * z[0], k * z[1]) == k),
            )
            require(
                'all((dot(row, x) == 0 for row in A))',
                all((dot(row, x) == 0 for row in A)),
            )
            require('(sum(x), dot(b, x)) == tuple(z)', (sum(x), dot(b, x)) == tuple(z))
            require(
                'sum(map(abs, x)) == h and dot(u, x) == h and all((abs(v) <= 1 for v in u))',
                sum(map(abs, x)) == h
                and dot(u, x) == h
                and all((abs(v) <= 1 for v in u)),
            )
            require(
                'in_rowspan(u, A + [[Q(1)] * (n + 1), b])',
                in_rowspan(u, A + [[Q(1)] * (n + 1), b]),
            )
            count += 1
        c = entry['primitive_minimum']
        z = c['z']
        rho = residue(w, B, a, eta)
        require('(z[0] * rho + z[1]) % 2 ** B == 0', (z[0] * rho + z[1]) % 2**B == 0)
        raw = [(a - 2) * z[0], eta * z[0] + z[1]]
        g = math.gcd(*raw)
        pr = [x // g for x in raw]
        root = -pr[1] // pr[0] if pr[0] and -pr[1] % pr[0] == 0 else None
        require(
            "c['admissible_positive_root'] == (root if root is not None and root > 0 else None)",
            c['admissible_positive_root']
            == (root if root is not None and root > 0 else None),
        )
        zero = None if seed is None else z[0] * seed[0] + z[1] * seed[1] == 0
        require("c['actual_zero'] == zero", c['actual_zero'] == zero)
        families = [entry['formal_extensions']]
        if 'nonzero_extensions' in entry:
            families.append(entry['nonzero_extensions'])
            require(
                "seed and all((tuple(x['excluded_linear']) == tuple(seed) for x in entry['nonzero_extensions']))",
                seed
                and all(
                    (
                        tuple(x['excluded_linear']) == tuple(seed)
                        for x in entry['nonzero_extensions']
                    )
                ),
            )
            nz = min(entry['nonzero_extensions'], key=lambda x: Q(*x['h']))
            require(
                "nz['z'] == entry['nonzero_frontier']['z']",
                nz['z'] == entry['nonzero_frontier']['z'],
            )
            require(
                "Q(*nz['h']) == Q(*entry['nonzero_frontier']['h'])",
                Q(*nz['h']) == Q(*entry['nonzero_frontier']['h']),
            )
            require(
                "entry['nonzero_minimum_lift']['z'] == nz['z']",
                entry['nonzero_minimum_lift']['z'] == nz['z'],
            )
            require(
                "Q(*entry['nonzero_minimum_lift']['h']) == Q(*nz['h'])",
                Q(*entry['nonzero_minimum_lift']['h']) == Q(*nz['h']),
            )
            require(
                "seed and seed[0] * nz['z'][0] + seed[1] * nz['z'][1] != 0",
                seed and seed[0] * nz['z'][0] + seed[1] * nz['z'][1] != 0,
            )
        for family in families:
            for bit, ext in enumerate(family):
                row = dict(ext)
                raw = [(a - 2) * row['z'][0], eta * row['z'][0] + row['z'][1]]
                gg = math.gcd(*raw)
                row['original_content'] = gg
                row['original_primitive'] = [x // gg for x in raw]
                formal.append(
                    dict(
                        kind=entry['kind'],
                        n=n,
                        bits=B + 1,
                        rho=rho + bit * 2**B,
                        rows=[row],
                        best={k: row[k] for k in ('V', 'z', 'h', 'gain')},
                    )
                )
        best = min(entry['formal_extensions'], key=lambda x: Q(*x['h']))
        require(
            "c['z'] == best['z'] and Q(*c['h']) == Q(*best['h'])",
            c['z'] == best['z'] and Q(*c['h']) == Q(*best['h']),
        )
    print(f'{path}: {count} full integer lifts, image gcds and root gates passed')
    selection(path, poly_data, formal=formal)
