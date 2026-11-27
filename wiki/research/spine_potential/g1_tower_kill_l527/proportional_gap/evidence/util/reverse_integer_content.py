"""Pay all specialized cofactor gcds and compare the proved cyclic divisor."""

from __future__ import annotations

import math
import time

from flint import fmpq, fmpq_mat, fmpz_mat

WEIGHT = {0: 1, 3: 1, 8: 2, 11: 2, 15: 2, 16: 2}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def value(k, s, n, a):
    sigma = (13 * s * s + 282 * s) % 20

    def bc(j):
        e = sigma + 13 * j * j - (282 + 26 * s) * j
        u, v = divmod(e, 20)
        return WEIGHT.get(v, 0) * fmpq(2) ** u

    beta = bc(k) - fmpq(2) ** (3 * n + k - 11 - s) * bc(k - 1)
    return beta * fmpq(a) ** ((-k * k + (21 + 2 * s) * k) // 2 - 10)


def valuation(v, p):
    out = 0
    while v and v % p == 0:
        v //= p
        out += 1
    return out


def run(q, a=3):
    start = time.monotonic()
    m, p = (5 * q, q)
    n, s = divmod(m, 10)
    vals = {k: value(k, s, n, a) for k in range(1, 2 * q + 1)}
    rows = []
    # Only row content outside 2a can remove the stated specialization divisor.
    odd_rows = []
    for i in range(q):
        row = [vals[p + i + 1 - j] for j in range(q + 1)]
        d = math.lcm(*(int(x.q) for x in row))
        row = [int(x * d) for x in row]
        g = math.gcd(*row)
        odd_rows.append(g // 2 ** valuation(g, 2) // a ** valuation(g, a))
        rows.append([v // g for v in row])
    square = [row[1:] for row in rows]
    mat = fmpq_mat(square)
    sol = mat.solve(fmpq_mat([[-row[0]] for row in rows]))
    det = int(fmpz_mat(square).det())
    cof = [det] + [int(sol[j, 0] * det) for j in range(q)]
    require(
        all((sol[j, 0] * det == cof[j + 1] for j in range(q))),
        'all((sol[j, 0] * det == cof[j + 1] for j in range(q)))',
    )
    require(
        fmpz_mat(rows) * fmpz_mat([[v] for v in cof]) == fmpz_mat(q, 1),
        'fmpz_mat(rows) * fmpz_mat([[v] for v in cof]) == fmpz_mat(q, 1)',
    )
    g = math.gcd(*cof)
    two = valuation(g, 2)
    va = valuation(g, a)
    other = g // 2**two // a**va
    cyc = math.prod(
        (
            (a ** (10 * j) - 2 ** (13 * j)) ** (q - 20 * j)
            for j in range(1, (q - 1) // 20 + 1)
        )
    )
    require(other % abs(cyc) == 0, 'other % abs(cyc) == 0')
    extra = other // abs(cyc)
    record = dict(
        q=q,
        m=m,
        a=a,
        raw_bits=max((abs(v).bit_length() for v in cof)),
        two_order=two,
        a_order=va,
        other_bits=other.bit_length(),
        cyclic_bits=abs(cyc).bit_length(),
        extra_content=str(extra),
        extra_bits=extra.bit_length(),
        primitive_bits=max((abs(v // g).bit_length() for v in cof)),
        nonunit_odd_row_count=sum((v != 1 for v in odd_rows)),
        seconds=round(time.monotonic() - start, 3),
    )
    return record
