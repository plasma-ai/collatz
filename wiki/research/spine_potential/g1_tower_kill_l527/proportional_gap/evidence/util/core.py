"""Exact affine reset pencils, primitive contents, and compatible bank residues."""

from __future__ import annotations
from math import gcd, lcm
from flint import fmpq, fmpq_mat, fmpz


def tape(d0, count):
    d = [d0 + i for i in range(count + 1)]
    g = [-(-3 * d[i + 1] // 10) for i in range(count)]
    return (d, g)


def sequence(a, eta, d0, count):
    """Return lists A,B with y_m(M) = A_m M + B_m (rationals), m=0..count."""
    d, g = tape(d0, count)
    q = fmpq(a, 2)
    A, B = ([fmpq(2**d0)], [fmpq(0)])
    for m in range(count):
        f = q ** d[m] / 2 ** g[m]
        A.append(A[-1] * f)
        B.append(B[-1] * f + fmpq(eta * (2 ** g[m] - 1), 2 ** g[m]))
    return (A, B)


def bank_series(a, eta, d0, prec):
    """Compatible original bank M mod 2^prec from the dyadic series."""
    mod = 1 << prec + d0 + 64
    d, g = tape(d0, 4000)
    S, G, val = (0, 0, 0)
    i = 0
    while True:
        S1 = S + d[i]
        if G + S1 - d0 > prec + 8:
            break
        term = (2 ** g[i] - 1) * pow(2, G + S1, mod) * pow(a, -S1, mod)
        val = (val - eta * term) % mod
        G += g[i]
        S = S1
        i += 1
    if not val % (1 << d0) == 0:
        raise ValueError('Exact evidence obligation failed: val % (1 << d0) == 0')
    return (val >> d0) % (1 << prec)


def check_bank(a, eta, d0, prec, runs):
    M = bank(a, eta, d0, prec)
    d, g = tape(d0, runs)
    m = M
    ok = True
    used = 0
    for i in range(runs):
        num = pow(a, d[i]) * m + eta * (2 ** g[i] - 1)
        sh = g[i] + d[i + 1]
        used += sh
        if used >= prec - 40:
            break
        num %= 1 << prec - used + sh
        if num % (1 << sh) != 0:
            ok = False
            break
        m = num >> sh
        if m % 2 == 0:
            ok = False
            break
    return (ok, i)


def det_poly(rows, cols, a, eta, d0):
    """Integer primitive polynomial of det(y_(r+c)(M)) for row offsets rows, col offsets cols."""
    top = max(rows) + max(cols)
    A, B = sequence(a, eta, d0, top)
    am = fmpq_mat([[A[r + c] for c in cols] for r in rows])
    bm = fmpq_mat([[B[r + c] for c in cols] for r in rows])
    D = am.det()
    if D == 0:
        raise ValueError('leading coefficient zero')
    poly = (-am.solve(bm)).charpoly() * D
    den = lcm(*(int(c.denominator) for c in poly))
    co = [int(c * den) for c in poly]
    content = gcd(*co)
    prim = [c // content for c in co]
    return (prim, content, den)


def evalmod(prim, x, mod):
    v = 0
    for c in reversed(prim):
        v = (v * x + c) % mod
    return v


def measure(rows, cols, a=3, eta=1, d0=10):
    prim, content, den = det_poly(rows, cols, a, eta, d0)
    H = sum((abs(c) for c in prim)).bit_length()
    prec = 64
    while True:
        M = bank(a, eta, d0, prec)
        val = evalmod(prim, M, 1 << prec)
        if val != 0:
            V = vp(val, 2)
            if V < prec - 8:
                break
        prec *= 2
        if prec > 1 << 22:
            V = None
            break
    c3 = vp(content, a)
    c2 = vp(content, 2)
    odd = content >> c2
    rest = odd // a**c3
    return dict(
        n=len(rows),
        V=V,
        H=H,
        deg=len(prim) - 1,
        c2=c2,
        c3=c3,
        restbits=rest.bit_length(),
        denbits=den.bit_length(),
    )


def bank(a, eta, d0, precision):
    R, S = (0, 0)
    C = fmpz(0)
    i = 0
    while R + d0 + i - d0 < precision:
        d = d0 + i
        g = (3 * (d + 1) + 9) // 10
        C = fmpz(a) ** d * C + eta * ((fmpz(1) << g) - 1) * (fmpz(1) << R + d)
        R += d + g
        S += d
        i += 1
    if not C % (1 << d0) == 0:
        raise ValueError('Exact evidence obligation failed: C % (1 << d0) == 0')
    modulus = fmpz(1) << precision
    denominator = fmpz(a) ** S
    result = -(C >> d0) * pow(denominator, -1, modulus) % modulus
    return int(result)


def vp(x, p):
    x = abs(int(x))
    if x == 0:
        return None
    low, high = (0, 1)
    while x % p**high == 0:
        low, high = (high, 2 * high)
    while high - low > 1:
        middle = (low + high) // 2
        if x % p**middle == 0:
            low = middle
        else:
            high = middle
    return low
