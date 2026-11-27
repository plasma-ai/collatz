"""Certified inner/outer quotient bodies from a full weighted coefficient basis.

No floating LP or ray enumeration is used. All bounds are rational; displayed
logarithms are not evidence. The original quadratic kernel is retained.
"""

from .constrained_gauge import c, b, lin, env, Q, flint, OUT
from .gauge_polygon import hull, cross, root_barrier
import math
import json
import sys
import time


def lg(q):
    q = Q(q)
    return math.log2(q.numerator) - math.log2(q.denominator)


def facets(vertices):
    answer = []
    for x, y in zip(vertices, vertices[1:] + vertices[:1]):
        a, d = (y[1] - x[1], x[0] - y[0])
        h = a * x[0] + d * x[1]
        if not h > 0:
            raise AssertionError('Exact obligation failed: h > 0')
        answer.append((a / h, d / h))
    return answer


def area(vertices):
    return sum((cross(x, y) for x, y in zip(vertices, vertices[1:] + vertices[:1]))) / 2


def gauge(fs):
    return lambda z: max((a * z[0] + d * z[1] for a, d in fs))


def data(f, L, M, p=3, offset=1, K=None):
    began = time.monotonic()
    if K is None:
        K = b.full_kernel(f, L, M) if p == 3 else lin.kernel(f, L, M, p)
    V, Y = ([], [])
    f2 = c.multiply(f, f, M + 1)
    for rr in K.tolist():
        rr = list(map(int, rr))
        A1, A2 = (c.sparse(rr[: L + 1]), c.sparse(rr[L + 1 :]))
        C = lin.quotient(A2, L, p)
        total = c.add(c.multiply(A1, f, M + 1), c.multiply(A2, f2, M + 1))
        if not all((i <= L for i in total)):
            raise AssertionError(
                'Exact obligation failed: all((i <= L for i in total))'
            )
        V.append(rr[: L + 1] + [C.get(i, 0) for i in range(L)])
        Y.append([offset * c.evaluate(A1, L, p), c.evaluate(total, L, p)])
    basis = c.hnf(Y)
    if len(basis) == 0:
        return {'L': L, 'M': M, 'rank': K.nrows(), 'image_rank': len(basis)}
    weights = [2**i * p ** (L - i) for i in range(L + 1)] + [
        2**i * p ** (L - i) for i in range(L)
    ]
    weighted = flint.fmpz_mat([[v * w for v, w in zip(row, weights)] for row in V])
    reduced, change = weighted.lll(transform=True)
    if not (change * weighted == reduced and abs(int(change.det())) == 1):
        raise AssertionError(
            'Exact obligation failed: change * weighted == reduced and abs(int(change.det())) == 1'
        )
    newV = change * flint.fmpz_mat(V)
    newY = change * flint.fmpz_mat(Y)
    vr = [list(map(int, row)) for row in newV.tolist()]
    yr = [list(map(int, row)) for row in newY.tolist()]
    wr = [sum((abs(int(v)) for v in row)) for row in reduced.tolist()]
    if not c.hnf(yr) == basis:
        raise AssertionError('Exact obligation failed: c.hnf(yr) == basis')
    R = flint.fmpq_mat(reduced)
    dual = (R * R.transpose()).inv() * R
    if not dual * R.transpose() == flint.fmpq_mat(
        [[int(i == j) for j in range(K.nrows())] for i in range(K.nrows())]
    ):
        raise AssertionError(
            'Exact obligation failed: dual * R.transpose() == flint.fmpq_mat([[int(i == j) for j in range(K.nrows())] for i in range(K.nrows())])'
        )
    exact_factor = max(
        (
            sum((wr[i] * abs(Q(str(dual[i, j]))) for i in range(K.nrows())))
            for j in range(len(weights))
        )
    )
    factor = Q(math.ceil(1024 * exact_factor), 1024)
    if not factor >= exact_factor >= 1:
        raise AssertionError('Exact obligation failed: factor >= exact_factor >= 1')
    ff = [
        Q(c.evaluate({i: v for i, v in f.items() if i <= n}, n, p), p**n)
        for n in range(L + 1)
    ]
    if len(basis) == 1:
        g = math.gcd(*basis[0])
        direction = [a // g for a in basis[0]]
        axis = next((i for i, a in enumerate(direction) if a))
        choices = []
        for i, y in enumerate(yr):
            if y[axis]:
                k = y[axis] // direction[axis]
                if not y == [k * v for v in direction]:
                    raise AssertionError(
                        'Exact obligation failed: y == [k * v for v in direction]'
                    )
                choices.append((Q(wr[i], abs(k)), i))
        cost, which = min(choices)
        return {
            'L': L,
            'M': M,
            'p': p,
            'offset': offset,
            'rank': K.nrows(),
            'image_rank': 1,
            'basis': basis,
            'direction': direction,
            'root_free': env.permitted(*direction),
            'F': ff[-1],
            'comparison_factor': factor,
            'direction_cost_upper': cost,
            'direction_cost_lower': cost / factor,
            'lift': vr[which],
            'lift_image': yr[which],
            'weighted_norm': wr[which],
            'seconds': time.monotonic() - began,
        }
    inner = hull(
        [tuple((Q(s * v, w) for v in y)) for y, w in zip(yr, wr) for s in [-1, 1]]
    )
    if not area(inner) > 0:
        raise AssertionError('Exact obligation failed: area(inner) > 0')
    vertical = max(
        [Q(2 ** (m + 1) * f2.get(m, 0), p**m) for m in range(1, L + 1)] + [Q(0)]
    )
    outer = hull(
        [(s * offset, s * F) for F in [ff[0], ff[-1]] for s in [-1, 1]]
        + [(0, vertical), (0, -vertical)]
    )
    outer_fs = facets(outer)
    if not all((gauge(outer_fs)(x) <= 1 for x in inner)):
        raise AssertionError(
            'Exact obligation failed: all((gauge(outer_fs)(x) <= 1 for x in inner))'
        )
    sat = c.odd_saturation(basis)
    g = math.gcd(*(v for row in sat for v in row))
    normalized = [[v // g for v in row] for row in sat]
    if not (normalized[0][0] == 1 and normalized[1][0] == 0):
        raise AssertionError(
            'Exact obligation failed: normalized[0][0] == 1 and normalized[1][0] == 0'
        )
    h = c.v2(normalized[1][1])
    if not normalized[1][1] == 1 << h:
        raise AssertionError('Exact obligation failed: normalized[1][1] == 1 << h')
    r = -normalized[0][1] % (1 << h)
    return {
        'L': L,
        'M': M,
        'p': p,
        'offset': offset,
        'rank': K.nrows(),
        'image_rank': 2,
        'basis': basis,
        'common_factor': g,
        'lattice_order': h,
        'residue': r,
        'F': ff[-1],
        'inner': inner,
        'inner_area': area(inner),
        'inner_facets': facets(inner),
        'outer': outer,
        'outer_area': area(outer),
        'outer_facets': outer_fs,
        'comparison_factor': factor,
        'weighted_basis_norms': wr,
        'lift_basis': vr,
        'image_basis': yr,
        'seconds': time.monotonic() - began,
    }


def certify(d, alpha, precision, retained=None, check_roots=True):
    if d['image_rank'] == 0:
        return dict(d)
    if d['image_rank'] == 1:
        a, bb = d['direction']
        value = (a * alpha + bb) % (1 << precision)
        order = c.v2(value) if value else precision
        out = {
            k: d[k]
            for k in [
                'L',
                'M',
                'p',
                'offset',
                'rank',
                'image_rank',
                'direction',
                'root_free',
                'seconds',
            ]
        }
        out['residue_zero'] = value == 0
        out['certified_order'] = order
        out['direction_cost_upper'] = str(d['direction_cost_upper'])
        out['comparison_factor'] = str(d['comparison_factor'])
        out['F'] = str(d['F'])
        if d['root_free']:
            out['normalized_lower_bits'] = (
                order - lg(d['direction_cost_upper']) - 2 * lg(1 + d['F'])
            )
            if value:
                out['normalized_upper_bits'] = (
                    order - lg(d['direction_cost_lower']) - 2 * lg(1 + d['F'])
                )
        return out
    h, r = (d['lattice_order'], d['residue'])
    common = (
        min(c.v2((alpha - r) % (1 << precision)), h)
        if (alpha - r) % (1 << precision)
        else h
    )
    if retained is not None:
        if not (common == h and alpha % (1 << h) == r):
            raise AssertionError(
                'Exact obligation failed: common == h and alpha % (1 << h) == r'
            )
        h = max(retained, h)
        r = alpha % (1 << h)
        common = h
    A = d['inner_area']
    factor = d['comparison_factor']
    upper_A = min(d['outer_area'], A * factor**2)
    radius2 = Q(4 * (1 << h)) / A
    out = {
        k: d[k] for k in ['L', 'M', 'rank', 'image_rank', 'common_factor', 'seconds']
    }
    out.update(
        {
            'lattice_order': h,
            'common_order': common,
            'F': str(d['F']),
            'inner_area': str(A),
            'upper_area': str(upper_A),
            'comparison_factor': str(factor),
            'comparison_bits': lg(factor),
            'gain_lower_bits': common - lg(radius2) / 2,
            'gain_upper_bits': common - lg(Q(4 * (1 << h)) / upper_A) / 2,
            'normalized_lower_bits': common - lg(radius2) / 2 - 2 * lg(1 + d['F']),
            'normalized_upper_bits': common
            - lg(Q(4 * (1 << h)) / upper_A) / 2
            - 2 * lg(1 + d['F']),
            'inner_vertices': len(d['inner']),
        }
    )
    if check_roots:
        root_inner, root_inner_witness = root_barrier(r, h, gauge(d['inner_facets']))
        root_outer, root_outer_witness = root_barrier(r, h, gauge(d['outer_facets']))
        root_lower = max(root_outer, root_inner / factor)
        out.update(
            {
                'root_lower': str(root_lower),
                'root_inner': str(root_inner),
                'root_inner_witness': root_inner_witness,
                'root_outer_witness': root_outer_witness,
                'root_barrier_pass': root_lower**2 > radius2,
                'root_barrier_lower_gap_bits': lg(root_lower) - lg(radius2) / 2,
            }
        )
    return out


def save(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, default=str) + '\n')


def small():
    old = json.loads((OUT / 'gauge_polygon.json').read_text())
    ans = []
    for row in old:
        f = c.word(1201, row['label'])
        d = data(f, row['L'], row['M'])
        A = Q(row['area'])
        if (
            not d['inner_area']
            <= A
            <= min(d['outer_area'], d['inner_area'] * d['comparison_factor'] ** 2)
        ):
            raise AssertionError(
                "Exact obligation failed: d['inner_area'] <= A <= min(d['outer_area'], d['inner_area'] * d['comparison_factor'] ** 2)"
            )
        for pt in row['body']:
            z = tuple(map(Q, pt))
            if not gauge(d['inner_facets'])(z) <= d['comparison_factor']:
                raise AssertionError(
                    "Exact obligation failed: gauge(d['inner_facets'])(z) <= d['comparison_factor']"
                )
            if not gauge(d['outer_facets'])(z) <= 1:
                raise AssertionError(
                    "Exact obligation failed: gauge(d['outer_facets'])(z) <= 1"
                )
        r = certify(d, c.alpha_mod(f, 1200), 1200)
        r['label'] = row['label']
        r['exact_gain_bits'] = row['minkowski_lower_gain_bits']
        print(
            {
                k: r[k]
                for k in [
                    'label',
                    'L',
                    'M',
                    'gain_lower_bits',
                    'exact_gain_bits',
                    'gain_upper_bits',
                    'root_barrier_pass',
                ]
            },
            flush=True,
        )
        ans.append({'bounds': r, 'data': d})
    save('body_bounds_small.json', ans)


def block(s, code=21, initial_only=False):
    began = time.monotonic()
    bits, blocks = b.density_blocks(30)
    item = blocks[s - 1]
    count, rem = divmod(2 * item['burst'], 6)
    cell = [code >> 4 - i & 1 for i in range(5)] + [0]
    filler = cell * count + [1, 0] * (rem // 2)
    tape = (
        bits[: item['time_start']]
        + [1] * item['depth']
        + [0]
        + filler
        + bits[item['time_end'] :]
    )
    f, _ = c.series_from_parities(tape)
    precision = 1400
    alpha = c.alpha_mod(f, precision)
    M = item['odd_start']
    end = M + item['depth'] + sum(filler)
    L = (M + 9) // 3
    K = b.full_kernel(f, L, M)
    ans = []
    record = 0
    previous_d = None

    def append(kind, L, M, K):
        nonlocal record, previous_d
        d = data(f, L, M, K=K)
        if not d['image_rank'] == 2:
            raise AssertionError("Exact obligation failed: d['image_rank'] == 2")
        raw = certify(d, alpha, precision)
        record = max(record, raw['common_order'])
        retained = certify(d, alpha, precision, retained=record)
        row = {'kind': kind, 'raw': raw, 'retained': retained, 'data': d}
        if previous_d is not None and kind == 'degree':
            if not all(
                (
                    gauge(d['inner_facets'])(x) <= d['comparison_factor']
                    for x in previous_d['inner']
                )
            ):
                raise AssertionError(
                    "Exact obligation failed: all((gauge(d['inner_facets'])(x) <= d['comparison_factor'] for x in previous_d['inner']))"
                )
        ans.append(row)
        previous_d = d
        print(
            {
                'kind': kind,
                'L': L,
                'M': M,
                'rank': d['rank'],
                'seconds': round(time.monotonic() - began, 3),
                'raw_lower': raw['normalized_lower_bits'],
                'raw_upper': raw['normalized_upper_bits'],
                'retained_lower': retained['normalized_lower_bits'],
                'retained_upper': retained['normalized_upper_bits'],
                'root_gap': retained['root_barrier_lower_gap_bits'],
                'C': str(d['comparison_factor']),
            },
            flush=True,
        )

    append('initial', L, M, K)
    if not initial_only:
        while M < end:
            nextL = (M + 10) // 3
            if nextL > L:
                K = b.full_kernel(f, nextL, M)
                L = nextL
                append('degree', L, M, K)
            K, _ = b.increase_window(K, f, L, M)
            M += 1
            append('window', L, M, K)
    save(f'body_bounds_block{s}_cell{code}.json', ans)
    for mode in ['raw', 'retained']:
        first, last = (ans[0][mode], ans[-1][mode])
        print(
            {
                'mode': mode,
                'block': s,
                'code': code,
                'operations': len(ans) - 1,
                'certified_increase_lower': last['normalized_lower_bits']
                - first['normalized_upper_bits'],
                'certified_increase_upper': last['normalized_upper_bits']
                - first['normalized_lower_bits'],
            },
            flush=True,
        )


def probe():
    if len(sys.argv) == 1:
        small()
    else:
        block(
            int(sys.argv[1]),
            int(sys.argv[2]) if len(sys.argv) > 2 else 21,
            initial_only='--initial' in sys.argv,
        )
