"""Terminal-width endpoint refresh with full primitive source price."""

from fractions import Fraction as F
import math
from flint import fmpq, fmpq_mat
from util.projective_envelope import ck, ev, norm
from util.wide_contact import integer_bill
from util.exact_offset import native_data, bounded_offset_control
from util.full_conductor import poly_product


def old_columns(data, b, start, cap):
    pivots = {}
    chosen = []
    for q in range(max(b + 1, start), cap + 1):
        v = sum((data['e'][q - b + s] << s for s in range(b + 1)))
        while v:
            k = v.bit_length() - 1
            if k in pivots:
                v ^= pivots[k]
            else:
                pivots[k] = v
                chosen.append(q)
                break
        if len(chosen) == b + 1:
            return chosen
    return None


def make_bank(data, b, start, cap):
    old = old_columns(data, b, start, cap)
    if old is None:
        return None
    Q = max(old) + 1
    q = old + [Q]
    f = data['f']
    y = data['y']
    rows = [[f[k - b + s] for k in q] for s in range(b)]
    rows += [[y[k] for k in q], [F(2 ** (Q - k)) for k in q]]
    C = fmpq_mat([[fmpq(x.numerator, x.denominator) for x in row] for row in rows])
    Ci = C.inv()
    inv = [[F(str(Ci[i, j])) for j in range(b + 2)] for i in range(b + 2)]
    ck(
        all((x.denominator % 2 for row in inv for x in row)),
        'whole old bank inverse is 2-adically integral',
    )
    return (b, Q, q, inv)


def multiply(inv, rhs):
    return [sum((x * y for x, y in zip(row, rhs))) for row in inv]


def polys(data, m, b, q, c, a0):
    A = [F(0)] * (m - b)
    A[0] = F(a0)
    for k, x in zip(q, c):
        A[m - k] += x
    prod = poly_product(A, data['f'][:m])
    P = prod[: m - b]
    ck(all((x == 0 for x in prod[m - b : m])), 'complete high contact')
    return (A, P)


