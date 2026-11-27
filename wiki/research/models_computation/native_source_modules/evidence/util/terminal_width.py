"""Fixed terminal width interpolation with a fixed original prefix basis."""

from fractions import Fraction as F
from flint import fmpq, fmpq_mat
from util.projective_envelope import basis, ev, norm, ck
from util.wide_contact import integer_bill
from util.exact_offset import native_data, bounded_offset_control
from util.full_conductor import poly_product, unit_hankel


def choose_columns(data, b, cap):
    pivots = {}
    chosen = []
    for q in range(b + 1, cap + 1):
        v = sum((data['e'][q - b + s] << s for s in range(b)))
        w = v
        while w:
            k = w.bit_length() - 1
            if k in pivots:
                w ^= pivots[k]
            else:
                pivots[k] = w
                chosen.append(q)
                break
        if len(chosen) == b:
            return chosen
    return None


def case(data, b, m):
    n, f = (data['source'], data['f'])
    t = [2**j * y for j, y in enumerate(data['y'])]
    q = choose_columns(data, b, min(2 * b + 16, m - 1))
    if q is None:
        return None
    C = fmpq_mat(
        [
            [fmpq(f[k - b + s].numerator, f[k - b + s].denominator) for k in q]
            for s in range(b)
        ]
    )
    inv = C.inv()
    rhs = [f[m - b + s] for s in range(b)]
    c = [-sum((F(str(inv[i, s])) * rhs[s] for s in range(b))) for i in range(b)]
    A = [F(0)] * (m - b)
    A[0] = 1
    for k, v in zip(q, c):
        A[m - k] += v
    prod = poly_product(A, f[:m])
    P = prod[: m - b]
    ck(all((v == 0 for v in prod[m - b : m])), 'all terminal equations exact')
    aa = [2 ** (m - k) * v for k, v in zip(q, c)]
    Z = n * ev(A) + ev(P)
    W = n * norm(A) + norm(P)
    ck(
        Z == t[m - b] + sum((v * t[k - b] for k, v in zip(q, aa))),
        'entire original fixed-width identity',
    )
    positive = all((v >= 0 for v in f[:m]))
    if positive:
        H = t[m - b] + sum((abs(v) * t[k - b] for k, v in zip(q, aa)))
        ck(W <= H, 'complete fixed-width triangle bill')
    G = fmpq_mat(
        [
            [
                fmpq(
                    (2 ** (k - b + s) * f[k - b + s]).numerator,
                    (2 ** (k - b + s) * f[k - b + s]).denominator,
                )
                for k in q
            ]
            for s in range(b)
        ]
    )
    Gi = G.inv()
    gamma = sum(
        (
            t[k - b] * sum((abs(F(str(Gi[i, s]))) for s in range(b)))
            for i, k in enumerate(q)
        )
    )
    tail = max((abs(2**j * f[j]) for j in range(m - b, m)))
    if positive:
        ck(
            sum((abs(v) * t[k - b] for k, v in zip(q, aa))) <= gamma * tail,
            'fixed early inverse bound',
        )
    rec = dict(
        source=n,
        map=[data['a'], data['b']],
        m=m,
        b=b,
        columns=q,
        Z=str(Z),
        W=str(W),
        gamma=str(gamma),
        tail=str(tail),
    )
    if Z:
        rec['ratio'] = str(W / abs(Z))
        rec['primitive'] = integer_bill(n, A, P)
        if m % 2 == 0 and unit_hankel(data['x'], m // 2):
            d = m // 2
            Q = basis(data, d)
            u = 2**m * ev(A) / Z
            row = [u * x + y for x, y in zip(*Q)]
            rec['projected_ratio'] = str(
                (n * norm(row[: d + 1]) + norm(row[d + 1 :])) / 2**m
            )
            out = integer_bill(n, row[: d + 1], row[d + 1 :])
            rec['projected_primitive'] = out
            inp = integer_bill(n, [2**m * x / Z for x in A], [2**m * x / Z for x in P])
            ck(
                inp['pair'] == out['pair'] and inp['K'] == out['K'],
                'fixed-width projection full pair',
            )
    return rec


def run():
    out = []
    for n, a, bb in [
        (27, 3, 1),
        (871, 3, 1),
        (63728127, 3, 1),
        (5, 3, -1),
        (17, 3, -1),
        (13, 5, 1),
        (17, 5, 1),
    ]:
        data = native_data(n, a, bb, 112)
        for b in [1, 2, 4, 8, 16]:
            for m in [32, 64, 80, 96]:
                if b >= m // 2:
                    continue
                r = case(data, b, m)
                if r:
                    out.append(r)
    data = bounded_offset_control(27, 8, 64, 32)
    for b in [1, 2, 4, 8]:
        for m in [64, 80]:
            r = case(data, b, m)
            if r:
                r['control'] = [27, 8, 64]
                out.append(r)
    return out
