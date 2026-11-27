"""Exact quotient coefficient norm with more than two free coefficients.

For a full-spark r by N contact matrix, the section of the weighted l1 ball
has vertices on the (r+1)-column circuits. Project their complete original
images, take the exact rational convex hull, and optimize the full odd source
lattice in this quotient norm. This is finite coverage, not a cofinal bound.
"""

import itertools
import math
from fractions import Fraction
from pathlib import Path
from time import monotonic

from flint import ctx, fmpq_mat, fmpz_mat
from flint import fmpq as Q
from repair_tests import coefficient_kernel, evaluate, old

ctx.threads = 1
HERE = Path(__file__).resolve().parents[1] / 'output'
jm = old.jm
require = old.require


def det(v, w):
    return v[0] * w[1] - v[1] * w[0]


def source_residue(ds, gs, bits, multiplier=3, eta=1):
    t = o = C = 0
    for d, g in zip(ds, gs):
        for bit, count in ((1, d), (0, g)):
            for _ in range(count):
                if bit:
                    C = multiplier * C + eta * 2**t
                    o += 1
                t += 1
                if t == bits:
                    return -C * pow(multiplier**o, -1, 2**bits) % 2**bits
    raise AssertionError('source word must extend through the guard')


def convex_hull(records):
    unique = {tuple(map(str, x['point'])): x for x in records}
    pts = sorted(unique.values(), key=lambda x: tuple(x['point']))

    def cross(a, b, c):
        return det(
            [x - y for x, y in zip(b['point'], a['point'])],
            [x - y for x, y in zip(c['point'], a['point'])],
        )

    def half(points):
        out = []
        for point in points:
            while len(out) >= 2 and cross(out[-2], out[-1], point) <= 0:
                out.pop()
            out.append(point)
        return out

    return half(pts)[:-1] + half(list(reversed(pts)))[:-1]


