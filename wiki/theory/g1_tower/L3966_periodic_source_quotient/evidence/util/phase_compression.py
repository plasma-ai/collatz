"""Exact periodic-column compression, including the original 2-local image.

The comparisons are finite identities, not a cofinal independent-pair bound.
Every column remains at the original first run. No new bank is substituted.
"""

import itertools
import math
from time import monotonic

import exact as qh
from flint import ctx, fmpq_mat, fmpz_mat
from flint import fmpq as Q

ctx.threads = 1

require = qh.require


def integer_rows(matrix):
    out = []
    for row in matrix:
        den = math.lcm(*(int(Q(x).q) for x in row))
        ints = [int(x * den) for x in row]
        g = math.gcd(*ints)
        out.append([x // g if g else x for x in ints])
    return out


def row_basis(matrix):
    basis = []
    for row in matrix:
        if fmpq_mat(basis + [row]).rank() > len(basis):
            basis.append(list(row))
    return basis


def norm_hull(C, E, weights):
    """All circuits, including non-full-spark matrices and singleton circuits."""
    C = row_basis(C)
    rank, width = (len(C), len(weights))
    rows = integer_rows(C)
    records = []
    supports = []
    for size in range(1, rank + 2):
        for cols in itertools.combinations(range(width), size):
            sub = [[row[j] for j in cols] for row in rows]
            basis = row_basis(sub)
            if len(basis) != size - 1:
                continue
            if size == 1:
                v = [1]
            else:
                v = [
                    (-1) ** j
                    * int(
                        fmpz_mat(
                            [[x for k, x in enumerate(row) if k != j] for row in basis]
                        ).det()
                    )
                    for j in range(size)
                ]
            if not all(v):
                continue
            g = math.gcd(*v)
            b = [Q(0)] * width
            for col, value in zip(cols, v):
                b[col] = Q(value // g)
            require(
                all((sum((x * y for x, y in zip(row, b))) == 0 for row in C)),
                'all((sum((x * y for x, y in zip(row, b))) == 0 for row in C))',
            )
            pair = [sum((x * y for x, y in zip(row, b))) for row in E]
            if not any(pair):
                continue
            charge = sum((abs(x) * w for x, w in zip(b, weights)))
            supports.append(cols)
            for sign in (-1, 1):
                records.append(
                    dict(
                        point=[sign * x / charge for x in pair],
                        lift=[sign * x / charge for x in b],
                    )
                )
    hull = qh.convex_hull(records)
    if len(hull) < 4:
        return dict(hull=hull, rank=int(bool(hull)), circuits=len(supports))
    points = [rec['point'] for rec in hull]
    n = len(points)
    require(n % 2 == 0, 'n % 2 == 0')
    polar = []
    for p, q in zip(points, points[1:] + points[:1]):
        det = qh.det(p, q)
        require(det > 0, 'det > 0')
        polar.append([(q[1] - p[1]) / det, (p[0] - q[0]) / det])
    norm_rows = [
        [(y - x) / 2 for x, y in zip(polar[i], polar[(i + 1) % n])]
        for i in range(n // 2)
    ]
    for z in points + [[Q(1), Q(0)], [Q(0), Q(1)], [Q(2), Q(-3)]]:
        require(
            sum((abs(sum((x * y for x, y in zip(row, z)))) for row in norm_rows))
            == max((sum((x * y for x, y in zip(row, z))) for row in polar)),
            'sum((abs(sum((x * y for x, y in zip(row, z)))) for row in norm_rows)) == max((sum((x * y for x, y in zip(row, z))) for row in polar))',
        )
    return dict(hull=hull, rank=2, circuits=len(supports), rows=norm_rows)


def image_data(C, E, source):
    C = row_basis(C)
    K = qh.jm.local_kernel(C)
    J = qh.jm.lib.two_free.matmul(E, K)
    cols = list(zip(*J))
    dets = [qh.det(a, b) for a, b in itertools.combinations(cols, 2)]
    ds = [qh.jm.v2q(x) for x in dets if x]
    vals = [A * source + B for A, B in cols]
    return dict(
        rank=2 if ds else 1,
        determinant=min(ds) if ds else None,
        slope=min((qh.jm.v2q(A) for A, B in cols if A)),
        value=min((qh.jm.v2q(x) for x in vals if x), default=None),
    )


def make_data(ds, gs, degree, contacts, start, multiplier=3, eta=1, prefix=None):
    a = qh.moments(ds, gs, len(ds), multiplier)
    a = [Q(x.numerator, x.denominator) for x in a]
    heads = [sum(a[: start - i + 1]) for i in range(degree + 1)]
    T, o, b0 = prefix if prefix is not None else (0, 0, 0)
    require(
        prefix is None or (multiplier, eta) == (3, 1),
        'prefix is None or (multiplier, eta) == (3, 1)',
    )
    D = ds[0]
    slope = multiplier ** (D + o) * (multiplier - 2)
    constant = multiplier**D * (b0 + eta * 2**T)
    head_scale = eta * 2 ** (T + D)
    E = [[-Q(slope)] * len(heads), [-Q(constant) - head_scale * h for h in heads]]
    weights = [Q(abs(slope) + abs(constant)) + abs(head_scale) * h for h in heads]
    C = [
        [a[k - i] for i in range(degree + 1)]
        for k in range(start + 1, start + contacts + 1)
    ]
    return (a, C, E, weights)


def compression(C, E, weights, left, right, period, ratio):
    width = len(weights)
    aug = C + E
    chains = []
    keep = set(range(width)) - set(range(left, right + 1))
    for first in range(left, min(left + period, right + 1)):
        chain = list(range(first, right + 1, period))
        chains.append(chain)
        keep.update((chain[0], chain[-1]))
    keep = sorted(keep)
    lookup = {j: i for i, j in enumerate(keep)}
    replacement = [[Q(0) for _ in range(width)] for _ in keep]
    for col in keep:
        replacement[lookup[col]][col] = 1
    for chain in chains:
        m = len(chain) - 1
        if not m:
            continue
        for ell, col in enumerate(chain):
            theta = (ratio ** (m - ell) - 1) / (ratio**m - 1)
            require(0 <= theta <= 1, '0 <= theta <= 1')
            for x in (theta, 1 - theta):
                require(not x or qh.jm.v2q(x) >= 0, 'not x or qh.jm.v2q(x) >= 0')
            replacement[lookup[chain[0]]][col] = theta
            replacement[lookup[chain[-1]]][col] = 1 - theta
    sub = [[row[i] for i in keep] for row in aug]
    require(
        qh.jm.lib.two_free.matmul(sub, replacement) == aug,
        'qh.jm.lib.two_free.matmul(sub, replacement) == aug',
    )
    subweights = [weights[i] for i in keep]
    require(
        qh.jm.lib.two_free.matmul([subweights], replacement) == [weights],
        'qh.jm.lib.two_free.matmul([subweights], replacement) == [weights]',
    )
    require(
        all((sum((row[i] for row in replacement)) == 1 for i in range(width))),
        'all((sum((row[i] for row in replacement)) == 1 for i in range(width)))',
    )
    return (keep, replacement)


def periodic_word(count=60):
    ds = []
    anchors = []
    for i in range(count):
        anchors.append(len(ds))
        ds += [7 + 6 * i] + [2, 1] * (i + 5)
    return (ds, [1] * len(ds), anchors)


def run_case(anchor, degree, contacts, full_hull=True, prefix=None):
    began = monotonic()
    ds, gs, anchors = periodic_word()
    p = anchors[anchor] - 1
    a, C, E, W = make_data(ds, gs, degree, contacts, p, prefix=prefix)
    left = contacts
    right = degree
    require(
        p + 1 - right >= anchors[anchor - 1] + 1,
        'p + 1 - right >= anchors[anchor - 1] + 1',
    )
    R = Q(32, 27)
    keep, replacement = compression(C, E, W, left, right, 2, R)
    Csub = [[row[i] for i in keep] for row in C]
    Esub = [[row[i] for i in keep] for row in E]
    Wsub = [W[i] for i in keep]
    compressed = norm_hull(Csub, Esub, Wsub)
    require(compressed['rank'] == 2, "compressed['rank'] == 2")
    if full_hull:
        full = norm_hull(C, E, W)
        require(
            {tuple(p['point']) for p in full['hull']}
            == {tuple(p['point']) for p in compressed['hull']},
            "{tuple(p['point']) for p in full['hull']} == {tuple(p['point']) for p in compressed['hull']}",
        )
    bits = 2 + sum(ds[: p + contacts + 20]) + sum(gs[: p + contacts + 20])
    source = qh.source_residue(ds, gs, bits)
    if prefix is not None:
        T, o, b0 = prefix
        source = (2**T * source - b0) * pow(3**o, -1, 1 << bits) % (1 << bits)
    original_data = image_data(C, E, source)
    compressed_data = image_data(Csub, Esub, source)
    require(original_data == compressed_data, 'original_data == compressed_data')
    H = original_data['determinant']
    require(
        original_data['slope'] == 0 and original_data['value'] == H,
        "original_data['slope'] == 0 and original_data['value'] == H",
    )
    rows, Z = qh.jm.normalized_chart(compressed['rows'], source % (1 << H), H)
    minima = qh.jm.lib.minima.certified_minima(rows)
    forms = []
    points = [item['point'] for item in compressed['hull']]
    for v in minima['vectors']:
        pair = [sum((x * y for x, y in zip(row, v))) for row in Z]
        g = math.gcd(*(int(x) for x in pair))
        pair = [x / g for x in pair]
        charge = sum(
            (abs(sum((x * y for x, y in zip(row, pair)))) for row in compressed['rows'])
        )
        found = None
        for i in range(len(points)):
            j = (i + 1) % len(points)
            alpha = qh.det(pair, points[j]) / qh.det(points[i], points[j])
            beta = qh.det(points[i], pair) / qh.det(points[i], points[j])
            if alpha < 0 or beta < 0:
                continue
            subb = [
                alpha * x + beta * y
                for x, y in zip(
                    compressed['hull'][i]['lift'], compressed['hull'][j]['lift']
                )
            ]
            require(alpha + beta == charge, 'alpha + beta == charge')
            b = [Q(0)] * len(W)
            for k, x in zip(keep, subb):
                b[k] = x
            require(
                all((not sum((x * y for x, y in zip(row, b))) for row in C)),
                'all((not sum((x * y for x, y in zip(row, b))) for row in C))',
            )
            require(
                [sum((x * y for x, y in zip(row, b))) for row in E] == pair,
                '[sum((x * y for x, y in zip(row, b))) for row in E] == pair',
            )
            require(
                sum((abs(x) * w for x, w in zip(b, W))) == charge,
                'sum((abs(x) * w for x, w in zip(b, W))) == charge',
            )
            clearing = math.lcm(*(int(x.q) for x in b))
            coeff = [int(x * clearing) for x in b]
            cgcd = math.gcd(*coeff)
            coeff = [x // cgcd for x in coeff]
            raw = [sum((x * y for x, y in zip(row, coeff))) for row in E]
            ic = math.lcm(*(int(x.q) for x in raw))
            ip = [int(x * ic) for x in raw]
            content = math.gcd(*ip)
            require(
                [Q(x, content) for x in ip] == pair,
                '[Q(x, content) for x in ip] == pair',
            )
            require(
                Q(ic, content) * sum((abs(x) * w for x, w in zip(coeff, W))) == charge,
                'Q(ic, content) * sum((abs(x) * w for x, w in zip(coeff, W))) == charge',
            )
            value = (int(pair[0]) * source + int(pair[1])) % (1 << bits)
            require(value, 'value')
            actual = qh.jm.lib.candidates.v2(value)
            require(actual < bits, 'actual < bits')
            found = dict(
                pair=list(map(str, pair)),
                root=str(-pair[1] / pair[0]) if pair[0] else None,
                b=list(map(str, coeff)),
                coefficient_gcd=math.gcd(*coeff),
                image_clear=str(ic),
                content=str(content),
                charge=str(charge),
                actual=actual,
                actual_gain=actual - qh.jm.lib.two_free.logq(charge),
            )
            break
        require(found, 'found')
        forms.append(found)
    record = dict(
        anchor=anchor,
        degree=degree,
        contacts=contacts,
        start=p,
        prefix=prefix,
        original_columns=len(W),
        kept=keep,
        vertices=len(points),
        image=original_data,
        minima=minima,
        forms=forms,
        ratio=str(R),
        replacements=[[str(x) for x in row] for row in replacement],
        seconds=monotonic() - began,
    )
    print(
        'periodic',
        anchor,
        degree,
        contacts,
        'kept',
        len(keep),
        'vertices',
        len(points),
        'H',
        H,
        'gains',
        [round(f['actual_gain'], 4) for f in forms],
        'seconds',
        round(record['seconds'], 3),
        flush=True,
    )
    return record
