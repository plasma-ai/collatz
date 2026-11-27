"""Complete original-price replay for positive quadratic and partial-row forms.

All comparisons deciding claims use integers or Fractions. Retained vectors
are checked directly; no lattice-reduction algorithm is used here.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction as F

import flint

from .checks import require
from .quadratic import C0, CS, Z0, Q, R, comb, conductor, heads, read, source, thue
from .refinements import introws, matrix, pair, valuation
from .ternary import source_data


def clear_pair(a, b):
    den = math.lcm(a.denominator, b.denominator)
    aa, bb = int(a * den), int(b * den)
    content = math.gcd(aa, bb)
    require(content > 0, 'nonzero whole coefficient pair')
    return aa // content, bb // content, den, content


def moments(bits, partial, start, count):
    cumulative = list(itertools.accumulate(bits))
    aa, bb = [], []
    for k in range(start, start + count):
        scale = Q ** (-comb(k)) * R ** (-cumulative[k]) / F(2) ** (38 * k + 11)
        aa.append(27 * scale)
        bb.append((35 + CS * partial[k]) * scale)
    return aa, bb


def guard(aa, bb):
    return all(
        row[k - 1] * row[k + 1] > F(25, 6) * row[k] ** 2
        for row in (aa, bb)
        for k in range(1, len(row) - 1)
    )


def convolve(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def factor_polynomial(order):
    poly = [1]
    for t in range(order):
        poly = convolve(poly, [-(2 ** (10 * t)), 3 ** (8 * t + 27)])
        poly = convolve(poly, [-(2 ** (10 * t + 5)), 3 ** (8 * t + 30)])
    require(math.gcd(*poly) == 1, 'primitive recurrence polynomial')
    return poly


def evaluate(poly, aa, bb, xi, precision):
    square = convolve(poly, poly)
    a = sum(x * y for x, y in zip(square, aa))
    b = sum(x * y for x, y in zip(square, bb))
    ap, bp, den, content = clear_pair(a, b)
    residue = (ap * xi + bp) % (1 << precision)
    require(residue != 0, 'valuation resolved within source precision')
    kval = valuation(residue, 2)
    height = (abs(ap) + abs(bp)).bit_length()
    return dict(
        a=ap,
        b=bp,
        denominator=den,
        content=content,
        K=kval,
        height=height,
        margin=kval - height,
        raw_a=a,
        raw_b=b,
    )


def products(bits, sources, xi):
    rows = read('quadratic_products.json')
    expected = {
        (m, a, src)
        for m in [0, 1, 2, 3, 4, 6, 8, 12]
        for a in [1, 2, 4, 8, 12, 20, 32]
        for src in ['true', 'smalltwist']
    }
    require(
        len(rows) == 112 and {(x['m'], x['a'], x['source']) for x in rows} == expected,
        'complete factor-form grid',
    )
    cumulative = list(itertools.accumulate(bits))
    for row in rows:
        m, start, kind = row['m'], row['a'], row['source']
        poly = factor_polynomial(m)
        for j, coef in enumerate(poly):
            require(
                valuation(coef, 2) == 5 * comb(2 * m - j),
                'exact factor coefficient valuation',
            )
        aa, bb = moments(bits, sources[kind], start, 4 * m + 1)
        got = evaluate(poly, aa, bb, xi[kind], 60000)
        require(
            (got['K'], got['height'], got['margin'])
            == (row['K'], row['full_sum_height'], row['margin']),
            'complete factor-form price',
        )
        require(str(got['content']) == row['content'], 'entire odd factor-form content')
        if guard(aa, bb):
            require(
                got['a'] > 0 and got['b'] > 0, 'positive whole original coefficients'
            )
        if kind == 'true' and start == 1 and m:
            top = 4 * m + 1
            d2 = 10 * comb(top) + 38 * top + 11 + cumulative[top]
            require(
                got['denominator'] == 2**d2 * 3**21, 'least factor-form denominator'
            )
            require(math.gcd(got['content'], 6) == 1, 'odd content is prime to three')
            require(
                got['K'] - d2 == (59 if m == 1 else 40 * m + 18),
                'exact full Thue leakage',
            )
            top_term = (
                27
                * F(3) ** (16 * m * m + 98 * m)
                * Q ** (-comb(top))
                * R ** (-cumulative[top])
                / F(2) ** (38 * top + 11)
            )
            require(
                got['raw_a'] > top_term / 2, 'exact ordinary coefficient lower bound'
            )
            require(
                F(2) ** got['K'] / (got['a'] + got['b'])
                < F(2) ** (got['K'] - d2) * got['content'] / (3**21 * (top_term / 2)),
                'content-sensitive full price inequality',
            )
    return len(rows)


def components():
    total = 0
    files = read('component_manifest.json')
    require(len(files) == 18, 'partial-component case coverage')
    seen = set()
    for kind in ['true', 'smalltwist']:
        bits = thue(70)
        original, h, partial = source_data(bits, 68, kind)
        base, _ = heads(bits, 68)
        cumulative = list(itertools.accumulate(bits))
        co = [h[k] / base[k] * R ** cumulative[k] * C0 * Z0**k for k in range(68)]
        mat = matrix(h, 12, 20, 28)
        extra = matrix(co, 12, 20, 28)
        nu, _, _ = conductor(dict(n=12, d=20, J=28, bits=bits))
        for path in files:
            case = read(path)
            if case['source'] != kind:
                continue
            s = case['s']
            require(
                (kind, s) not in seen and 0 <= s <= 8,
                'distinct specified component case',
            )
            seen.add((kind, s))
            require(len(case['rows']) == 9 - s, 'partial-component witness count')
            constraints = mat + extra[:s]
            require(
                int(flint.fmpz_mat(introws(constraints)).rank()) == 12 + s,
                'exact partial-component kernel rank',
            )
            vectors = [list(map(int, row['vector'])) for row in case['rows']]
            require(
                int(flint.fmpz_mat(vectors).rank()) == 9 - s,
                'independent full kernel witnesses',
            )
            pairs = []
            for row in case['rows']:
                vec = list(map(int, row['vector']))
                require(len(vec) == 21 and any(vec), 'component-vector domain')
                require(
                    all(sum(x * y for x, y in zip(vec, rr)) == 0 for rr in constraints),
                    'entire combined and additional component rows',
                )
                u, v, _ = pair(vec, partial, 28)
                a, b, den, content = clear_pair(27 * u, 35 * u + CS * v)
                require(
                    [str(a), str(b)] == row['pair'], 'complete component-image pair'
                )
                require(
                    (str(den), str(content)) == (row['den'], row['content']),
                    'whole component-image price',
                )
                kval = nu + 11 + valuation(den, 2) - valuation(content, 2)
                height = max(abs(a), abs(b)).bit_length()
                require(
                    (kval, height, kval - height)
                    == (row['K'], row['height'], row['margin']),
                    'component-image conductor and height',
                )
                require(
                    row['escape'] == (valuation(35 * u + CS * v, 3) < 3),
                    'component-image ternary guard',
                )
                if original is not None:
                    require(
                        row['zero_control'] == (a * original + b == 0),
                        'one unchanged control original',
                    )
                    if a * original + b:
                        require(
                            abs(a * original + b) >= F(2) ** kval,
                            'nonzero control image pays full price',
                        )
                    else:
                        require(not row['escape'], 'zero control image cannot escape')
                pairs.append([a, b])
                total += 1
            require(
                int(flint.fmpz_mat(pairs).rank()) == case['image_rank'],
                'actual original image rank',
            )
    require(
        seen == {(src, s) for src in ['true', 'smalltwist'] for s in range(9)},
        'complete component parameter grid',
    )
    require(total == 90, 'ninety full component witnesses')
    return total


def modrat(x, modulus):
    require(x.denominator % 2 == 1, 'normalized dyadic integrality')
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def smith_values(mat, precision):
    modulus = 1 << precision
    a = [row[:] for row in mat]
    size = len(a)
    vals = []
    for i in range(size):
        val, row, col = min(
            (valuation(a[r][c], 2), r, c)
            for r in range(i, size)
            for c in range(i, size)
        )
        require(val < precision, 'local invariant resolved before precision limit')
        a[i], a[row] = a[row], a[i]
        for rr in a:
            rr[i], rr[col] = rr[col], rr[i]
        vals.append(val)
        inv = pow(a[i][i] >> val, -1, modulus)
        for r in range(i + 1, size):
            mul = ((a[r][i] >> val) * inv) % modulus
            for c in range(i + 1, size):
                a[r][c] = (a[r][c] - mul * a[i][c]) % modulus
            a[r][i] = 0
    return vals


def matrix_at_source(bits, partial, size, start, original, precision):
    aa, bb = moments(bits, partial, start, 2 * size - 1)
    top = start + 2 * size - 2
    extra = 10 * comb(top) + sum(bits[: top + 1]) + 38 * top + 11
    xi = source(bits, precision + extra + 64) if original is None else original
    mat = [
        [modrat(aa[i + j] * xi + bb[i + j], 1 << precision) for j in range(size)]
        for i in range(size)
    ]
    return aa, bb, mat


def volume_prices(bits, sources):
    count = 0
    for size in [4, 8, 12, 16, 24, 32]:
        for start, kind in [(1, 'true'), (12, 'true'), (12, 'smalltwist')]:
            aa, bb, mat = matrix_at_source(
                bits, sources[kind], size, start, None if kind == 'true' else 1895, 1024
            )
            require(guard(aa, bb), 'both real pencil component guards')
            vals = smith_values(mat, 1024)
            gram = flint.fmpq_mat(
                [
                    [
                        flint.fmpq(
                            (aa[i + j] + bb[i + j]).numerator,
                            (aa[i + j] + bb[i + j]).denominator,
                        )
                        for j in range(size)
                    ]
                    for i in range(size)
                ]
            )
            det = gram.det()
            det = F(int(det.p), int(det.q))
            require(det > 0, 'positive exact real determinant')
            for rank in range(1, size):
                leading = flint.fmpq_mat(
                    [[gram[i, j] for j in range(rank)] for i in range(rank)]
                )
                require(leading.det() > 0, 'exact positive-definite real norm')
            d3 = max(0, -min(valuation(x, 3) for x in aa + bb))
            require(
                F(2) ** (size + sum(vals)) < det * 3 ** (size * d3),
                'strict all-lattice volume price obstruction',
            )
            count += 1
    require(count == 18, 'eighteen guarded determinant-price cases')
    return count


def hensel_seed(bits, partial, kind, data):
    """Certify a seed for the actual form, not just a diagonal surrogate."""
    precision = 1600
    modulus = 1 << precision
    _, _, original = matrix_at_source(
        bits, partial, 6, 12, None if kind == 'true' else 1895, precision
    )
    mat = [row[:] for row in original]
    change = [[int(i == j) for j in range(6)] for i in range(6)]
    for k in range(6):
        val, pivot = min((valuation(mat[i][i], 2), i) for i in range(k, 6))
        require(
            val
            == min(valuation(mat[i][j], 2) for i in range(k, 6) for j in range(k, 6)),
            'unit diagonalization pivot',
        )
        mat[k], mat[pivot] = mat[pivot], mat[k]
        for row in mat:
            row[k], row[pivot] = row[pivot], row[k]
        for row in change:
            row[k], row[pivot] = row[pivot], row[k]
        inv = pow(mat[k][k] >> val, -1, modulus)
        for j in range(k + 1, 6):
            mul = ((mat[k][j] >> val) * inv) % modulus
            for i in range(6):
                mat[i][j] = (mat[i][j] - mul * mat[i][k]) % modulus
            for i in range(6):
                mat[j][i] = (mat[j][i] - mul * mat[k][i]) % modulus
                change[i][j] = (change[i][j] - mul * change[i][k]) % modulus
    cm = flint.fmpz_mat(change)
    actual = cm.transpose() * flint.fmpz_mat(original) * cm
    require(int(cm.det()) % 2 == 1, 'invertible integral change of variables')
    require(
        all(
            (int(actual[i, j]) - mat[i][j]) % modulus == 0
            for i in range(6)
            for j in range(6)
        ),
        'exact modular congruence transformation',
    )
    require(
        all(mat[i][j] == 0 for i in range(6) for j in range(6) if i != j),
        'off-diagonal remainder controlled',
    )
    exps = [valuation(mat[i][i], 2) for i in range(6)]
    require(exps == data['exponents'], 'retained diagonal valuations')
    shift = max(e // 2 for e in exps)
    require(shift == data['normalized_shift'], 'entire balancing shift')
    diag = [(mat[i][i] >> e) * 2 ** (e % 2) for i, e in enumerate(exps)]
    seed = data['seed']
    h = min(valuation(2 * d * x, 2) for d, x in zip(diag, seed))
    require(
        h == data['derivative_v']
        and valuation(2 * diag[data['coordinate']] * seed[data['coordinate']], 2) == h,
        'specified Hensel coordinate derivative',
    )
    require(
        any(x % 2 for x in seed)
        and sum(d * x * x for d, x in zip(diag, seed)) % (1 << (2 * h + 1)) == 0,
        'nontrivial strict Hensel seed',
    )
    require(
        precision - 2 * shift > 1024 and precision - 2 * shift > 2 * h + 1,
        'actual form remainder preserves seed and lifted precisions',
    )


def lift_witnesses(bits, sources, xi):
    count = 0
    for kind in ['true', 'smalltwist']:
        data = read('nonlinear_lift_' + kind + '.json')
        require((data['N'], data['a']) == (6, 12), 'nonlinear witness parameters')
        hensel_seed(bits, sources[kind], kind, data)
        require(
            [row['precision'] for row in data['records']] == [64, 128, 256, 512, 1024],
            'complete nonlinear precision grid',
        )
        aa, bb = moments(bits, sources[kind], 12, 11)
        require(guard(aa, bb), 'positive nonlinear witness pencil')
        for row in data['records']:
            for witness in [row, row['reduced_line']]:
                vec = list(map(int, witness['vector']))
                require(len(vec) == 6 and any(vec), 'nonlinear vector domain')
                got = evaluate(vec, aa, bb, xi[kind], 60000)
                require(
                    got['a'] > 0 and got['b'] > 0, 'positive complete nonlinear pair'
                )
                require(
                    [str(got['a']), str(got['b'])] == witness['pair'],
                    'full nonlinear original pair',
                )
                require(
                    (str(got['denominator']), str(got['content']))
                    == (witness['den'], witness['content']),
                    'nonlinear denominator and entire content',
                )
                require(
                    (got['K'], got['height'], got['margin'])
                    == (witness['actual_K'], witness['height'], witness['margin']),
                    'nonlinear actual precision and price',
                )
                require(got['margin'] < 0, 'retained nonlinear lifts do not pay')
                if witness is row:
                    raw = (
                        got['K']
                        - valuation(got['denominator'], 2)
                        + valuation(got['content'], 2)
                    )
                    require(
                        raw >= row['raw_congruence'],
                        'single quadratic congruence before clearing',
                    )
                count += 1
    return count


def boxes(bits, sources, xi):
    cases = read('quadratic_boxes.json')
    require(
        {(x['N'], x['a'], x['src'], x['bound']) for x in cases}
        == {
            (n, a, s, b)
            for n, b in [(4, 2), (6, 1)]
            for a, s in [(1, 'true'), (12, 'true'), (12, 'smalltwist')]
        },
        'complete nonlinear box grid',
    )
    total = 0
    for case in cases:
        n, start, kind = case['N'], case['a'], case['src']
        aa, bb = moments(bits, sources[kind], start, 2 * n - 1)
        require(guard(aa, bb), 'box positive-pencil guard')
        den = math.lcm(*(x.denominator for x in aa + bb))
        ia, ib = [int(den * x) for x in aa], [int(den * x) for x in bb]
        best = None
        count = 0
        for vec in itertools.product(
            range(-case['bound'], case['bound'] + 1), repeat=n
        ):
            if not any(vec) or next(x for x in vec if x) < 0 or math.gcd(*vec) != 1:
                continue
            square = convolve(vec, vec)
            a, b = (
                sum(x * y for x, y in zip(square, ia)),
                sum(x * y for x, y in zip(square, ib)),
            )
            require(
                a > 0 and b > 0,
                'every checked box form is useful for a positive original',
            )
            content = math.gcd(a, b)
            a, b = a // content, b // content
            residue = (a * xi[kind] + b) % (1 << 8192)
            require(residue != 0, 'box valuation resolves')
            kval, height = valuation(residue, 2), (a + b).bit_length()
            if best is None or kval - height > best[0]:
                best = (kval - height, list(vec), str(a), str(b), kval, height)
            count += 1
        target = case['best']
        require(
            best
            == (
                target['margin_bits'],
                target['vector'],
                target['a'],
                target['b'],
                target['K'],
                target['norm_bits'],
            ),
            'exact best full box form',
        )
        require(count == case['count'], 'complete canonical primitive box coverage')
        total += count
    require(total == 1908, '1908 complete box forms')
    return total


def replay():
    bits = thue(180)
    sources = {kind: source_data(bits, 170, kind)[2] for kind in ['true', 'smalltwist']}
    xi = {'true': source(bits, 60000), 'smalltwist': 1895}
    return dict(
        products=products(bits, sources, xi),
        components=components(),
        nonlinear_lifts=lift_witnesses(bits, sources, xi),
        determinant_prices=volume_prices(bits, sources),
        boxes=boxes(bits, sources, xi),
    )
