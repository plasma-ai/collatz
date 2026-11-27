"""Exact first tests of residue-content and generic-annihilator repairs.

Exploratory output is not an all-H1 estimate. All original image, full gcd,
coefficient charge and omitted-tail valuations are recomputed here.
"""

import json
import math
from fractions import Fraction as Q
from pathlib import Path

import exact as old
from flint import ctx, fmpz_mat

ctx.threads = 1
HERE = Path(__file__).resolve().parents[1] / 'output'
require = old.require


def vp(n, p):
    n = abs(int(n))
    require(n, 'n')
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def logq(x):
    x = Q(x)
    return math.log2(abs(x.numerator)) - math.log2(x.denominator)


def coefficient_kernel(ds, gs, degree, contacts, start, multiplier=3):
    K = max(start + contacts + 40, degree + 50)
    S = G = 0
    a = []
    for k in range(K):
        if k:
            S += ds[k]
            G += gs[k - 1]
        a.append(Q((2 ** gs[k] - 1) * 2 ** (S + G), multiplier**S))
    rows = []
    for k in range(start + 1, start + contacts + 1):
        row = a[k - degree : k + 1][::-1]
        den = math.lcm(*(x.denominator for x in row))
        ints = [int(den * x) for x in row]
        g = math.gcd(*ints)
        rows.append([x // g for x in ints])
    mat = fmpz_mat(rows).transpose()
    herm, trans = mat.hnf(transform=True)
    require(trans * mat == herm, 'trans * mat == herm')
    rank = sum((any(row) for row in herm.tolist()))
    kernel = fmpz_mat(trans.tolist()[rank:])
    require(
        not any((x for row in (kernel * mat).tolist() for x in row)),
        'not any((x for row in (kernel * mat).tolist() for x in row))',
    )
    require(kernel.nrows() == degree + 1 - rank, 'kernel.nrows() == degree + 1 - rank')
    return (a, rows, kernel)


def evaluate(a, b, ds, start, contacts, multiplier=3, eta=1):
    degree = len(b) - 1
    require(math.gcd(*b) == 1, 'math.gcd(*b) == 1')
    for k in range(start + 1, start + contacts + 1):
        require(
            sum((b[i] * a[k - i] for i in range(degree + 1))) == 0,
            'sum((b[i] * a[k - i] for i in range(degree + 1))) == 0',
        )
    heads = [sum(a[: start - i + 1], Q(0)) for i in range(degree + 1)]
    U = sum(b)
    V = -sum((x * y for x, y in zip(b, heads)))
    D = ds[0]
    A = -(multiplier**D) * (multiplier - 2) * U
    B = -eta * multiplier**D * U + eta * 2**D * V
    if A == B == 0:
        return None
    L = math.lcm(Q(A).denominator, Q(B).denominator)
    A, B = (int(A * L), int(B * L))
    content = math.gcd(A, B)
    A //= content
    B //= content
    weights = [Q((multiplier - 1) * multiplier**D) + 2**D * h for h in heads]
    charge = Q(L, content) * sum((abs(x) * y for x, y in zip(b, weights)))
    require(charge >= abs(A) + abs(B), 'charge >= abs(A) + abs(B)')
    tail = sum(
        (
            sum((b[i] * a[k - i] for i in range(degree + 1)))
            for k in range(start + contacts + 1, len(a))
        ),
        Q(0),
    )
    require(tail, 'tail')
    tail_v = old.v2(tail)
    omitted_floor = old.v2(a[-degree - 1])
    require(tail_v < omitted_floor, 'tail_v < omitted_floor')
    H = D + tail_v + old.v2(Q(L, content))
    root = Q(-B, A) if A else None
    return dict(
        H=H,
        charge=str(charge),
        paid_gain=H - logq(charge),
        height_gain=H - math.log2(abs(A) + abs(B)),
        root=str(root),
        pair=[str(A), str(B)],
        b=list(map(str, b)),
        clearing=str(L),
        content=str(content),
        coefficient_gcd=1,
        exact_tail_valuation=tail_v,
        omitted_floor=omitted_floor,
    )


def cramer(ds, gs, n, start=None):
    start = 2 * n if start is None else start
    a, rows, _ = coefficient_kernel(ds, gs, n, n, start)
    minors = [
        (-1) ** j
        * int(fmpz_mat([[r[i] for i in range(n + 1) if i != j] for r in rows]).det())
        for j in range(n + 1)
    ]
    g = math.gcd(*minors)
    if not g:
        return None
    b = [x // g for x in minors]
    result = evaluate(a, b, ds, start, n)
    require(result, 'result')
    result.update(
        n=n,
        start=start,
        odd_content=str(old.strip6(g)),
        content_bits=math.log2(old.strip6(g)),
    )
    return result


def arithmetic_mod(N, r):
    ds = [4]
    for i in range(N - 1):
        ds.append(ds[-1] + 1 + r * (i.bit_count() % 2))
    return (ds, [1] * N)


def first_tests():
    N = 160
    out = {}
    words = {
        'affine_h1': ([4 + i for i in range(N)], [1] * N),
        'affine_h2': ([4 + 2 * i for i in range(N)], [1] * N),
        'tm': old.tm(N),
        'irregular': old.irregular(N),
        'residue_affine_r2': arithmetic_mod(N, 2),
        'residue_affine_r3': arithmetic_mod(N, 3),
    }
    for name, (ds, gs) in words.items():
        vals = []
        for n in (4, 8, 12, 14):
            v = cramer(ds, gs, n)
            vals.append(v)
            print(
                name,
                n,
                'H',
                v['H'],
                'paid',
                round(v['paid_gain'], 4),
                'image',
                round(v['height_gain'], 4),
                'content',
                round(v['content_bits'], 4),
                'root_negative',
                Q(v['root']) < 0,
                flush=True,
            )
        out[name] = vals
    checks = []
    for n in (4, 8, 12):
        ds = [4 + 2 * i for i in range(N)]
        v = cramer(ds, [1] * N, n)
        actual = vp(int(v['odd_content']), 5)
        expected = sum(((n - j) * (1 + vp(j, 5)) for j in range(1, n)))
        require(actual == expected, 'actual == expected')
        checks.append(dict(n=n, v5=actual, expected=expected))
        print('fixed r=2 prime5', checks[-1], flush=True)
    out['fixed_prime_checks'] = checks
    inc = [1 + i.bit_count() % 2 for i in range(4096)]
    runs = []
    for r in (2, 3, 5, 7):
        best = length = 1
        for i in range(1, len(inc)):
            length = length + 1 if inc[i] % r == inc[i - 1] % r else 1
            best = max(best, length)
        runs.append(dict(modulus=r, maximum_constant_increment_stretch=best))
    out['tm_residue_stretches'] = runs
    print('TM residue stretches', runs, flush=True)
    (HERE / 'repair_tests.json').write_text(json.dumps(out, indent=2) + '\n')


def symbolic():
    import sympy as s

    result = []
    for n in (2, 3):
        ratios = s.symbols('r1:' + str(2 * n))
        a = [s.Integer(1)]
        for x in ratios:
            a.append(a[-1] * x)
        R = s.Matrix([[a[k - i] for i in range(n + 1)] for k in range(n, 2 * n)])
        minors = [
            s.factor((-1) ** j * R[:, [i for i in range(n + 1) if i != j]].det())
            for j in range(n + 1)
        ]
        g = s.gcd_list(minors)
        require(
            len(s.Poly(g, *ratios).terms()) == 1, 'len(s.Poly(g, *ratios).terms()) == 1'
        )
        reduced = [s.factor(x / g) for x in minors]
        require(s.gcd_list(reduced) == 1, 's.gcd_list(reduced) == 1')
        result.append(
            dict(n=n, common_monomial=str(g), reduced_minors=list(map(str, reduced)))
        )
        print('generic', result[-1], flush=True)
    a = [1, 2, 6, 30]
    b = [1, -5, 6]
    residual = [sum((b[i] * a[k - i] for i in range(3))) for k in (2, 3)]
    require(residual == [2, 12], 'residual == [2, 12]')
    result.append(dict(product_counterexample=dict(a=a, b=b, residual=residual)))
    ratios = [2 * Q(2, 3) ** d for d in (5, 7, 8)]
    a = [Q(1)]
    for ratio in ratios:
        a.append(a[-1] * ratio)
    b = [Q(1), -ratios[0] - ratios[1], ratios[0] * ratios[1]]
    residual = [sum((b[i] * a[k - i] for i in range(3))) for k in (2, 3)]
    require(all(residual), 'all(residual)')
    require(
        residual[1] == ratios[0] * ratios[1] * (ratios[2] - ratios[1]),
        'residual[1] == ratios[0] * ratios[1] * (ratios[2] - ratios[1])',
    )
    result.append(
        dict(
            actual_gap_one_product_counterexample=dict(
                depths=[4, 5, 7, 8],
                ratios=list(map(str, ratios)),
                coefficients=list(map(str, b)),
                residual=list(map(str, residual)),
            )
        )
    )
    (HERE / 'symbolic.json').write_text(json.dumps(result, indent=2) + '\n')
