"""Construct the local formal source relations with all coefficient denominators."""

from __future__ import annotations

import json
import math
from pathlib import Path

from flint import fmpq, fmpq_poly

from util.asymmetric_windows import expected
from util.odd_descent import parity_block
from util.polynomial_parameter import tshift
from util.scalar_deformation import source

ASSETS = Path(__file__).resolve().parent.parent / 'assets/taylor_quotient'


def need(x, msg):
    if not x:
        raise ValueError(msg)


class Rat:
    def __init__(self, n=0, d=1):
        if isinstance(n, Rat):
            self.n, self.d = n.n, n.d
            return
        n = n if isinstance(n, fmpq_poly) else fmpq_poly([n])
        d = d if isinstance(d, fmpq_poly) else fmpq_poly([d])
        need(d, 'nonzero denominator')
        g = n.gcd(d)
        n, d = n // g, d // g
        lc = d.leading_coefficient()
        self.n, self.d = n / lc, d / lc

    def __add__(self, b):
        b = Rat(b)
        return Rat(self.n * b.d + b.n * self.d, self.d * b.d)

    __radd__ = __add__

    def __neg__(self):
        return Rat(-self.n, self.d)

    def __sub__(self, b):
        return self + -Rat(b)

    def __rsub__(self, b):
        return Rat(b) + -self

    def __mul__(self, b):
        b = Rat(b)
        return Rat(self.n * b.n, self.d * b.d)

    __rmul__ = __mul__

    def __truediv__(self, b):
        b = Rat(b)
        return Rat(self.n * b.d, self.d * b.n)


xx = fmpq_poly([0, 1])


def qp(k):
    return Rat(xx**k) if k >= 0 else Rat(1, xx ** (-k))


def prod(xs):
    ans = Rat(1)
    for x in xs:
        ans *= x
    return ans


def run(h, a, d):
    m = 18 * h // 5
    beta = fmpq(a, 2)
    us = [beta * qp(d + j) for j in range(3)]
    vs = [qp(-d - j - 1) for j in range(3)]
    ws = [beta * qp(-h - 1), qp(-h - 1)]

    def U(j, x):
        return prod([x - z for z in us[:j] + vs[j:]])

    def RR(part, x):
        if part == 0:
            return qp(m) * (x - us[0]) * (x - vs[2])
        return -qp(2 * h) * x * (x - ws[0]) * (x - ws[1])

    cc = []
    for part in range(2):
        c0 = RR(part, us[0]) / U(0, us[0])
        c3 = RR(part, vs[2]) / U(3, vs[2])
        c1 = (RR(part, us[1]) - c0 * U(0, us[1])) / U(1, us[1])
        c2 = -(qp(2 * h) if part else Rat(0)) - c0 - c1 - c3
        cc.append(
            [
                c * qp(2 * d * j + j * j) * beta**j
                for j, c in enumerate([c0, c1, c2, c3])
            ]
        )
    den = fmpq_poly([1])
    for row in cc:
        for c in row:
            den = den * c.d // den.gcd(c.d)
    ps = [[c.n * (den // c.d) for c in row] for row in cc]
    gg = fmpq_poly([])
    for row in ps:
        for p in row:
            gg = gg.gcd(p)
    ps = [[p // gg for p in row] for row in ps]
    # part 0 multiplies z1; part 1 is rational in q.
    fields = []
    for j in range(4):
        coord = [fmpq_poly([]) for _ in range(20)]
        for part in range(2):
            shift = 275 if part == 0 else 0
            offset = 10 if part == 0 else 0
            for k, c in enumerate(ps[part][j]):
                if c:
                    carry, e = divmod(26 * k + shift, 20)
                    coord[e] += fmpq_poly(
                        [c * fmpq(2) ** carry / a ** (k + offset)]
                    ).left_shift(k)
        fields.append(coord)
    common = math.lcm(*(int(c.q) for row in fields for p in row for c in p))
    content = math.gcd(*(int(c * common) for row in fields for p in row for c in p))
    fields = [[p * common / content for p in row] for row in fields]
    # Remove any additional rational-u polynomial common content.
    commonpoly = fmpq_poly([])
    for row in fields:
        for p in row:
            commonpoly = commonpoly.gcd(p)
    fields = [[p // commonpoly for p in row] for row in fields]
    clear = math.lcm(*(int(c.q) for row in fields for p in row for c in p))
    fields = [[p * clear for p in row] for row in fields]
    gg2 = math.gcd(*(int(c) for row in fields for p in row for c in p))
    fields = [[p / gg2 for p in row] for row in fields]
    need(any(p(1) for row in fields for p in row), 'nonzero evaluated field input')
    outer = h // 6 + 1
    Emax = max(expected(h, m, z)[5] for z in range(-h // 6, outer + 1))
    original = []
    for j, row in enumerate(fields):
        e = (-expected(h, m, d + j)[4]) % 20
        extra = Emax - expected(h, m, d + j)[5]
        v = [0] * 20
        for f, p in enumerate(row):
            carry, index = divmod(f - e, 20)
            value = p(1) * a**extra * fmpq(2) ** (1 + carry)
            need(value.q == 1, 'complete original input denominator clearing')
            v[index] += int(value)
        original.append(v)
    parity = None
    if h == 12 and d <= outer <= d + 3:
        block, _ = parity_block(h)
        parity = sum(original[outer - d][j] for j in block) % 2
        need(parity == 0, 'formal-null relation is in the full even bank kernel')
    for component in range(2):
        total = [fmpq_poly([]) for _ in range(20)]
        for j in range(4):
            target = source(h, a, d + j)[component]
            for e, p in enumerate(fields[j]):
                if p:
                    shifted = tshift(target, e)
                    total = [v + p * w for v, w in zip(total, shifted)]
        need(not any(total), 'full formal field A,C identity')
    deg = max(p.degree() for row in fields for p in row)
    rec = dict(
        h=h,
        a=a,
        delta=d,
        degree=deg,
        coefficient_bits=max(
            abs(int(c)).bit_length() for row in fields for p in row for c in p
        ),
        coefficient_l1_bits=sum(
            abs(int(c)) for row in fields for p in row for c in p
        ).bit_length(),
        field_polynomials_hex=[
            [[hex(int(c)) for c in p] for p in row] for row in fields
        ],
        full_formal_A_C_zero=True,
    )
    rec.update(
        original_input_hex=[[hex(v) for v in row] for row in original],
        evaluated_input_nonzero=True,
        outer_bank_parity=parity,
    )
    source.cache_clear()
    return rec


def check(checker):
    held = json.loads((ASSETS / 'formal_null.json').read_text())
    need(
        [(r['h'], r['a'], r['delta']) for r in held]
        == [(6, 3, -1), (6, 5, -1), (12, 3, -2), (12, 3, 0)],
        'complete formal-null test domain',
    )
    for record in held:
        actual = run(record['h'], record['a'], record['delta'])
        need(actual == record, 'entire reconstructed formal-null witness')
        checker.check(
            f'h={record["h"]}, a={record["a"]}, left={record["delta"]}: nonzero integral input with full formal A,C zero',
            True,
        )
