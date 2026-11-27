"""Exact finite tests for coupled theta specializations.

Exploratory tests, not a value theorem. Every asserted finite check raises
on failure. Single threaded; invoke under the maintained memory wrapper.
"""
from fractions import Fraction as F
from math import gcd, lcm, log2, isqrt
import json
import sys
q = F(2, 3)
X = q ** 3
Y = 4 * q * q

def v2(n):
    n = int(n)
    if not n:
        raise ValueError('Exact arithmetic obligation failed: n')
    return (abs(n) & -abs(n)).bit_length() - 1

def value_mod(prec):
    mod = 1 << prec
    value = 0
    n = 0
    while 3 * n * n + 4 * n < prec:
        for t in (4 ** n * q ** (3 * n * n + 2 * n), 2 * 4 ** n * q ** (3 * n * n + 5 * n + 2)):
            value = (value + t.numerator * pow(t.denominator, -1, mod)) % mod
        n += 1
    return value

def primitive(a, b):
    den = lcm(a.denominator, b.denominator)
    aa, bb = (int(a * den), int(b * den))
    gg = gcd(aa, bb)
    if not gg:
        raise ValueError('Exact arithmetic obligation failed: gg')
    aa //= gg
    bb //= gg
    if aa < 0:
        aa, bb = (-aa, -bb)
    return (aa, bb, den, gg)

def gaussian(m, base):
    row = [F(1)]
    for j in range(1, m + 1):
        row.append(row[-1] * (1 - base ** (m - j + 1)) / (1 - base ** j))
    return row

