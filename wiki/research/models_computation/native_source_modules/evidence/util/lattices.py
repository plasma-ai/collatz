"""Saturated contact-lattice and odd-normalization repairs at fixed sources."""
from .checks import require
from fractions import Fraction as F
import math
from flint import fmpz_mat, fmpq, fmpq_poly as Poly
from .modules import basis_reduce, reduce_pair, coefficients, order, leading, native, v2

def normalize(source, a, b, M):
    states, corrections, parity = native(source, a, b, M)
    counts = [0]
    for e in parity:
        counts.append(counts[-1] + e)
    yy = [F(x, a ** o) for x, o in zip(states, counts)]
    ff = [F(b * e, a ** counts[j + 1]) for j, e in enumerate(parity)]
    require('all((2 * yy[j + 1] == yy[j] + ff[j] for j in range(M)))', all((2 * yy[j + 1] == yy[j] + ff[j] for j in range(M))))
    require('source + sum((z * 2 ** j for j, z in enumerate(ff))) == 2 ** M * yy[-1]', source + sum((z * 2 ** j for j, z in enumerate(ff))) == 2 ** M * yy[-1])
    return (yy, ff, counts)

def poly(vals):
    return Poly([fmpq(F(z).numerator, F(z).denominator) for z in vals])

def price(A, P, source, m):
    require('all((z.denominator == 1 for z in coefficients(A) + coefficients(P)))', all((z.denominator == 1 for z in coefficients(A) + coefficients(P))))
    aa, bb = (int(A(2)), int(P(2)))
    value = aa * source + bb
    if not value:
        return None
    require('value % (1 << m) == 0', value % (1 << m) == 0)
    content = math.gcd(aa, bb)
    K = m - v2(content)
    a, b = (aa // content, bb // content)
    bill = source * abs(a) + abs(b)
    require('a * source + b and v2(a * source + b) >= K', a * source + b and v2(a * source + b) >= K)
    return dict(original_pair=[str(a), str(b)], content=str(content), K=K, value=str(value // content), bill=str(bill), excess=math.log2(bill) - K)

def normalized_differential(source, a, b, n):
    M = 2 * n - 1
    yy, ff, counts = normalize(source, a, b, M)
    E = poly(ff)
    XM = Poly([0] * M + [1])
    rows = basis_reduce([[Poly([1]), E - poly([yy[-1]]) * XM], [Poly([]), Poly([-2, 1]) * XM]])
    A1, P1 = rows[0]
    A2, P2 = rows[1]
    require('A1 * P2 - A2 * P1 == XM * Poly([-2, 1])', A1 * P2 - A2 * P1 == XM * Poly([-2, 1]))
    rem = reduce_pair([A2 * A1.derivative() - A1 * A2.derivative(), A2 * P1.derivative() - A1 * P2.derivative()], rows)
    require('F(str(source * rem[0](2) + rem[1](2))) == -(1 << M)', F(str(source * rem[0](2) + rem[1](2))) == -(1 << M))
    require('order(rem[0] * E - rem[1]) >= M - 1', order(rem[0] * E - rem[1]) >= M - 1)
    H = [[yy[i + j + 1] for j in range(n)] for i in range(n)]
    HH = []
    for row in H:
        D = math.lcm(*(v.denominator for v in row))
        HH.append([int(D * v) for v in row])
    normal = bool(fmpz_mat(HH).det())
    degrees = [leading(row)[0] for row in rows]
    if normal:
        require('degrees == [n, n] and max((p.degree() for p in rem)) <= n - 1', degrees == [n, n] and max((p.degree() for p in rem)) <= n - 1)
    cc = [coefficients(p) for p in rem]
    D = math.lcm(*(v.denominator for row in cc for v in row))
    vals = [[int(D * v) for v in row] for row in cc]
    g = math.gcd(*(v for row in vals for v in row))
    vals = [[v // g for v in row] for row in vals]
    A, P = map(Poly, vals)
    bill = source * sum((abs(v) * 2 ** j for j, v in enumerate(vals[0])))
    bill += sum((abs(v) * 2 ** j for j, v in enumerate(vals[1])))
    out = price(A, P, source, M - 1)
    require('out', out)
    return dict(source=source, map=[a, b], n=n, M=M, normal=normal, pivots=degrees, input_odd_denominator=str(a ** counts[-1]), primitive_polynomials=vals, clear=str(D), content=str(g), polynomial_excess=math.log2(bill) - (M - 1), price=out)

def saturated_kernel(rows, nvars):
    if not rows:
        return [[int(i == j) for j in range(nvars)] for i in range(nvars)]
    C = fmpz_mat(rows).transpose()
    H, T = C.hnf(transform=True)
    require('H == T * C and abs(int(T.det())) == 1', H == T * C and abs(int(T.det())) == 1)
    ans = []
    for i in range(H.nrows()):
        if not any((H[i, j] for j in range(H.ncols()))):
            ans.append([int(T[i, j]) for j in range(T.ncols())])
    require('len(ans) == nvars - C.rank()', len(ans) == nvars - C.rank())
    return ans

def contact_lattice(source, a, b, n, d, normalized):
    m = 2 * n - 2
    if normalized:
        yy, ff, counts = normalize(source, a, b, m)
    else:
        yy, ff, _ = native(source, a, b, m)
        ff = list(map(F, ff))
    N = 2 * (d + 1)
    rows = []
    for k in range(m):
        row = [ff[k - j] if 0 <= k - j < m else F(0) for j in range(d + 1)]
        row += [F(-int(k == j)) for j in range(d + 1)]
        den = math.lcm(*(v.denominator for v in row))
        rows.append([int(den * v) for v in row])
    basis = saturated_kernel(rows, N)
    weights = [source * 2 ** i for i in range(d + 1)] + [2 ** i for i in range(d + 1)]
    B = fmpz_mat([[v * w for v, w in zip(row, weights)] for row in basis])
    reduced = B.lll()
    pairs = []
    for i in range(reduced.nrows()):
        row = [int(reduced[i, j]) // weights[j] for j in range(N)]
        require('all((row[j] * weights[j] == reduced[i, j] for j in range(N)))', all((row[j] * weights[j] == reduced[i, j] for j in range(N))))
        require('all((sum((x * y for x, y in zip(row, c))) == 0 for c in rows))', all((sum((x * y for x, y in zip(row, c))) == 0 for c in rows)))
        pairs.append(row)
    trials = list(pairs)
    for i in range(len(pairs)):
        for j in range(i):
            for sign in [-1, 1]:
                trials.append([x + sign * y for x, y in zip(pairs[i], pairs[j])])
    useful = []
    for row in trials:
        A = Poly(row[:d + 1])
        P = Poly(row[d + 1:])
        r = price(A, P, source, m)
        if r:
            r['polynomial_excess'] = math.log2(sum((abs(v) * w for v, w in zip(row, weights)))) - m
            r['polynomials'] = [row[:d + 1], row[d + 1:]]
            useful.append(r)
    best = min(useful, key=lambda r: r['excess']) if useful else None
    retained = [r for r in useful if int(r['original_pair'][0]) and 2 * r['K'] >= m]
    informative = min(retained, key=lambda r: r['excess']) if retained else None
    values = []
    for row in basis:
        value = source * sum((v * 2 ** i for i, v in enumerate(row[:d + 1])))
        value += sum((v * 2 ** i for i, v in enumerate(row[d + 1:])))
        require('value % (1 << m) == 0', value % (1 << m) == 0)
        values.append(value)
    image = math.gcd(*values)
    return dict(source=source, map=[a, b], n=n, precision=m, d=d, normalized=normalized, lattice_rank=len(basis), zero_reduced_rows=sum((price(Poly(row[:d + 1]), Poly(row[d + 1:]), source, m) is None for row in pairs)), image=str(image), image_quotient=str(image // (1 << m)), best=best, best_nonconstant_half_precision=informative)