def run(
    family,
    degree,
    contacts,
    ds=None,
    gs=None,
    source_M=None,
    start=None,
    multiplier=3,
    eta=1,
):
    began = monotonic()
    if ds is None:
        ds, gs = old.tm(200) if family == 'tm' else old.irregular(200)
    start = 2 * degree if start is None else start
    a, integer_rows, _ = coefficient_kernel(ds, gs, degree, contacts, start, multiplier)
    aq = [Q(x.numerator, x.denominator) for x in a]
    heads = [sum(aq[: start - i + 1]) for i in range(degree + 1)]
    D = ds[0]
    weights = [Q((multiplier - 1) * multiplier**D) + 2**D * h for h in heads]
    E = [
        [-(multiplier**D) * (multiplier - 2)] * len(heads),
        [-eta * multiplier**D - eta * 2**D * h for h in heads],
    ]
    C = [
        [aq[k - i] for i in range(degree + 1)]
        for k in range(start + 1, start + contacts + 1)
    ]
    for cols in itertools.combinations(range(degree + 1), contacts):
        require(
            fmpz_mat([[row[j] for j in cols] for row in integer_rows]).det(),
            'fmpz_mat([[row[j] for j in cols] for row in integer_rows]).det()',
        )
    circuits = []
    for cols in itertools.combinations(range(degree + 1), contacts + 1):
        v = [
            (-1) ** j
            * int(
                fmpz_mat(
                    [[row[k] for k in cols if k != cols[j]] for row in integer_rows]
                ).det()
            )
            for j in range(contacts + 1)
        ]
        common = math.gcd(*v)
        b = [0] * (degree + 1)
        for j, k in enumerate(cols):
            b[k] = v[j] // common
        pair = [sum((x * y for x, y in zip(row, b))) for row in E]
        charge = sum((abs(x) * w for x, w in zip(b, weights)))
        require(charge > 0, 'charge > 0')
        if not any(pair):
            continue
        for sign in (1, -1):
            circuits.append(
                dict(
                    point=[sign * x / charge for x in pair],
                    lift=[Q(sign * x) / charge for x in b],
                )
            )
    hull = convex_hull(circuits)
    count = len(hull)
    if count == 2:
        require(source_M is not None, 'source_M is not None')
        require(
            all((p[0] * source_M + p[1] == 0 for p in [h['point'] for h in hull])),
            "all((p[0] * source_M + p[1] == 0 for p in [h['point'] for h in hull]))",
        )
        result = dict(
            family=family,
            degree=degree,
            contacts=contacts,
            image_rank=1,
            exact_root=str(source_M),
            multiplier=multiplier,
            eta=eta,
        )
        print(result, flush=True)
        return result
    require(count >= 4 and count % 2 == 0, 'count >= 4 and count % 2 == 0')
    points = [v['point'] for v in hull]
    require(
        all(
            (
                points[i + count // 2] == [-x for x in points[i]]
                for i in range(count // 2)
            )
        ),
        'all((points[i + count // 2] == [-x for x in points[i]] for i in range(count // 2)))',
    )
    polar = []
    for p, q in zip(points, points[1:] + points[:1]):
        determinant = det(p, q)
        require(determinant > 0, 'determinant > 0')
        polar.append([(q[1] - p[1]) / determinant, (p[0] - q[0]) / determinant])
    norm_rows = [
        [(y - x) / 2 for x, y in zip(polar[i], polar[(i + 1) % count])]
        for i in range(count // 2)
    ]
    for z in ([1, 0], [0, 1], [2, -3], [-4, 5], *points):
        require(
            sum((abs(sum((x * y for x, y in zip(row, z)))) for row in norm_rows))
            == max((sum((x * y for x, y in zip(row, z))) for row in polar)),
            'sum((abs(sum((x * y for x, y in zip(row, z)))) for row in norm_rows)) == max((sum((x * y for x, y in zip(row, z))) for row in polar))',
        )
    compressed_columns = None
    if family == 'shallow_burst':
        aug = C + E
        normalized = [[row[i] / weights[i] for row in aug] for i in range(degree + 1)]
        left, right = (normalized[1], normalized[degree])
        axis = next((j for j, (x, y) in enumerate(zip(left, right)) if x != y))
        for point in normalized[1:]:
            t = (point[axis] - left[axis]) / (right[axis] - left[axis])
            require(0 <= t <= 1, '0 <= t <= 1')
            require(
                point == [(1 - t) * x + t * y for x, y in zip(left, right)],
                'point == [(1 - t) * x + t * y for x, y in zip(left, right)]',
            )
        compressed_columns = [0, 1, degree]
        square = fmpq_mat([[row[i] for i in compressed_columns] for row in aug])
        sol = square.solve(fmpq_mat([[0, 0], [1, 0], [0, 1]]))
        for point in points:
            cost = sum(
                (
                    weights[k] * abs(sum((sol[i, j] * point[j] for j in range(2))))
                    for i, k in enumerate(compressed_columns)
                )
            )
            require(cost == 1, 'cost == 1')
    trailing = list(range(degree - contacts - 1, degree + 1))
    square = fmpq_mat([[row[j] for j in trailing] for row in C + E])
    rhs = fmpq_mat([[0, 0]] * contacts + [[1, 0], [0, 1]])
    dilation = None
    if square.det():
        solution = square.solve(rhs)
        trailing_rows = [
            [weights[k] * solution[i, j] for j in range(2)]
            for i, k in enumerate(trailing)
        ]
        dilation = max(
            (
                sum(
                    (abs(sum((x * y for x, y in zip(row, z)))) for row in trailing_rows)
                )
                for z in points
            )
        )
        require(dilation >= 1, 'dilation >= 1')
    local = jm.local_kernel(C)
    image = jm.lib.two_free.matmul(E, local)
    cols = list(zip(*image))
    determinants = [det(v, w) for v, w in itertools.combinations(cols, 2)]
    H = min((jm.v2q(x) for x in determinants if x))
    require(
        min((jm.v2q(x) for x in image[0] if x)) == 0,
        'min((jm.v2q(x) for x in image[0] if x)) == 0',
    )
    source = source_residue(ds, gs, H + 200, multiplier, eta)
    if source_M is not None:
        require(
            source == source_M % (1 << H + 200), 'source == source_M % (1 << H + 200)'
        )
    actual = min((jm.v2q(A * source + B) for A, B in cols if A * source + B))
    require(actual == H, 'actual == H')
    reduced, Z = jm.normalized_chart(norm_rows, source % (1 << H), H)
    minima = jm.lib.minima.certified_minima(reduced)
    forms = []
    for v in minima['vectors']:
        pair = [sum((x * y for x, y in zip(row, v))) for row in Z]
        common = math.gcd(*(int(x) for x in pair))
        pair = [x / common for x in pair]
        charge = sum(
            (abs(sum((x * y for x, y in zip(row, pair)))) for row in norm_rows)
        )
        chosen = None
        for i in range(count):
            p, q = (points[i], points[(i + 1) % count])
            alpha, beta = (det(pair, q) / det(p, q), det(p, pair) / det(p, q))
            if alpha >= 0 and beta >= 0:
                b = [
                    alpha * x + beta * y
                    for x, y in zip(hull[i]['lift'], hull[(i + 1) % count]['lift'])
                ]
                require(alpha + beta == charge, 'alpha + beta == charge')
                require(
                    sum((abs(x) * w for x, w in zip(b, weights))) == charge,
                    'sum((abs(x) * w for x, w in zip(b, weights))) == charge',
                )
                require(
                    [sum((x * y for x, y in zip(row, b))) for row in E] == pair,
                    '[sum((x * y for x, y in zip(row, b))) for row in E] == pair',
                )
                clear = math.lcm(*(int(x.q) for x in b))
                bint = [int(x * clear) for x in b]
                g = math.gcd(*bint)
                bint = [x // g for x in bint]
                if source_M is not None and pair[0] * source_M + pair[1] == 0:
                    raw = [sum((x * y for x, y in zip(row, bint))) for row in E]
                    image_clear = math.lcm(*(int(Q(x).q) for x in raw))
                    integer_pair = [int(x * image_clear) for x in raw]
                    content = math.gcd(*integer_pair)
                    require(
                        [Q(x, content) for x in integer_pair] == pair,
                        '[Q(x, content) for x in integer_pair] == pair',
                    )
                    require(
                        Q(image_clear, content)
                        * sum((abs(x) * w for x, w in zip(bint, weights)))
                        == charge,
                        'Q(image_clear, content) * sum((abs(x) * w for x, w in zip(bint, weights))) == charge',
                    )
                    chosen = dict(
                        pair=list(map(str, pair)),
                        charge=str(charge),
                        exact_zero=True,
                        root=str(source_M),
                        H=None,
                        paid_gain=None,
                        b=list(map(str, bint)),
                        coefficient_gcd=math.gcd(*bint),
                        clearing=str(image_clear),
                        content=str(content),
                    )
                    break
                chosen = evaluate(a, bint, ds, start, contacts, multiplier, eta)
                require(chosen, 'chosen')
                require(
                    Fraction(chosen['charge'])
                    == Fraction(int(charge.p), int(charge.q)),
                    "Fraction(chosen['charge']) == Fraction(int(charge.p), int(charge.q))",
                )
                val = (int(pair[0]) * source + int(pair[1])) % (1 << H + 200)
                require(
                    val and old.v2(Fraction(val)) == chosen['H'],
                    "val and old.v2(Fraction(val)) == chosen['H']",
                )
                break
        require(chosen, 'chosen')
        forms.append(chosen)
    out = dict(
        family=family,
        degree=degree,
        contacts=contacts,
        nullity=degree + 1 - contacts,
        circuits=len(circuits) // 2,
        vertices=count,
        H=H,
        minima=minima,
        forms=forms,
        trailing_dilation=None if dilation is None else str(dilation),
        exact_compression_columns=compressed_columns,
        seconds=monotonic() - began,
    )
    print(
        family,
        degree,
        contacts,
        'dim',
        out['nullity'],
        'vertices',
        count,
        'H',
        H,
        'gains',
        [None if x['paid_gain'] is None else round(x['paid_gain'], 4) for x in forms],
        'trailing_dilation',
        None if dilation is None else float(dilation),
        'seconds',
        round(out['seconds'], 2),
        flush=True,
    )
    return out
