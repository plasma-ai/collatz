"""Exact small tests of the fixed-degree boundary model and scalar families."""

from __future__ import annotations

from flint import fmpq

from util.core import bank
from util.field_descent import ONE, ZERO, inv, monomial, mul, power, project
from util.weighted_source import field_data


def require(condition, message):
    if not condition:
        raise ValueError(message)


def vp(x, p):
    x = abs(int(x))
    k = 0
    if not x:
        return None
    while x % p == 0:
        x //= p
        k += 1
    return k


def boundary(h, m, a=3, eta=1):
    N = 2 * h
    r = monomial(26, a)
    zs = [monomial(295, a**11), monomial(275, a**10)]
    base = [ONE]
    for z in zs:
        for k in range(1, h + 1):
            node = mul(power(r, -k), inv(z))
            nxt = [ZERO] * (len(base) + 1)
            for i, c in enumerate(base):
                nxt[i] -= mul(node, c)
                nxt[i + 1] += c
            base = nxt
    x = power(r, m)
    y = fmpq(a, 2) ** m
    b = fmpq(a, 2) ** 10
    fd = field_data(h, 2, m, a, eta)
    partial = []
    for z in zs:
        partial.append(
            sum(
                (mul(power(r, k * (k - 1) // 2), power(z, k)) for k in range(m + 1)),
                ZERO,
            )
        )
    Xm = (partial[0] - b * partial[1] + b * ONE) * fmpq(eta, a**10)
    W = mul(power(r, m * (m - 1) // 2), power(zs[0], m))
    spans = []
    actual_spans = []
    for j, (A, C) in enumerate(fd):
        aa = ZERO
        rr = ZERO
        exponents = []
        combined = {}
        for i, c in enumerate(base):
            co = mul(c, power(r, -(i + j) * (i + j + 1) // 2))
            aa += mul(co, power(x, i - N))
            for d in range(i + j):
                term = mul(co, power(r, d * (d + 1) // 2))
                for ss, z in enumerate(zs):
                    key = (i - N - d, ss)
                    combined[key] = combined.get(key, ZERO) + mul(term, power(z, -d))
                term = mul(term, power(zs[0], -d) - b * y * power(zs[1], -d))
                rr += mul(term, power(x, i - N - d)) * fmpq(eta, a**10)
                exponents.append(i - N - d)
        require(
            aa == A and mul(rr, W) == mul(A, Xm) - C,
            'aa == A and mul(rr, W) == mul(A, Xm) - C',
        )
        spans.append([min(exponents), max(exponents)])
        actual = [k[0] for k, c in combined.items() if c]
        actual_spans.append([min(actual), max(actual)])
        require(
            min(actual) >= -N - j + 1 + min(j, h),
            'min(actual) >= -N - j + 1 + min(j, h)',
        )
    return dict(
        h=h,
        m=m,
        a=a,
        eta=eta,
        boundary_termwise_x_spans=spans,
        boundary_actual_x_spans=actual_spans,
        checked=True,
    )


def scalar(h, m, a=3, eta=1):
    rows = []
    for j, (A, C) in enumerate(field_data(h, 2, m, a, eta)):
        rat = project(mul(inv(A), C))
        c0 = int(rat.p)
        c1 = int(rat.q)
        H = (abs(c0) + abs(c1)).bit_length()
        precision = 2 * H + 1000
        ev = (c1 * bank(a, eta, 10, precision) - c0) % (1 << precision)
        V = vp(ev, 2)
        require(
            V is not None and precision - 50 > V, 'V is not None and V < precision - 50'
        )
        rows.append(
            dict(
                h=h,
                m=m,
                a=a,
                eta=eta,
                j=j,
                H=H,
                V=V,
                margin=V - H,
                v_a_leading=vp(c1, a),
                v_a_constant=vp(c0, a),
                negative_root=c0 * c1 < 0,
            )
        )
    return rows
