"""Exact arithmetic for nonlinear coefficient modules and their Padé flags.

Every lattice transform is integral and checked. Valuations and comparisons
use integers or fractions; logarithms are display quantities only.
"""

import importlib.util
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt, lcm, log2
from pathlib import Path

from flint import fmpz_mat

EXACT = Path(__file__).resolve().parents[3] / 'evidence/util/exact.py'
SPEC = importlib.util.spec_from_file_location('complete_source_arithmetic', EXACT)
exact = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(exact)
need, source, compose = exact.need, exact.source, exact.compose
actual, control_charts, v2 = exact.actual, exact.control_charts, exact.v2


def vp(x, p):
    x = F(x)
    if not x:
        return 10**9
    a, b, order = abs(x.numerator), x.denominator, 0
    while a % p == 0:
        a //= p
        order += 1
    while b % p == 0:
        b //= p
        order -= 1
    return order


def v(p, x):
    return vp(x, p)


def identity(n):
    return fmpz_mat([[int(i == j) for j in range(n)] for i in range(n)])


def congruence(B, coeff, p, exponent):
    """Whole kernel of one prime-power linear congruence on a row lattice."""
    if exponent <= 0:
        return B
    rank = B.nrows()
    modulus = p**exponent
    images = [
        sum(int(B[i, j]) * coeff[j] for j in range(B.ncols())) % modulus
        for i in range(rank)
    ]
    pivot = min(range(rank), key=lambda i: vp(images[i], p))
    order = vp(images[pivot], p)
    if order >= exponent:
        return B
    multiplier = p ** (exponent - order)
    inverse = pow(images[pivot] // p**order, -1, multiplier)
    U = identity(rank)
    for i in range(rank):
        if i != pivot:
            U[i, pivot] = -((images[i] // p**order * inverse) % multiplier)
    U[pivot, pivot] = multiplier
    need(abs(int(U.det())) == multiplier, 'exact congruence index')
    result = (U * B).hnf()
    need(
        all(
            sum(int(result[i, j]) * coeff[j] for j in range(B.ncols())) % modulus == 0
            for i in range(rank)
        ),
        'whole congruence kernel membership',
    )
    return result


def congruence_lattice(B, coeff, bits):
    return congruence(B, coeff, 2, bits)


def congruence_mod(B, coeff, modulus):
    for prime in (3, 5):
        exponent = vp(modulus, prime)
        if prime**exponent == modulus:
            return congruence(B, coeff, prime, exponent)
    raise ValueError('only ternary and quinary prime-power moduli are used')


def reduce(d, basis):
    weights = d['w']
    denominator = lcm(*(x.denominator for x in weights))
    wi = [int(x * denominator) for x in weights]
    original = fmpz_mat([[row[j] * wi[j] for j in range(len(wi))] for row in basis])
    reduced, transform = original.lll(transform=True)
    need(
        transform * original == reduced and abs(int(transform.det())) == 1,
        'LLL returned a unimodular change of the entire row lattice',
    )
    need(
        all(
            int(reduced[i, j]) % wi[j] == 0
            for i in range(reduced.nrows())
            for j in range(len(wi))
        ),
        'weighted coordinates divide exactly',
    )
    return [
        [int(reduced[i, j]) // wi[j] for j in range(len(wi))]
        for i in range(reduced.nrows())
    ]


def weight(d, a):
    return sum((abs(x) * y for x, y in zip(a, d['w'])), F())


def lg(x):
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)


def nearest(x):
    x = F(x) + F(1, 2)
    return x.numerator // x.denominator


@lru_cache(maxsize=None)
def data(r):
    m, n = (3 * r, 2 * r)
    L = m + n + 1
    E = m * (m + 1) // 2 + m * n + 18 * L
    c = []
    bb = 0
    for i in range(L + n + 3):
        bb += isqrt(i)
        c.append(i * (i - 1) // 2 + bb)
    h = [j * (m + n - j) for j in range(n + 1)]
    B = fmpz_mat([[int(i == j) for j in range(n + 1)] for i in range(n + 1)])
    obligations = []
    for k in range(m + 1, L):
        vals = [m * j + c[k - j] for j in range(n + 1)]
        v = min(vals)
        bits = E - 18 * k - v
        if bits <= 0:
            continue
        mod = 2**bits
        row = [
            0
            if vals[j] - v >= bits
            else 2 ** (vals[j] - v) * pow(3, -h[j] - c[k - j], mod) % mod
            for j in range(n + 1)
        ]
        image = [
            sum((int(B[i, j]) * row[j] for j in range(n + 1))) % mod
            for i in range(n + 1)
        ]
        orders = [v2(x) if x else bits for x in image]
        p = min(range(n + 1), key=lambda i: orders[i])
        vv = orders[p]
        if vv < bits:
            mult = 2 ** (bits - vv)
            inv = pow(image[p] // 2**vv, -1, mult)
            U = fmpz_mat([[int(i == j) for j in range(n + 1)] for i in range(n + 1)])
            for i in range(n + 1):
                if i != p:
                    U[i, p] = -(image[i] // 2**vv * inv % mult)
            U[p, p] = mult
            B = (U * B).hnf()
        obligations.append((k, bits, row))
    for k, bits, row in obligations:
        need(
            all(
                (
                    sum((int(B[i, j]) * row[j] for j in range(n + 1))) % 2**bits == 0
                    for i in range(n + 1)
                )
            ),
            'every binary HNF row satisfies every congruence',
        )
    need(int(B[0, 0]) == 1, 'proved unit head')
    beta = [
        max(
            0,
            E
            - 18 * (m + n - j + 1)
            - m * j
            - (n - j) * (c[m - j + 1] - c[m - j])
            - c[m - j + 1],
        )
        for j in range(1, n + 1)
    ]
    need(
        all((int(B[j, j]) == 2 ** beta[j - 1] for j in range(1, n + 1))),
        'full exact binary flag',
    )
    rows = [[int(B[i, j]) for j in range(n + 1)] for i in range(n + 1)]
    for i in range(n, -1, -1):
        for j in range(i + 1, n + 1):
            q = nearest(F(rows[i][j], rows[j][j]))
            if q:
                rows[i] = [x - q * y for x, y in zip(rows[i], rows[j])]
            need(2 * abs(rows[i][j]) <= rows[j][j], 'exact triangular size reduction')
    w = [F(2 ** ((m + 18) * j), 3 ** (h[j] + 17 * j)) for j in range(n + 1)]
    W = [sum((abs(a) * b for a, b in zip(v, w)), F()) for v in rows]
    R = 2 ** beta[-1] * w[-1]
    R0 = max(F(1), R)
    need(W[0] <= 1 + F(n, 2) * R0, 'head-one bound')
    need(all((x <= (1 + F(n - 1, 2)) * R0 for x in W[1:])), 'bounded whole basis')
    H = max((h[j] + c[m - j] + 17 * m for j in range(n + 1)))
    HQ = n * (m + 17) - 16
    G = H - HQ
    ps = [F()]
    s = F()
    for i in range(m + 1):
        s += F(2 ** (c[i] + 18 * i), 3 ** (c[i] + 17 * i))
        ps.append(s)
    Pcols = [w[j] * ps[m - j + 1] for j in range(n + 1)]
    ell = [int(3**H * x) for x in Pcols]
    Acols = [int(3 ** (H + 16) * x) for x in w]
    need(all((3**H * x == y for x, y in zip(Pcols, ell))), 'full P denominator')
    ev = [sum((a * b for a, b in zip(row, ell))) for row in rows]
    need(any((x % 3 for x in ev[1:])), 'one bounded basis vector has a ternary unit')
    return dict(
        r=r,
        m=m,
        n=n,
        L=L,
        E=E,
        c=c,
        h=h,
        H=H,
        G=G,
        rows=rows,
        w=w,
        W=W,
        R=R,
        ell=ell,
        Acols=Acols,
        ev=ev,
        obligations=obligations,
    )


def tails(d, S):
    m, n, c, h = [d[x] for x in ('m', 'n', 'c', 'h')]
    f = d.get('f', [F(2, 3) ** ci for ci in c])
    return [
        [F(2 ** (m * j), 3 ** h[j]) * f[m + s - j] for j in range(n + 1)]
        for s in range(1, S + 1)
    ]


def kernel(d, S):
    rows, n = (d['rows'], d['n'])
    funcs = []
    for t in tails(d, S):
        values = [sum((x * y for x, y in zip(b, t)), F()) for b in rows]
        den = 1
        for x in values:
            den = den * x.denominator // gcd(den, x.denominator)
        funcs.append([int(x * den) for x in values])
    mat = fmpz_mat([[funcs[s][i] for s in range(S)] for i in range(n + 1)])
    hm, trans = mat.hnf(transform=True)
    need(trans * mat == hm and abs(trans.det()) == 1, 'exact arithmetic obligation')
    ids = [i for i in range(n + 1) if all((hm[i, s] == 0 for s in range(S)))]
    need(len(ids) == n + 1 - S, 'exact arithmetic obligation')
    basis = [
        [
            sum((int(trans[i, l]) * rows[l][j] for l in range(n + 1)))
            for j in range(n + 1)
        ]
        for i in ids
    ]
    for b in basis:
        need(
            all((sum((x * y for x, y in zip(b, t)), F()) == 0 for t in tails(d, S))),
            'exact arithmetic obligation',
        )
    return basis


def maximize(m, n, c, h, ks):
    dp = {-1: 0}
    for k in ks:
        nxt = {}
        for j in range(n + 1):
            best = max((val for p, val in dp.items() if p < j), default=None)
            if best is not None:
                nxt[j] = best + h[j] + c[k - j]
        dp = nxt
    return max(dp.values()) if dp else 0


def cofactor(d, S, t):
    m, n, c, h, E, H = [d[k] for k in ('m', 'n', 'c', 'h', 'E', 'H')]
    i = t - S
    J = list(range(i, t + 1))
    need(0 <= i <= t <= n, 'exact arithmetic obligation')
    rows = []
    rowexp = []
    for s in range(1, S + 1):
        exp = max((h[j] + c[m + s - j] for j in J))
        rowexp.append(exp)
        rows.append(
            [2 ** (m * j + c[m + s - j]) * 3 ** (exp - h[j] - c[m + s - j]) for j in J]
        )
    a0 = [
        (-1) ** l
        * int(
            fmpz_mat([[row[k] for k in range(S + 1) if k != l] for row in rows]).det()
        )
        if S
        else 1
        for l in range(S + 1)
    ]
    content = gcd(*a0)
    a0 = [x // content for x in a0]
    a = [0] * (n + 1)
    for j, x in zip(J, a0):
        a[j] = x
    DD = []
    for omit in range(S + 1):
        cols = [j for l, j in enumerate(J) if l != omit]
        DD.append(sum((h[j] + c[m + s - j] for s, j in enumerate(cols[::-1], start=1))))
    need(
        all((v(3, a[i + l]) == max(DD) - DD[l] for l in range(S + 1))),
        'exact arithmetic obligation',
    )
    Hcols = [h[j] + c[m - j] + 17 * m for j in range(n + 1)]
    ell = sum((x * y for x, y in zip(a, d['ell'])))
    termcost = [H + max(DD) - DD[l] - Hcols[i + l] for l in range(S + 1)]
    need(
        all((termcost[l] > termcost[l + 1] for l in range(S))),
        'exact arithmetic obligation',
    )
    need(v(3, ell) == termcost[-1], 'exact arithmetic obligation')
    deficit = 0
    for s in range(1, n + 1):
        tail = sum(
            (
                a[j] * F(2 ** (m * j + c[m + s - j]), 3 ** (h[j] + c[m + s - j]))
                for j in J
            ),
            F(),
        )
        if s <= S:
            need(tail == 0, 'exact arithmetic obligation')
        elif tail:
            vv = v(2, tail.numerator) - v(2, tail.denominator)
            deficit = max(deficit, E - 18 * (m + s) - vv)
    a = [x * 2 ** max(0, deficit) for x in a]
    W = sum((abs(x) * y for x, y in zip(a, d['w'])), F())
    ell = sum((x * y for x, y in zip(a, d['ell'])))
    need(ell % 3, 'exact arithmetic obligation')
    for k, bits, row in d['obligations']:
        need(
            sum((x * y for x, y in zip(a, row))) % 2**bits == 0,
            'exact arithmetic obligation',
        )
    return dict(
        r=d['r'],
        S=S,
        t=t,
        Hmax=Hcols[t],
        ternary_order=v(3, ell),
        logW=lg(W),
        threshold=E - log2(3) * (H + 16),
        binary_multiplier=max(0, deficit),
        coeffs=[str(x) for x in a],
    )


def lattice_e(d, e):
    rows, ev, n = (d['rows'], d['ev'], d['n'])
    if e == 0:
        return [r[:] for r in rows]
    M = 3**e
    p = next((i for i in range(n + 1) if ev[i] % 3))
    inv = pow(ev[p], -1, M)
    X = []
    for i in range(n + 1):
        x = [0] * (n + 1)
        if i == p:
            x[p] = M
        else:
            x[i] = 1
            x[p] = -(ev[i] * inv % M)
        X.append(x)
    return [
        [sum((X[i][k] * rows[k][j] for k in range(n + 1))) for j in range(n + 1)]
        for i in range(n + 1)
    ]


def twin(N, u0=7):
    ds = [16 + i + isqrt(i) for i in range(N + 1)]
    banks = [u0]
    rows = []
    c = []
    bb = 0
    for i in range(N):
        D = ds[i]
        k = ds[i + 1] + 1
        u = banks[-1]
        mod = 2 ** (k + 1)
        A = (2**k - 3**D * u) % mod
        need(0 < A < mod and A % 2, 'exact arithmetic obligation')
        if A % 3 == 0:
            A += mod
        need(0 < A < 2 ** (k + 2) and gcd(A, 6) == 1, 'exact arithmetic obligation')
        v = (3**D * u + A) // 2**k
        need(
            2**k * v == 3**D * u + A and v > 0 and v % 2, 'exact arithmetic obligation'
        )
        banks.append(v)
        rows.append((D, A, k))
        bb += isqrt(i)
        c.append(i * (i - 1) // 2 + bb)
    P = K = C = 0
    z = F(2**18, 3**17)
    partial = F()
    for i, (D, A, k) in enumerate(rows):
        term = F(3**16 * A * 2**K, 3 ** (P + D))
        need(term == A * F(2, 3) ** c[i] * z**i, 'exact arithmetic obligation')
        need(vp(A, 2) == vp(A, 3) == 0, 'exact arithmetic obligation')
        partial += term
        C = 3**D * C + A * 2**K
        P += D
        K += k
        need(3**P * u0 + C == 2**K * banks[i + 1], 'exact arithmetic obligation')
        need(A < 2 ** (21 + 2 * i), 'exact arithmetic obligation')
        need(partial < F(2**21, 1 - 4 * z) < 3**16, 'exact arithmetic obligation')
    return (rows, banks, c)