def optimum(n, base, slope):
    weights = [n * 2**j for j in range(len(base) // 2)] + [
        2**j for j in range(len(base) // 2)
    ]
    roots = [-x / y for x, y in zip(base, slope) if y]
    ck(roots, 'nonconstant integer head selector')
    candidates = {int(x // 1) + j for x in roots for j in [0, 1]}
    obj = lambda w: sum((h * abs(x + w * y) for h, x, y in zip(weights, base, slope)))
    val, w = min(((obj(w), w) for w in candidates))
    real = min((obj(w) for w in roots))
    return (val, w, real)


def case(data, m, b, start, cap):
    bank = make_bank(data, b, start, cap)
    if bank is None:
        return None
    b, Q, q, inv = bank
    if Q >= m:
        return None
    n = data['source']
    f = data['f']
    y = data['y']
    t = [2**i * x for i, x in enumerate(y)]
    rhs = [-f[m - b + s] for s in range(b)] + [1 - y[m], F(0)]
    c0 = multiply(inv, rhs)
    c1 = [row[-1] for row in inv]
    A0, P0 = polys(data, m, b, q, c0, 1)
    A1, P1 = polys(data, m, b, q, c1, 0)
    ck(n * ev(A0) + ev(P0) == 2**m and ev(A0) == 1, 'entire base images')
    ck(n * ev(A1) + ev(P1) == 0 and ev(A1) == 2 ** (m - Q), 'entire parameter images')
    val, w, real = optimum(n, A0 + P0, A1 + P1)
    A = [x + w * z for x, z in zip(A0, A1)]
    P = [x + w * z for x, z in zip(P0, P1)]
    bill = integer_bill(n, A, P)
    ck(
        bill['K'] == m and bill['value_odd'] == '1',
        'primitive conductor and endpoint, with entire content',
    )
    ck(
        int(bill['D']) == int(bill['content']),
        'least odd clearing refunded exactly once',
    )
    ck(F(bill['paid_to_divisor']) == val / 2**m, 'full ordinary polynomial bill')
    ck(
        bill['pair']
        == [str(1 + 2 ** (m - Q) * w), str(2**m - n * (1 + 2 ** (m - Q) * w))],
        'primitive original head and original affine tail',
    )
    old0 = multiply(inv, [F(0)] * b + [F(1), F(0)])
    B0, R0 = polys(data, Q, b, q, old0, 0)
    B1, R1 = polys(data, Q, b, q, c1, 0)
    ck(ev(B0) == 0 and n * ev(B0) + ev(R0) == 2**Q, 'old base entire image')
    ck(ev(B1) == 1 and n * ev(B1) + ev(R1) == 0, 'old parameter entire image')
    oldval, oldw, oldreal = optimum(n, B0 + R0, B1 + R1)
    corr = multiply(inv, [-f[m - b + s] for s in range(b)] + [-y[m], F(0)])
    Ac, Pc = polys(data, m, b, q, corr, 1)
    ck(ev(Ac) == 1 and n * ev(Ac) + ev(Pc) == 0, 'complete original zero correction')
    shift = m - Q
    for wtest in [w, oldw, 0, 1, -1]:
        B = [x + wtest * z for x, z in zip(B0, B1)]
        R = [x + wtest * z for x, z in zip(R0, R1)]
        AA = [x + wtest * z for x, z in zip(A0, A1)]
        PP = [x + wtest * z for x, z in zip(P0, P1)]
        ck(
            all(
                (
                    AA[j] == Ac[j] + (B[j - shift] if j >= shift else 0)
                    for j in range(len(AA))
                )
            ),
            'exact old-head shift plus independent correction',
        )
        ck(
            all(
                (
                    PP[j] == Pc[j] + (R[j - shift] if j >= shift else 0)
                    for j in range(len(PP))
                )
            ),
            'exact old-tail shift plus independent correction',
        )
    correction = n * norm(Ac) + norm(Pc)
    ck(
        abs(val / 2**m - oldval / 2**Q) <= correction / 2**m,
        'uniform integer-minimum transfer',
    )
    ck(
        abs(real / 2**m - oldreal / 2**Q) <= correction / 2**m,
        'uniform real-minimum transfer',
    )
    positive = all((x >= 0 for x in f[:m]))
    J = None
    if positive:
        J = sum(
            (
                t[k - b]
                * F(1, 2**k)
                * (
                    sum((2 ** (b - s) * abs(inv[i][s]) for s in range(b)))
                    + abs(inv[i][b])
                )
                for i, k in enumerate(q)
            )
        )
        ck(
            correction <= t[m] * (1 + J),
            'actual finite inverse and full correction bill',
        )
    out = dict(
        source=n,
        map=[data['a'], data['b']],
        m=m,
        b=b,
        Q=Q,
        columns=q,
        price=str(val / 2**m),
        w=w,
        real=str(real / 2**m),
        primitive=bill,
        old_price=str(oldval / 2**Q),
        old_w=oldw,
        old_real=str(oldreal / 2**Q),
        correction=str(correction),
        J=str(J) if J is not None else None,
        mode='early' if start <= b + 1 else 'later',
        row=[str(x) for x in A + P],
    )
    if positive:
        cprice = (n * norm(A0) + norm(P0)) / 2**m
        delta = t[m] - t[b + 1]
        if delta > 0:
            fixed_lower = 1 + 2 * n * max(F(0), 1 - t[m] / 2**m) / delta
            ck(
                cprice >= fixed_lower,
                'fixed original head must pay the endpoint spread',
            )
        out['fixed_head_price'] = str(cprice)
        if delta > 0:
            out['fixed_head_lower'] = str(fixed_lower)
    return out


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
        data = native_data(n, a, bb, 192)
        cuts = [32, 64, 96, 128, 192] if a == 3 and bb == 1 else [20, 32, 48]
        for m in cuts:
            for b in [1, 2, 4, 8, 16]:
                if 2 * b + 3 >= m:
                    continue
                for start, cap in [(b + 1, min(m - 2, 2 * b + 16)), (m // 2, m - 2)]:
                    rec = case(data, m, b, start, cap)
                    if rec:
                        out.append(rec)
    data = bounded_offset_control(27, 8, 64, 32)
    for m in [64, 96]:
        for b in [1, 2, 4, 8]:
            rec = case(data, m, b, b + 1, min(m - 2, 2 * b + 16))
            if rec:
                rec['control'] = [27, 8, 64]
                out.append(rec)
    return out
