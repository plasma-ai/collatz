"""Exact fixed-source order-basis factorization and full-bank compression tests.

Declared finite author evidence. All checks survive python -O.
"""

from fractions import Fraction as F

from flint import fmpq, fmpq_mat
from util.projective_envelope import basis, ck, norm, ev
from util.full_conductor import poly_product, unit_hankel
from util.endpoint_refresh import native_data, make_bank, multiply, polys, optimum
from util.wide_contact import integer_bill


def add(a, b, scale=F(1)):
    n = max(len(a), len(b))
    return [
        (a[j] if j < len(a) else F(0)) + scale * (b[j] if j < len(b) else F(0))
        for j in range(n)
    ]


def trim(a):
    a = list(a)
    while len(a) > 1 and not a[-1]:
        a.pop()
    return a


def rows(data, d):
    Q = basis(data, d)
    B = [(q[: d + 1], q[d + 1 :]) for q in Q]
    determinant = add(
        poly_product(B[0][0], B[1][1]), poly_product(B[1][0], B[0][1]), F(-1)
    )
    ck(
        determinant == [F(0)] * (2 * d) + [F(1)],
        'normalized order-basis determinant exactly X^M',
    )
    ck(
        B[0][0][-1] * B[1][1][-1] - B[1][0][-1] * B[0][1][-1] == 1,
        'top coefficient determinant one',
    )
    return B


def factor(data, d, B, A, P):
    m = 2 * d
    rnum = add(poly_product(B[1][1], A), poly_product(B[1][0], P), F(-1))
    snum = add(poly_product(B[0][0], P), poly_product(B[0][1], A), F(-1))
    ck(
        all(x == 0 for x in rnum[:m] + snum[:m]),
        'adjugate numerators have full contact',
    )
    R, S = trim(rnum[m:] or [F(0)]), trim(snum[m:] or [F(0)])
    AA = add(poly_product(B[0][0], R), poly_product(B[1][0], S))
    PP = add(poly_product(B[0][1], R), poly_product(B[1][1], S))
    ck(
        trim(AA) == trim(A) and trim(PP) == trim(P),
        'full polynomial multiplier reconstruction',
    )
    ck(ev(R) == ev(A), 'unchanged head image')
    ck(2**m * ev(S) == data['source'] * ev(A) + ev(P), 'unchanged full endpoint image')
    k = max(len(trim(A)), len(trim(P))) - 1 - d
    ck(len(R) <= k + 1 and len(S) <= k + 1, 'sharp degree budget for both multipliers')
    return R, S


def project(B, u, v):
    return [u * x + v * y for x, y in zip(B[0][0], B[1][0])], [
        u * x + v * y for x, y in zip(B[0][1], B[1][1])
    ]


