"""Joint native representations and the exact full-width boundary construction."""
from .checks import require
from fractions import Fraction as F
import math
from flint import fmpz_mat, fmpq_poly as Poly
from .modules import native, v2
from .lattices import normalize, saturated_kernel, price

def boundary(source, a, b, m, normalized):
    if normalized:
        yy, ff, _ = normalize(source, a, b, m)
    else:
        yy, ff, _ = native(source, a, b, m)
        yy = list(map(F, yy))
        ff = list(map(F, ff))
    j = next((j for j in range(1, m) if yy[j].numerator % 2))
    i = m - j
    delta = yy[j] - 2 ** i * yy[m]
    require('delta.numerator % 2 and delta.denominator % 2', delta.numerator % 2 and delta.denominator % 2)
    z = (1 - yy[m]) / delta
    aa = [F(0)] * m
    aa[0] = 1 - 2 ** i * z
    aa[i] = z
    pp = [sum((aa[l] * ff[k - l] for l in range(k + 1))) for k in range(m)]
    require('all((v.denominator % 2 for v in aa + pp))', all((v.denominator % 2 for v in aa + pp)))
    D = math.lcm(*(v.denominator for v in aa + pp))
    A = Poly([int(D * v) for v in aa])
    P = Poly([int(D * v) for v in pp])
    require('D % 2 and A(2) == D and (P(2) == D * ((1 << m) - source))', D % 2 and A(2) == D and (P(2) == D * ((1 << m) - source)))
    r = price(A, P, source, m)
    require("r and r['original_pair'] == ['1', str((1 << m) - source)]", r and r['original_pair'] == ['1', str((1 << m) - source)])
    require("r['K'] == m and r['value'] == str(1 << m)", r['K'] == m and r['value'] == str(1 << m))
    if 1 << m >= source:
        require("int(r['bill']) == 1 << m", int(r['bill']) == 1 << m)
    return dict(source=source, map=[a, b], m=m, normalized=normalized, pivot_state=j, delta=str(delta), clear=str(D), price=r)

def joint(source, a, b, n):
    m = 2 * n - 2
    d = n - 1
    _, full, _ = native(source, a, b, m)
    _, norm, _ = normalize(source, a, b, m)
    rows = []
    for k in range(m):
        row = [F(full[k - j]) if 0 <= k - j < m else F(0) for j in range(n)]
        row += [norm[k - j] if 0 <= k - j < m else F(0) for j in range(n)]
        row += [F(-int(k == j)) for j in range(n)]
        D = math.lcm(*(x.denominator for x in row))
        rows.append([int(D * x) for x in row])
    K = saturated_kernel(rows, 3 * n)
    w = [source * 2 ** j for j in range(n)] * 2 + [2 ** j for j in range(n)]
    reduced = fmpz_mat([[a * b for a, b in zip(row, w)] for row in K]).lll()
    rr = []
    for i in range(reduced.nrows()):
        r = [int(reduced[i, j]) // w[j] for j in range(3 * n)]
        require('all((r[j] * w[j] == reduced[i, j] for j in range(3 * n)))', all((r[j] * w[j] == reduced[i, j] for j in range(3 * n))))
        require('all((sum((x * y for x, y in zip(r, row))) == 0 for row in rows))', all((sum((x * y for x, y in zip(r, row))) == 0 for row in rows)))
        rr.append(r)
    trials = list(rr)
    for i in range(len(rr)):
        for j in range(i):
            for s in [-1, 1]:
                trials.append([x + s * y for x, y in zip(rr[i], rr[j])])

    def form(r):
        A = Poly([r[i] + r[n + i] for i in range(n)])
        P = Poly(r[2 * n:])
        return price(A, P, source, m)
    vals = []
    for r in K:
        A = Poly([r[i] + r[n + i] for i in range(n)])
        P = Poly(r[2 * n:])
        z = int(source * A(2) + P(2))
        require('z % (1 << m) == 0', z % (1 << m) == 0)
        vals.append(z)
    tested = []
    for r in trials:
        f = form(r)
        if f and int(f['original_pair'][0]) and (2 * f['K'] >= m):
            f['polynomials'] = [r[:n], r[n:2 * n], r[2 * n:]]
            f['polynomial_excess'] = math.log2(sum((abs(x) * y for x, y in zip(r, w)))) - m
            tested.append(f)
    return dict(source=source, map=[a, b], n=n, m=m, d=d, rank=len(K), zero_reduced_rows=sum((form(r) is None for r in rr)), image_quotient=str(math.gcd(*vals) // (1 << m)), best=min(tested, key=lambda r: r['excess']) if tested else None)
