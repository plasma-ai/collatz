"""Reconstruct integral polynomial lifts and replay small determinant bounds."""

from fractions import Fraction
import itertools
import json
import math
import flint
from .common import require, log2int
from .degree import degree_drop

P = flint.fmpz_poly
Y = P([0, 1])


def determinant(A):
    A = [list(row) for row in A]
    n = len(A)
    old = P(1)
    sign = 1
    for k in range(n - 1):
        if not A[k][k]:
            pivot = next((i for i in range(k + 1, n) if A[i][k]), None)
            if pivot is None:
                return P()
            A[k], A[pivot] = (A[pivot], A[k])
            sign = -sign
        pivot = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                q, rem = divmod(pivot * A[i][j] - A[i][k] * A[k][j], old)
                require(not rem, 'Exact obligation: not rem')
                A[i][j] = q
            A[i][k] = P()
        old = pivot
    return sign * A[-1][-1]


def value(p, L, s=9):
    require(p.degree() <= L, 'Exact obligation: p.degree() <= L')
    return sum((int(x) * 8**j * s ** (L - j) for j, x in enumerate(p.coeffs())))


def coefficient_bound(data):
    L = max((a['L'] for a in data['pivots']))
    n = data['n']
    m = len(data['columns'])
    base = 2 if data.get('denominator', 9) == 9 else 4
    return (
        (m - n)
        * math.factorial(n)
        * max(map(abs, data['r']))
        * sum(
            (
                abs(b)
                * math.comb(a['L'] + a.get('minus_factor', 0), a.get('minus_factor', 0))
                * base ** (L - a['L'])
                for b, a in zip(data['bezout'], data['pivots'])
            )
        )
    )


def polynomial_lift(U, columns, record, r, s=9):
    n = len(U)
    pos = {k: j for j, k in enumerate(columns)}
    B = record['pivot']
    mat = [[Y ** U[i][pos[k]] for k in B] for i in range(n)]
    D = determinant(mat)
    v = record['v']
    f = Y**v * (Y + 1) ** record.get('minus_factor', 0)

    def divide(p):
        q, rem = divmod(p, f)
        require(not rem, 'Exact obligation: not rem')
        require(
            q.degree() <= record['L'], "Exact obligation: q.degree() <= record['L']"
        )
        return q

    D0 = divide(D)
    require(
        value(D0, record['L'], s) == record['scalar'],
        "Exact obligation: value(D0, record['L'], s) == record['scalar']",
    )
    R = [P() for k in columns]
    raw = []
    for free in columns:
        if free in B:
            continue
        circuit = [P() for k in columns]
        circuit[pos[free]] = D
        for j, k in enumerate(B):
            A = [list(row) for row in mat]
            for i in range(n):
                A[i][j] = Y ** U[i][pos[free]]
            circuit[pos[k]] = -determinant(A)
        require(
            all((sum((Y**e * p for e, p in zip(row, circuit)), P()) == 0 for row in U)),
            'Exact obligation: all((sum((Y ** e * p for e, p in zip(row, circuit)), P()) == 0 for row in U))',
        )
        raw.append(
            dict(
                free=free, coefficients=[[int(a) for a in p.coeffs()] for p in circuit]
            )
        )
        reduced = [divide(p) for p in circuit]
        R = [p + r[pos[free]] * q for p, q in zip(R, reduced)]
    require(
        all((sum((Y**e * p for e, p in zip(row, R)), P()) == 0 for row in U)),
        'Exact obligation: all((sum((Y ** e * p for e, p in zip(row, R)), P()) == 0 for row in U))',
    )
    require(
        [value(p, record['L'], s) for p in R] == [record['scalar'] * x for x in r],
        "Exact obligation: [value(p, record['L'], s) for p in R] == [record['scalar'] * x for x in r]",
    )
    return (R, raw)


def reconstruct(data):
    n = data['n']
    M = data['M']
    cols = data['columns']
    r = data['r']
    s = data.get('denominator', 9)
    bits = data['bits']
    C = [0]
    for bit in bits:
        C.append(C[-1] + bit)
    U = [
        [(i - k) * (i - k - 1) // 2 + C[M + i - k] - C[M] for k in cols]
        for i in range(1, n + 1)
    ]
    L = max((a['L'] for a in data['pivots']))
    ell = 1 - Y if s == 9 else 1 - 3 * Y
    require(
        s * Fraction(int(ell[0])) + 8 * Fraction(int(ell[1])) == 1,
        'Exact obligation: s * Fraction(int(ell[0])) + 8 * Fraction(int(ell[1])) == 1',
    )
    S = [P() for k in cols]
    raw = []
    for b, record in zip(data['bezout'], data['pivots']):
        R, minor = polynomial_lift(U, cols, record, r, s)
        factor = b * ell ** (L - record['L'])
        S = [p + factor * q for p, q in zip(S, R)]
        raw.append(dict(pivot=record['pivot'], minors=minor))
    require(
        all((sum((Y**e * p for e, p in zip(row, S)), P()) == 0 for row in U)),
        'Exact obligation: all((sum((Y ** e * p for e, p in zip(row, S)), P()) == 0 for row in U))',
    )
    require(
        [value(p, L, s) for p in S] == data['image'],
        "Exact obligation: [value(p, L, s) for p in S] == data['image']",
    )
    require(
        data['image'][n] % 2 and max((p.degree() for p in S)) <= L,
        "Exact obligation: data['image'][n] % 2 and max((p.degree() for p in S)) <= L",
    )
    out = dict(
        word=data['word'],
        n=n,
        denominator=s,
        declared_degree=L,
        actual_degree=max((p.degree() for p in S)),
        coefficient_height=max((abs(int(a)) for p in S for a in p.coeffs())),
        image_bits=log2int(max(map(abs, data['image']))),
        raw_pivots=raw,
        R=[[int(a) for a in p.coeffs()] for p in S],
    )
    require(
        out['coefficient_height'] <= coefficient_bound(data),
        "Exact obligation: out['coefficient_height'] <= coefficient_bound(data)",
    )
    print(
        json.dumps(
            {
                k: out[k]
                for k in [
                    'word',
                    'n',
                    'denominator',
                    'declared_degree',
                    'actual_degree',
                    'image_bits',
                ]
            }
            | {'coefficient_height_bits': log2int(out['coefficient_height'])}
        ),
        flush=True,
    )
    return out


def small_degrees():
    count = 0
    strict = 0
    n = 3
    M = 54
    for bits in itertools.product([0, 1], repeat=3 * n - 1):
        full = [0] * (M + 3 * n)
        full[M + 1 - 2 * n : M + n] = bits
        C = [0]
        for b in full:
            C.append(C[-1] + b)
        c = 2 + int((full[M - 2], full[M - 1]) == (1, 0))
        cols = list(range(c, 2 * n + 1))
        U = [
            [(i - k) * (i - k - 1) // 2 + C[M + i - k] - C[M] for k in cols]
            for i in range(1, n + 1)
        ]
        cert = degree_drop(U)
        actual = max(
            (
                determinant([[Y ** row[j] for j in J] for row in U]).degree()
                for J in itertools.combinations(range(len(cols)), n)
            )
        )
        require(
            actual <= cert['W'] - cert['drop'],
            "Exact obligation: actual <= cert['W'] - cert['drop']",
        )
        strict += actual < cert['W']
        count += 1
    print(
        json.dumps(
            dict(
                check='all_n3_degree_bounds', windows=count, strict_degree_drops=strict
            )
        ),
        flush=True,
    )