def exact_simultaneous(r, m):
    if not (r >= m >= 2 and m % 2 == 0):
        raise ValueError('Exact arithmetic obligation failed: r >= m >= 2 and m % 2 == 0')
    gs = gaussian(m, X)
    ac = [(-1) ** j * X ** ((2 * r + 1) * j - j * (j - 1) // 2) * gs[j] for j in range(m + 1)]
    bs = []
    for phase in (0, 1):

        def coeff(n):
            return sum((ac[j] * X ** ((n - j) ** 2 + phase * (n - j)) for j in range(min(m, n) + 1)))
        for n in range(r + 1, r + m // 2 + 1):
            if not coeff(n) == 0:
                raise ValueError('Exact arithmetic obligation failed: coeff(n) == 0')
        bs.append(sum((coeff(n) * Y ** n for n in range(r + 1))))
    a = sum((c * Y ** j for j, c in enumerate(ac)))
    b = bs[0] + 2 * q * q * bs[1]
    L = 3 * r * r + 3 * m * (m + 1) // 2 + 5 * r + 2
    T = 3 * (r * r + r * m - m * m // 4 + 2 * r + m // 2 + 1) + 4 * (r + m // 2 + 1)
    if not (a * 3 ** L).denominator == (b * 3 ** L).denominator == 1:
        raise ValueError('Exact arithmetic obligation failed: (a * 3 ** L).denominator == (b * 3 ** L).denominator == 1')
    if not (b * 3 ** (L - 1)).denominator != 1:
        raise ValueError('Exact arithmetic obligation failed: (b * 3 ** (L - 1)).denominator != 1')
    aa, bb, den, gg = primitive(a, b)
    if not (gg % 2 == 1 and aa % 2 == 1):
        raise ValueError('Exact arithmetic obligation failed: gg % 2 == 1 and aa % 2 == 1')
    mod = 1 << T + 32
    residue = (aa * value_mod(T + 32) - bb) % mod
    if not (residue and v2(residue) == T):
        raise ValueError('Exact arithmetic obligation failed: residue and v2(residue) == T')
    if not (aa > 0 and bb > 0):
        raise ValueError('Exact arithmetic obligation failed: aa > 0 and bb > 0')
    cyclo = []
    for d in range(2, m + 1):
        k, rem = divmod(m, d)
        missing = sum((m // d - j // d - (m - j) // d == 0 for j in range(m + 1)))
        if not missing == (k + 1) * (rem + 1):
            raise ValueError('Exact arithmetic obligation failed: missing == (k + 1) * (rem + 1)')
        if missing <= 4:
            cyclo.append((d, missing))
    return dict(r=r, m=m, degree=L, contact=T, gcd_bits=log2(gg), cost=log2(max(abs(aa), abs(bb))), ratio=T / log2(max(aa, bb)), positive_pair=True, cyclotomic_at_most_four_exceptions=cyclo)
ZERO = (F(0),) * 4
ONE = (F(1), F(0), F(0), F(0))
XI = (F(0), F(1), F(0), F(0))

def add(a, b):
    return tuple((x + y for x, y in zip(a, b)))

def scale(a, s):
    return tuple((x * s for x in a))

def mul(a, b):
    c = [F(0)] * 7
    for i in range(4):
        for j in range(4):
            c[i + j] += a[i] * b[j]
    for i in range(6, 3, -1):
        c[i - 4] += q * c[i]
    return tuple(c[:4])

def power(a, n):
    z = ONE
    while n:
        if n & 1:
            z = mul(z, a)
        a = mul(a, a)
        n //= 2
    return z

def tau(a):
    return tuple((x * (-1) ** i for i, x in enumerate(a)))

def field_gaussian(m, base):
    row = [ONE]
    for n in range(1, m + 1):
        row = [add(row[j] if j < len(row) else ZERO, mul(power(base, n - j), row[j - 1]) if j else ZERO) for j in range(n + 1)]
    return row

def conjugate_forms(r, m):
    z, w = (power(XI, 3), scale(ONE, 2 * q))
    gs = field_gaussian(m, power(z, 2))
    ac = [scale(mul(power(z, (2 * r + 1) * j), gs[j]), (-1) ** j) for j in range(m + 1)]
    a, b = (ZERO, ZERO)
    for j in range(m + 1):
        a = add(a, mul(ac[j], power(w, j)))
    for n in range(r + 1):
        cn = ZERO
        for j in range(min(m, n) + 1):
            cn = add(cn, mul(ac[j], power(z, (n - j) ** 2)))
        b = add(b, mul(cn, power(w, n)))
    ar = mul(a, tau(a))
    br = scale(add(mul(mul(add(ONE, XI), tau(a)), b), mul(mul(add(ONE, scale(XI, -1)), a), tau(b))), F(1, 2))
    if not ar[1] == ar[3] == br[1] == br[3] == 0:
        raise ValueError('Exact arithmetic obligation failed: ar[1] == ar[3] == br[1] == br[3] == 0')
    T4 = 3 * ((r + 1) ** 2 + (2 * r + 1) * m) + 8 * (r + m + 1)
    prec = T4 + 256
    eta, mod = (value_mod(prec), 1 << prec)
    rows = []
    for coordinate in (0, 2):
        if ar[coordinate] == br[coordinate] == 0:
            continue
        aa, bb, den, gg = primitive(ar[coordinate], br[coordinate])
        residue = (aa * eta - bb) % mod
        if not residue:
            raise ValueError('Exact arithmetic obligation failed: residue')
        nu = v2(residue)
        cost = log2(max(abs(aa), abs(bb)))
        rows.append(dict(coordinate=coordinate, contact=nu, cost=cost, ratio=nu / cost, positive_pair=aa * bb > 0))
    return dict(r=r, m=m, gaussian_contact=T4 / 4, projected_rows=rows)

def product_identity(N):
    for n in range(N + 1):
        direct = {}
        for j in range(2 * n + 1):
            e = j * j + (2 * n - j) ** 2
            direct[e] = direct.get(e, 0) + (-1) ** j
        paired = {2 * n * n: (-1) ** n}
        for k in range(1, n + 1):
            e = 2 * n * n + 2 * k * k
            paired[e] = paired.get(e, 0) + 2 * (-1) ** (n + k)
        if not {e: c for e, c in direct.items() if c} == {e: c for e, c in paired.items() if c}:
            raise ValueError('Exact arithmetic obligation failed: {e: c for e, c in direct.items() if c} == {e: c for e, c in paired.items() if c}')
    return dict(product_coefficients_checked=N + 1)

def formal_h1(N):
    S, G, rows = (0, 0, [])
    for j in range(N):
        d = j + 4
        Sn = S + d
        Gn = (3 ** Sn).bit_length() - 1 - Sn
        g = Gn - G
        if not 1 <= g <= d:
            raise ValueError('Exact arithmetic obligation failed: 1 <= g <= d')
        deposit = 2 ** G * (2 ** g - 1) * q ** Sn
        if not F(1, 4) <= deposit < 1:
            raise ValueError('Exact arithmetic obligation failed: F(1, 4) <= deposit < 1')
        if not 3 * (d + 1) - 2 * g >= d + 3:
            raise ValueError('Exact arithmetic obligation failed: 3 * (d + 1) - 2 * g >= d + 3')
        rows.append((d, g))
        S, G = (Sn, Gn)
    return dict(h1_blocks_checked=N, first_runs=rows[:8], final_run=rows[-1], every_deposit_at_least_one_quarter=True)

def product_pade(total):
    """Measure Padé for the rational-phase product U(Y)V(Y).

    This product is not the original bank. Its quality alone cannot close
    the trace problem; the test assesses whether it is a promising input.
    """
    from flint import fmpz_mat
    c = [sum((X ** (k * k + (n - k) ** 2 + (n - k)) for k in range(n + 1))) for n in range(total + 1)]
    prec = 12 * (total + 4) ** 2
    mod = 1 << prec
    uv = []
    for phase in (0, 1):
        value, n = (0, 0)
        while 3 * n * n + (4 + 3 * phase) * n < prec:
            term = X ** (n * n + phase * n) * Y ** n
            value = (value + term.numerator * pow(term.denominator, -1, mod)) % mod
            n += 1
        uv.append(value)
    eta = uv[0] * uv[1] % mod
    best = None
    for na in range(0, total // 2 + 1, 2):
        nb = total - na
        if na:
            rows = []
            for n in range(nb + 1, total + 1):
                row = [c[n - j] for j in range(na + 1)]
                den = lcm(*(t.denominator for t in row))
                rows.append([int(t * den) for t in row])
            ns, nullity = fmpz_mat(rows).nullspace()
            if not nullity == 1:
                raise ValueError('Exact arithmetic obligation failed: nullity == 1')
            ac = [F(int(ns[j, 0])) for j in range(na + 1)]
        else:
            ac = [F(1)]
        bc = [sum((ac[j] * c[n - j] for j in range(min(na, n) + 1))) for n in range(nb + 1)]
        a = sum((t * Y ** j for j, t in enumerate(ac)))
        b = sum((t * Y ** j for j, t in enumerate(bc)))
        aa, bb, den, gg = primitive(a, b)
        residual = (aa * eta - bb) % mod
        if not residual:
            raise ValueError('Exact arithmetic obligation failed: residual')
        nu = v2(residual)
        cost = log2(max(abs(aa), abs(bb)))
        row = dict(total=total, denominator_degree=na, numerator_degree=nb, contact=nu, cost=cost, ratio=nu / cost, positive_pair=aa * bb > 0)
        if best is None or row['ratio'] > best['ratio']:
            best = row
    return best

def aw_product(prec):
    """Independent finite specialization test of Andrews-Warnaar 1.1.

    Q=X^2, a=-XY, b=-X^2Y. Every denominator is a dyadic unit.
    """
    mod = 1 << prec
    xm = pow(2, 3, mod) * pow(27, -1, mod) % mod
    ym = 16 * pow(9, -1, mod) % mod
    base = xm * xm % mod
    a = -xm * ym % mod
    b = -xm * xm * ym % mod

    def poch(t, n):
        ans = 1
        for _ in range(n):
            ans = ans * (1 - t) % mod
            t = t * base % mod
        return ans
    count = (prec + 5) // 6 + 2
    pref = poch(base, count) * poch(a, count) * poch(b, count) % mod
    series = 0
    for n in range(count):
        top = 1 if n == 0 else poch(a * b * pow(base, n - 1, mod) % mod, n)
        bot = poch(base, n) * poch(a, n) * poch(b, n) % mod
        if not bot % 2:
            raise ValueError('Exact arithmetic obligation failed: bot % 2')
        series = (series + top * pow(base, n, mod) * pow(bot, -1, mod)) % mod
    values = []
    for phase in (0, 1):
        ans = 0
        for n in range(isqrt(prec // 3) + 2):
            ans = (ans + pow(xm, n * n + phase * n, mod) * pow(ym, n, mod)) % mod
        values.append(ans)
    if not pref * series % mod == values[0] * values[1] % mod:
        raise ValueError('Exact arithmetic obligation failed: pref * series % mod == values[0] * values[1] % mod')
    return dict(andrews_warnaar_product_precision=prec, identity_holds=True)