def full_minimum(data, d, B):
    n, m = data['source'], 2 * d
    Q0, Q1 = B[0][0] + B[0][1], B[1][0] + B[1][1]
    wts = [n * 2**j for j in range(d + 1)] + [2**j for j in range(d + 1)]
    roots = {-y / x for x, y in zip(Q0, Q1) if x}
    val = lambda u: sum(w * abs(u * x + y) for w, x, y in zip(wts, Q0, Q1))
    nu, u = min((val(u), u) for u in roots)
    odds = {2 * ((u - 1) // 2) + 1 + j for u in roots for j in (0, 2)}
    theta, iu = min((val(u), u) for u in odds)
    weights = [(r, w * abs(x)) for w, x, y in zip(wts, Q0, Q1) if x for r in [-y / x]]
    total = sum(w for _, w in weights)
    ck(
        2 * sum(w for r, w in weights if r < u) <= total
        and 2 * sum(w for r, w in weights if r > u) <= total,
        'independent real weighted median certificate',
    )
    A, P = project(B, iu, F(1))
    paid = integer_bill(n, A, P)
    ck(
        paid['K'] == m
        and paid['value_odd'] == '1'
        and F(paid['paid_to_divisor']) == theta / 2**m,
        'complete unrestricted odd-head minimum paid',
    )
    return dict(
        real=str(nu / 2**m),
        odd_one=str(theta / 2**m),
        real_u=str(u),
        odd_u=str(iu),
        odd_endpoint_one_forced=theta < 3 * nu,
    ), (nu, u, theta, iu)


def refresh_rows(data, m, b, start, cap):
    bank = make_bank(data, b, start, cap)
    if bank is None or bank[1] >= m:
        return None
    _, Q, q, inv = bank
    rhs = [-data['f'][m - b + s] for s in range(b)] + [1 - data['y'][m], F(0)]
    A, P = polys(data, m, b, q, multiply(inv, rhs), 1)
    Z, W = polys(data, m, b, q, [r[-1] for r in inv], 0)
    return bank, (A, P), (Z, W)


def one(data, d, b, start, cap):
    m, n = 2 * d, data['source']
    if not unit_hankel(data['x'], d):
        return None
    rr = refresh_rows(data, m, b, start, cap)
    if rr is None:
        return None
    bank, (A, P), (Z, W) = rr
    B = rows(data, d)
    val, w, _ = optimum(n, A + P, Z + W)
    A, P = add(A, Z, w), add(P, W, w)
    R, S = factor(data, d, B, A, P)
    AA, PP = project(B, ev(R), ev(S))
    wide, compressed = integer_bill(n, A, P), integer_bill(n, AA, PP)
    ck(
        wide['pair'] == compressed['pair'] and wide['K'] == compressed['K'],
        'entire primitive pair preserved by all-degree compression',
    )
    low, mins = full_minimum(data, d, B)
    # The complete two-coefficient correction, if one degree above balanced.
    correction = None
    if max(len(A), len(P)) == d + 2:
        alpha, beta = A[-1], P[-1]
        h0 = B[1][1][-1] * alpha - B[1][0][-1] * beta
        h1 = -B[0][1][-1] * alpha + B[0][0][-1] * beta
        CA = add(
            poly_product([-2 * h0, h0], B[0][0]), poly_product([-2 * h1, h1], B[1][0])
        )
        CP = add(
            poly_product([-2 * h0, h0], B[0][1]), poly_product([-2 * h1, h1], B[1][1])
        )
        ck(
            trim(add(A, CA, -1)) == trim(AA) and trim(add(P, CP, -1)) == trim(PP),
            'exact two-highest-coefficient elimination',
        )
        ck(ev(CA) == ev(CP) == 0, 'correction has zero full affine pair')
        correction = str((n * norm(CA) + norm(CP)) / 2**m)
    return dict(
        source=n,
        map=[data['a'], data['b']],
        d=d,
        b=b,
        Q=bank[1],
        wide=wide['paid_to_divisor'],
        compressed=compressed['paid_to_divisor'],
        full_minimum=low,
        degree=max(len(trim(A)), len(trim(P))) - 1,
        multiplier_degrees=[len(R) - 1, len(S) - 1],
        correction=correction,
        head=str(ev(R)),
        endpoint=str(ev(S)),
        multipliers=[[str(x) for x in R], [str(x) for x in S]],
    )


def joint(data, d):
    """Combine neighboring banks before refund, preserving both source images."""
    m, b = 2 * d, d - 2
    if b < 1 or not unit_hankel(data['x'], d):
        return None
    r0 = refresh_rows(data, m, b, d - 1, m - 3)
    r1 = refresh_rows(data, m, b, d, m - 2)
    if r0 is None or r1 is None:
        return None
    B = rows(data, d)
    low, mins = full_minimum(data, d, B)
    _, (A, P), (C, D) = r0
    _, (E, G), (H, I) = r1
    base = (A, P)
    dirs = [(add(E, A, -1), add(G, P, -1)), (C, D), (H, I)]
    mat = [
        [pair[0][d + 1] for pair in dirs],
        [pair[1][d + 1] for pair in dirs],
        [ev(pair[0]) for pair in dirs],
    ]
    M = fmpq_mat([[fmpq(x.numerator, x.denominator) for x in row] for row in mat])
    rank = M.rank()
    forced = None
    if B[0][0][0]:
        fu = (1 - B[1][0][0]) / B[0][0][0]
        FA, FP = project(B, fu, F(1))
        ck(FA[0] == 1, 'head-constant constraint fixes balanced source image')
        forced = dict(
            u=str(fu),
            integer=fu.denominator == 1,
            bill=integer_bill(data['source'], FA, FP),
        )
        if d <= 3:
            forced['polynomials'] = [list(map(str, FA)), list(map(str, FP))]
    if not M.det():
        # Repair: pay a complete double-image-zero row with nonzero A(0).
        dirs += [
            (poly_product([-2, 1], B[0][0]), poly_product([-2, 1], B[0][1])),
            (poly_product([-2, 1], B[1][0]), poly_product([-2, 1], B[1][1])),
        ]
        from itertools import combinations

        chosen = None
        for inds in combinations(range(len(dirs)), 3):
            ds = [dirs[i] for i in inds]
            mat = [
                [pair[0][d + 1] for pair in ds],
                [pair[1][d + 1] for pair in ds],
                [ev(pair[0]) for pair in ds],
            ]
            cand = fmpq_mat(
                [[fmpq(x.numerator, x.denominator) for x in row] for row in mat]
            )
            if cand.det():
                chosen = inds
                M = cand
                dirs = ds
                break
        ck(chosen is not None, 'complete zero row restores elimination freedom')
    else:
        chosen = (0, 1, 2)
    rhs = [-A[d + 1], -P[d + 1], mins[3] - ev(A)]
    z = M.inv() * fmpq_mat([[fmpq(x.numerator, x.denominator)] for x in rhs])
    coeff = [F(str(z[i, 0])) for i in range(3)]
    AA, PP = A, P
    for c, (C, D) in zip(coeff, dirs):
        AA, PP = add(AA, C, c), add(PP, D, c)
    ba, bp = project(B, mins[3], F(1))
    ck(
        trim(AA) == trim(ba) and trim(PP) == trim(bp),
        'joint two-bank cancellation yields full balanced optimum exactly',
    )
    bill = integer_bill(data['source'], AA, PP)
    ck(F(bill['paid_to_divisor']) == mins[2] / 2**m, 'joint bank full original cost')
    return dict(
        source=data['source'],
        map=[data['a'], data['b']],
        d=d,
        rank=rank,
        repaired_rank=3,
        selected=list(chosen),
        Q=[r0[0][1], r1[0][1]],
        coefficients=list(map(str, coeff)),
        forced_constant_head=forced,
        full_minimum=low,
        joint_price=bill['paid_to_divisor'],
    )


def transitions(data, orders):
    result = []
    cache = {d: rows(data, d) for d in orders}
    for d, e in zip(orders, orders[1:]):
        B, C = cache[d], cache[e]
        cols = [factor(data, d, B, A, P) for A, P in C]
        determinant = add(
            poly_product(cols[0][0], cols[1][1]),
            poly_product(cols[1][0], cols[0][1]),
            F(-1),
        )
        h = e - d
        ck(
            trim(determinant) == [F(0)] * (2 * h) + [F(1)],
            'full cross-order transfer determinant',
        )
        ck(
            [[ev(R), ev(S)] for R, S in cols] == [[1, 0], [0, 4**h]],
            'cross-order evaluation is diagonal with full clock',
        )
        ck(
            all(x.denominator % 2 for col in cols for p in col for x in p),
            'native transfer coefficients retain odd denominators',
        )
        negative = sum(x < 0 for col in cols for p in col for x in p)
        ck(negative > 0, 'no nonnegative unit-order transition')
        low0, _ = full_minimum(data, d, B)
        low1, _ = full_minimum(data, e, C)
        result.append(
            dict(
                source=data['source'],
                map=[data['a'], data['b']],
                orders=[d, e],
                gap=h,
                negative_coefficients=negative,
                column_norms=[str(norm(R) + norm(S)) for R, S in cols],
                real_price_before=low0['real'],
                real_price_after=low1['real'],
            )
        )
    return result


def run():
    result = {
        'one_extra': [],
        'joint': [],
        'fixtures': [],
        'controls': [],
        'transfers': [],
    }
    for n, a, bb, cap in [
        (27, 3, 1, 48),
        (871, 3, 1, 48),
        (63728127, 3, 1, 48),
        (5, 3, -1, 8),
        (17, 3, -1, 10),
        (13, 5, 1, 8),
        (17, 5, 1, 10),
    ]:
        data = native_data(n, a, bb, 2 * cap)
        orders = [d for d in range(1, cap + 1) if unit_hankel(data['x'], d)]
        result['transfers'] += transitions(data, orders)
        if bb == -1 or a == 5:
            for d in orders:
                B = rows(data, d)
                R, S = [F(-1), F(1)], [F(3), F(-1)]
                A = add(poly_product(B[0][0], R), poly_product(B[1][0], S))
                P = add(poly_product(B[0][1], R), poly_product(B[1][1], S))
                rr, ss = factor(data, d, B, A, P)
                ck(rr == R and ss == S, 'control full multiplier factorization')
                paid = integer_bill(n, A, P)
                ck(
                    paid['K'] == 2 * d and paid['value_odd'] == '1',
                    'exact control primitive conductor',
                )
                ck(F(paid['paid_to_divisor']) >= 1, 'no false cycle contradiction')
                result['controls'].append(
                    dict(source=n, map=[a, bb], d=d, price=paid['paid_to_divisor'])
                )
        for d in range(3, cap + 1):
            if not unit_hankel(data['x'], d):
                continue
            rec = one(data, d, d - 2, d - 1, 2 * d - 3)
            if rec:
                result['one_extra'].append(rec)
            jr = joint(data, d)
            if jr:
                result['joint'].append(jr)
        print('done', n, a, bb, flush=True)
    data = native_data(63728127, 3, 1, 96)
    rec = one(data, 48, 16, 48, 94)
    ck(rec is not None, 'specified full-width fixture available')
    ck(
        F(14625, 1000) < F(rec['full_minimum']['real']) < F(14626, 1000),
        'strict entire-space real price interval',
    )
    result['fixtures'].append(rec)
    ck(
        len(result['one_extra']) == 25
        and len(result['joint']) == 19
        and len(result['controls']) == 17
        and len(result['transfers']) == 70,
        'complete declared degree-completion domains',
    )
    ck(
        all(
            r['rank'] == 2
            and r['repaired_rank'] == 3
            and not r['forced_constant_head']['integer']
            for r in result['joint']
        ),
        'all specified two-bank constant-head obstructions and paid repairs',
    )
    from util.surplus_certificates import replay

    result['surplus'] = replay()
    return result
