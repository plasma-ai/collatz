"""Standard-library verification of the paid linear-image witnesses.

No search, lattice package, cached success, or discovery imports are used.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd



def evaluate(a, z, mod=None):
    value = 0
    for c in reversed(a):
        value = value * z + c
        if mod:
            value %= mod
    return value


def val(n):
    require(n, 'n')
    return (abs(n) & -abs(n)).bit_length() - 1


def coefficients(label, n):
    f = [0] * (n + 1)
    if label in ('digit_bank_7', 'rational_7_5', 'quadratic'):
        if label == 'quadratic':
            a = 1
            for k in range(1, n + 1):
                require((a * a + a - 4) % 2**k == 0, '(a * a + a - 4) % 2 ** k == 0')
                if (a * a + a - 4) % 2 ** (k + 1):
                    a += 2**k
            require(
                (a * a + a - 4) % 2 ** (n + 1) == 0,
                '(a * a + a - 4) % 2 ** (n + 1) == 0',
            )
            c = 1
        else:
            a, c = (-7, 5 if label == 'rational_7_5' else 1)
        for i in range(n + 1):
            f[i] = a % 2
            a = 3 * (a - c * f[i]) // 2
        return f
    f[0] = 1
    S = G = 0
    if label in ('strict', 'critical_floor', 'critical_ceil'):
        d, j = (2, 0)
        while n >= S:
            if label == 'strict':
                g = 1
            else:
                d = j + 4
                g = (3**d).bit_length() - 1 - d + int(label == 'critical_ceil')
            S += d
            if n < S:
                break
            f[S] = 2**G * (2**g - 1)
            G += g
            if label == 'strict':
                d += 1 + j.bit_count() % 2
            j += 1
    elif label == 'rough_filler':
        s = 1
        while n >= S:
            h = 2 * s + s.bit_count() ** 2 % (s // 2 + 1)
            for d in [4 * s] + [1] * h:
                S += d
                if n >= S:
                    f[S] = 2**G
                G += 1
            s += 1
    else:
        d, g = {'plus_cycle': (1, 1), 'minus_cycle': (2, 1), 'five_cycle': (2, 3)}[
            label
        ]
        while S + d <= n:
            S += d
            f[S] = 2**G * (2**g - 1)
            G += g
    return f


def bezout(values):
    a, coeff = (0, [])
    for b in values:
        oldr, r = (a, b)
        olds, s, oldt, t = (1, 0, 0, 1)
        while r:
            q = oldr // r
            oldr, r = (r, oldr - q * r)
            olds, s = (s, olds - q * s)
            oldt, t = (t, oldt - q * t)
        a = oldr
        coeff = [olds * x for x in coeff] + [oldt]
        if a == 1:
            coeff += [0] * (len(values) - len(coeff))
            break
    require(
        sum((x * y for x, y in zip(coeff, values))) == a,
        'sum((x * y for x, y in zip(coeff, values))) == a',
    )
    return (a, coeff)


def floorlog(q):
    n, d = (q.numerator, q.denominator)
    h = n.bit_length() - d.bit_length()
    if n < d * 2**h if h >= 0 else n * 2 ** (-h) < d:
        h -= 1
    return h


def check(w):
    p, L, nu, k, J, D, b, h = [w[x] for x in ('p', 'L', 'nu', 'k', 'J', 'D', 'b', 'h')]
    require(
        D == J == 1 and p in (3, 5) and (L >= 2),
        'D == J == 1 and p in (3, 5) and (L >= 2)',
    )
    require(
        p ** (2 * L) <= 2**nu < p ** (2 * (L + 1)),
        'p ** (2 * L) <= 2 ** nu < p ** (2 * (L + 1))',
    )
    f = coefficients(w['label'], 2 * k + 8)
    mod = 2 ** (2 * k)
    r = evaluate(f, 2 * pow(p, -1, mod), mod)
    C = w['collision']
    require(0 < max(map(abs, C)) <= 2**k, '0 < max(map(abs, C)) <= 2 ** k')
    require(evaluate(C, r, mod) == 0, 'evaluate(C, r, mod) == 0')
    g = gcd(*C)
    require(g == w['collision_content'], "g == w['collision_content']")
    t = val(g)
    require(
        nu == 2 * k - t and nu >= k and (nu >= L + 1),
        'nu == 2 * k - t and nu >= k and (nu >= L + 1)',
    )
    primitive = [x // g for x in C]
    if primitive[1] < 0:
        primitive = [-x for x in primitive]
    require(
        gcd(*primitive) == 1 and all(x % 2 for x in primitive),
        'gcd(*primitive) == 1 and all((x % 2 for x in primitive))',
    )
    require(
        max(map(abs, primitive)) ** 2 <= 2**nu,
        'max(map(abs, primitive)) ** 2 <= 2 ** nu',
    )
    V = w['image']
    require([h * x for x in primitive] == V, 'V == [h * x for x in primitive]')
    require(gcd(*V) == h and h % 2, 'gcd(*V) == h and h % 2')
    require(evaluate(V, r, 2**nu) == 0, 'evaluate(V, r, 2 ** nu) == 0')
    hh, beta = bezout(f[1:L])
    require(
        hh == h and all(x % h == 0 for x in f[1 : L + 1]),
        'hh == h and all((x % h == 0 for x in f[1:L + 1]))',
    )
    B = sum(f[i] * 2**i * p ** (L - i) for i in range(L + 1))
    E = w['E']
    require(
        [-B + 2 * E[0], p**L + 2 * E[1]] == V, 'V == [-B + 2 * E[0], p ** L + 2 * E[1]]'
    )
    require(sum(E) % h == 0, 'sum(E) % h == 0')
    P = w['source']
    require(
        len(P) == 2 and all(len(row) == L + 1 for row in P),
        'len(P) == 2 and all((len(row) == L + 1 for row in P))',
    )
    require(P[1][0] == 1, 'P[1][0] == 1')
    for i in range(L + 1):
        require(
            P[0][i] == -sum(P[1][j] * f[i - j] for j in range(i + 1)),
            'P[0][i] == -sum((P[1][j] * f[i - j] for j in range(i + 1)))',
        )
    image = [sum((x * 2**i * p ** (L - i) for i, x in enumerate(row))) for row in P]
    require(image == V, 'image == V')
    W = sum(
        (
            abs(x) * 2**i * p ** (L - i) * b**j
            for j, row in enumerate(P)
            for i, x in enumerate(row)
        )
    )
    require(w['literal_cost'] == W, "W == w['literal_cost']")
    gain = F(2**nu * h, W)
    require(
        floorlog(gain) == w['gain_floor'] and gain > 1,
        "floorlog(gain) == w['gain_floor'] and gain > 1",
    )
    q = F(2, p)
    Fvals = []
    subtotal = F(0)
    for i, x in enumerate(f[: L + 1]):
        subtotal += x * q**i
        Fvals.append(subtotal)
    const = F(2, h) * sum(
        (abs(x) * q ** (-d) * (b + Fvals[d]) for d, x in enumerate(beta, 1))
    )
    K = 1 + (1 + const) * (h * p + 1 + F(p + 3, 2) * q) / (1 - q) + const * h * p
    require(K * p**L * (b + Fvals[L]) >= W, 'W <= K * p ** L * (b + Fvals[L])')
    roots = [-z for z in range(1, b + 1) if evaluate(V, -z) == 0]
    require(
        roots == w['negative_integer_roots'], "roots == w['negative_integer_roots']"
    )
    bank = w['control_root']
    if bank is not None:
        require(evaluate(V, bank) == 0, 'evaluate(V, bank) == 0')
    return dict(
        label=w['label'],
        L=L,
        nu=nu,
        gain_floor=floorlog(gain),
        roots=roots,
        source_identity=True,
        full_cost=True,
        proved_constant=[K.numerator, K.denominator],
    )


def require(condition, reason):
    if not condition:
        raise ArithmeticError(reason)
