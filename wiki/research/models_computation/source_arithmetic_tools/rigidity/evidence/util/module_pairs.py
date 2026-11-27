"""Exact arithmetic test: full source-zero module, differential, paid remainder."""

from .checks import require
import json
import math
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq, fmpq_poly as Poly, fmpz_mat
from . import hankel_span as hs
from .kernel_interfaces import lift

OUT = Path(__file__).resolve().parent


def lead(row):
    d, j = max(((a.degree(), j) for j, a in enumerate(row)))
    require(d >= 0, 'd >= 0')
    return (d, j)


def popov(rows):
    rows = [[Poly(a) for a in row] for row in rows]
    steps = 0
    while lead(rows[0])[1] == lead(rows[1])[1]:
        d0, j = lead(rows[0])
        d1, _ = lead(rows[1])
        hi, lo = (0, 1) if d0 > d1 else (1, 0)
        dh, _ = lead(rows[hi])
        dl, _ = lead(rows[lo])
        mult = Poly([0] * (dh - dl) + [rows[hi][j][dh] / rows[lo][j][dl]])
        rows[hi] = [rows[hi][k] - mult * rows[lo][k] for k in range(2)]
        steps += 1
        require(steps < 10000, 'steps < 10000')
    return rows


def remainder(pair, rows):
    out = [Poly(a) for a in pair]
    piv = {lead(row)[1]: (lead(row)[0], row) for row in rows}
    steps = 0
    while True:
        candidates = [
            (out[j].degree(), j) for j in range(2) if out[j].degree() >= piv[j][0]
        ]
        if not candidates:
            return out
        d, j = max(candidates)
        dr, row = piv[j]
        mult = Poly([0] * (d - dr) + [out[j][d] / row[j][dr]])
        out = [out[k] - mult * row[k] for k in range(2)]
        steps += 1
        require(steps < 10000, 'steps < 10000')


def valuation0(poly):
    if not poly:
        return math.inf
    return next((i for i in range(poly.degree() + 1) if poly[i]))


def coeffs(poly):
    return [F(str(poly[i])) for i in range(poly.degree() + 1)]


def primitive(pair):
    cc = [coeffs(a) for a in pair]
    D = math.lcm(*(x.denominator for r in cc for x in r))
    ints = [[int(D * x) for x in r] for r in cc]
    g = math.gcd(*(x for r in ints for x in r))
    return ([Poly([x // g for x in r]) for r in ints], D, g)


def one(p, q, c, word, y, kind):
    M = len(word)
    beta = fmpq(q, p)
    E = Poly(word)
    XM = Poly([0] * M + [1])
    ell = Poly([-q, p])
    start = [[Poly([c]), c * E - p * y[M] * XM], [Poly([]), ell * XM]]
    rows = popov(start)
    G = lambda a, b: p * y[0] * F(str(a(beta))) + c * F(str(b(beta)))
    for A, P in rows:
        require(
            valuation0(A * E - P) >= M and G(A, P) == 0,
            'valuation0(A * E - P) >= M and G(A, P) == 0',
        )
    W = rows[0][0] * rows[1][1] - rows[1][0] * rows[0][1]
    require(W == c * XM * ell, 'W == c * XM * ell')
    require(
        sum((lead(row)[0] for row in rows)) == M + 1,
        'sum((lead(row)[0] for row in rows)) == M + 1',
    )
    A1, P1 = rows[0]
    A2, P2 = rows[1]
    C = A2 * A1.derivative() - A1 * A2.derivative()
    D = A2 * P1.derivative() - A1 * P2.derivative()
    val = G(C, D)
    require(
        val == -c * c * p * F(q, p) ** M and val != 0,
        'val == -c * c * p * F(q, p) ** M and val != 0',
    )
    require(valuation0(C * E - D) >= M - 1, 'valuation0(C * E - D) >= M - 1')
    rem = remainder([C, D], rows)
    require(
        G(*rem) == val and valuation0(rem[0] * E - rem[1]) >= M - 1,
        'G(*rem) == val and valuation0(rem[0] * E - rem[1]) >= M - 1',
    )
    for row in rows:
        dr, j = lead(row)
        require(rem[j].degree() < dr, 'rem[j].degree() < dr')
    prim, clear, content = primitive(rem)
    d = max((a.degree() for a in prim))
    m = M - 1
    normal = None
    if M % 2:
        n = (M + 1) // 2
        hankel = fmpz_mat([[y[i + j + 1] for j in range(n)] for i in range(n)])
        determinant = int(hankel.det())
        normal = bool(determinant)
        top_norm2 = sum((y[j + 1] ** 2 for j in range(n)))
        row_norm2 = n * c * c * max(word, default=0) ** 2
        require(
            q ** (2 * n - 2) * determinant**2 <= top_norm2 * row_norm2 ** (n - 1),
            'q ** (2 * n - 2) * determinant ** 2 <= top_norm2 * row_norm2 ** (n - 1)',
        )
        if normal:
            require(
                [lead(row)[0] for row in rows] == [n, n],
                '[lead(row)[0] for row in rows] == [n, n]',
            )
            require(d <= n - 1, 'd <= n - 1')
    Gv = G(*prim)
    require(Gv == F(clear, content) * val, 'Gv == F(clear, content) * val')
    Z = p**d * Gv
    require(
        Z.denominator == 1 and Z and (Z.numerator % q**m == 0),
        'Z.denominator == 1 and Z and (Z.numerator % q ** m == 0)',
    )
    clearing_charge = F(clear, content) * c * c * q * F(p) ** (d + 1 - M)
    require(clearing_charge == abs(Z) / q**m, 'clearing_charge == abs(Z) / q ** m')
    require(
        clearing_charge.denominator == 1 and clearing_charge >= 1,
        'clearing_charge.denominator == 1 and clearing_charge >= 1',
    )
    weight = lambda a: sum((abs(x) * F(q, p) ** i for i, x in enumerate(coeffs(a))))
    bill = p**d * (p * abs(y[0]) * weight(prim[0]) + abs(c) * weight(prim[1]))
    require(
        bill.denominator == 1 and bill >= abs(Z) >= q**m,
        'bill.denominator == 1 and bill >= abs(Z) >= q ** m',
    )
    return {
        'p': p,
        'q': q,
        'c': c,
        'M': M,
        'kind': kind,
        'y0': str(y[0]),
        'yM': str(y[M]),
        'pivot_degrees': [lead(row)[0] for row in rows],
        'differential_degree': max(C.degree(), D.degree()),
        'reduced_degree': d,
        'precision': m,
        'D': clear,
        'g': content,
        'normal_hankel': normal,
        'exact_clearing_charge': str(clearing_charge),
        'Z': str(Z),
        'bill': str(bill),
        'bill_ratio': str(bill / q**m),
        'primitive_pair': [[str(x) for x in coeffs(a)] for a in prim],
    }
