"""Construct a row-reduced order-m approximant module, with every height paid."""

from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm

from .boundary import require
from .pairs import code_lcg


def trim(p):
    while p and p[-1] == 0:
        p.pop()
    return p


def subshift(p, q, s, c):
    out = p + [F(0)] * max(0, len(q) + s - len(p))
    for j, v in enumerate(q):
        out[j + s] -= c * v
    return trim(out)


def mul(p, q):
    r = [F(0)] * max(0, len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return trim(r)


def lead(row):
    degrees = [len(p) - 1 for p in row]
    d = max(degrees)
    return d, max(j for j in range(2) if degrees[j] == d)


def build(code):
    m = len(code)
    rows = [[[F(0)] * m + [F(1)], []], [trim(list(map(F, code))), [F(1)]]]
    for steps in range(4 * m + 10):
        ls = [lead(r) for r in rows]
        if ls[0][1] != ls[1][1]:
            break
        i = 0 if ls[0][0] >= ls[1][0] else 1
        j = 1 - i
        shift = ls[i][0] - ls[j][0]
        pos = ls[i][1]
        c = rows[i][pos][-1] / rows[j][pos][-1]
        rows[i] = [subshift(rows[i][h], rows[j][h], shift, c) for h in range(2)]
    else:
        raise AssertionError("row-reduction potential failed to decrease")
    det = subshift(mul(rows[0][0], rows[1][1]), mul(rows[1][0], rows[0][1]), 0, F(1))
    require(det == [F(0)] * m + [F(1)], "unimodular polynomial determinant")
    int_rows = []
    for row in rows:
        den = lcm(*(v.denominator for p in row for v in p))
        raw = [[int(den * v) for v in p] for p in row]
        content = reduce(gcd, (abs(v) for p in raw for v in p))
        int_rows.append([[v // content for v in p] for p in raw])
    det = subshift(
        mul(int_rows[0][0], int_rows[1][1]),
        mul(int_rows[1][0], int_rows[0][1]),
        0,
        F(1),
    )
    require(
        len(det) == m + 1 and all(x == 0 for x in det[:m]),
        "primitive rows retain a monomial determinant",
    )
    degrees = [lead(r)[0] for r in int_rows]
    require(sum(degrees) == m, "predictable row degrees")
    for A, B in int_rows:
        rem = subshift(mul(B, list(code)), A, 0, F(1))
        require(all(v == 0 for v in rem[:m]), "formal module membership")
    return int_rows, degrees, int(det[-1]), steps


def main():
    cases = [
        ("fixed short repaired code", tuple(map(int, "1001011010110011"))),
        ("fixed short negative code", tuple(map(int, "000101100"))),
        ("fixed long Thue-Morse prefix", tuple(i.bit_count() % 2 for i in range(64))),
        ("fixed lcg_1 prefix", code_lcg(1, 64)),
        ("periodic control", tuple(map(int, ("000101100" * 4)[:32]))),
    ]
    out = []
    for label, code in cases:
        rows, degrees, c, steps = build(code)
        m = len(code)
        d = (54 * m + 99) // 100
        dim = sum(max(0, d - e + 1) for e in degrees)
        out.append(
            {
                "label": label,
                "code": "".join(map(str, code)),
                "m": m,
                "d": d,
                "basis_degrees": degrees,
                "dimension": dim,
                "evaluation_rank": sum(e <= d for e in degrees),
                "primitive_monomial_coefficient": c,
                "coefficient_height_bits": [
                    max(abs(v) for p in r for v in p).bit_length() for r in rows
                ],
                "rows": rows,
                "reductions": steps,
            }
        )
    return out
