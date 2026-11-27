"""Exact finite checks for complete-word ancestry and its scoped repairs."""

from .checks import require
from fractions import Fraction as F
from math import comb, gcd, log2, lcm
import json
from .words import vp, v2, normalize
from .companions import realize


def val2(x):
    x = F(x)
    require(x, 'x')
    return v2(abs(x.numerator)) - v2(x.denominator)


def gaussian(n, q):
    row = [F(1)]
    for s in range(1, n + 1):
        row = (
            [F(1)] + [row[j] + q ** (s - j) * row[j - 1] for j in range(1, s)] + [F(1)]
        )
    return row


def pade(m, n, q):
    g = gaussian(n, q)
    Q = [(-1) ** j * q ** (m * j) * g[j] for j in range(n + 1)]
    P = [
        sum((Q[j] * q ** comb(k - j, 2) for j in range(min(k, n) + 1)))
        for k in range(m + 1)
    ]
    return (P, Q)


def ev(poly, x):
    return sum((c * x**j for j, c in enumerate(poly)))


def explicit_tests():
    rows = []
    for d, r, word in (
        (1, 1, [0]),
        (4, 1, [0]),
        (4, 2, [0]),
        (9, 3, [0]),
        (4, 1, [0, 1, 0]),
        (6, 2, [0, 0, 0]),
        (4, 1, [0, 1, 0, 0]),
    ):
        G, o = (len(word), sum(word))
        q = F(2, 3) ** r
        x = F(2 ** (d + G + r), 3 ** (d + o + r))
        for t in (1, 2, 3, 5):
            m, n = (8 * t, 5 * t)
            P, Q = pade(m, n, q)
            E0 = m * n + comb(m - n, 2)
            E = r * E0 + (d + o + r) * m
            V = r * (comb(m + 1, 2) + m * n) + (d + G + r) * (m + n + 1)
            pp, qq = (ev(P, x), ev(Q, x))
            require((3**E * pp).denominator == 1, '(3 ** E * pp).denominator == 1')
            require((3**E * qq).denominator == 1, '(3 ** E * qq).denominator == 1')
            require(val2(qq) == 0, 'val2(qq) == 0')
            for k in range(m + 1, m + n + 4):
                ck = sum((Q[j] * q ** comb(k - j, 2) for j in range(n + 1)))
                if k <= m + n:
                    require(ck == 0, 'ck == 0')
                else:
                    rhs = (-1) ** n * q ** (
                        comb(k, 2) + n * (2 * m + n + 1) // 2 - n * k
                    )
                    for s in range(k - m - n, k - m):
                        rhs *= 1 - q**s
                    require(ck == rhs, 'ck == rhs')
            L = 3 * (m + n + 2)
            partial = sum((q ** comb(i, 2) * x**i for i in range(L)))
            err = qq * partial - pp
            require(val2(err) == V, 'val2(err) == V')
            require(
                r * comb(L, 2) + (d + G + r) * L > V,
                'r * comb(L, 2) + (d + G + r) * L > V',
            )
            if word == [0]:
                require(
                    sum((abs(c * x**i) for i, c in enumerate(Q))) < 2,
                    'sum((abs(c * x ** i) for i, c in enumerate(Q))) < 2',
                )
                require(abs(pp) < 18, 'abs(pp) < 18')
            rows.append(
                dict(
                    d=d, r=r, G=G, o=o, t=t, E=E, V=V, quadratic_margin=V - log2(3) * E
                )
            )
    finite = []
    for d, r, k in ((1, 1, 14), (4, 1, 27), (4, 2, 40), (9, 3, 40)):
        xs, an, ds, ms, es, letters = realize(
            [d + r * i for i in range(k + 1)], [[0]] * k
        )
        for t in range(1, (k - 1) // 13 + 1):
            m, n = (8 * t, 5 * t)
            q = F(2, 3) ** r
            x = F(2 ** (d + r + 1), 3 ** (d + r))
            P, Q = pade(m, n, q)
            E = r * (m * n + comb(m - n, 2)) + (d + r) * m
            V = r * (comb(m + 1, 2) + m * n) + (d + r + 1) * (m + n + 1)
            z = 3**E * (3**d * ms[0] * ev(Q, x) + ev(P, x))
            require(
                z.denominator == 1 and val2(z) == V,
                'z.denominator == 1 and val2(z) == V',
            )
            require(
                abs(z) < 8 * 3 ** (E + d) * ms[0], 'abs(z) < 8 * 3 ** (E + d) * ms[0]'
            )
            require(
                2**V < 8 * 3 ** (E + d) * ms[0], '2 ** V < 8 * 3 ** (E + d) * ms[0]'
            )
        finite.append(dict(d=d, r=r, k=k, source_bits=ms[0].bit_length()))
    word = [0, 1, 0, 0]
    xs, an, ds, ms, es, letters = realize(list(range(4, 19)), [word] * 14)
    nf = normalize(ds, ms, es, 1, letters)
    require(all((e['A'] == 15 for e in es)), "all((e['A'] == 15 for e in es))")
    require(
        len(nf['blocks']) == 14
        and all((b['C'] == 5 and b['wr'] == 1 for b in nf['blocks'])),
        "len(nf['blocks']) == 14 and all((b['C'] == 5 and b['wr'] == 1 for b in nf['blocks']))",
    )
    full_word = dict(
        word='0100',
        depths=ds,
        source_bank=ms[0],
        source_bits=ms[0].bit_length(),
        raw_carry=15,
        normalized_carry=5,
        removed_ternary_total=nf['W'],
    )
    require(2**144 > 3**89, '2 ** 144 > 3 ** 89')
    require(2**144 < 5**89, '2 ** 144 < 5 ** 89')
    return dict(pade=rows, finite_actual=finite, fixed_nonunit_word=full_word)


def solve(matrix, rhs):
    n = len(rhs)
    a = [list(row) + [b] for row, b in zip(matrix, rhs)]
    for col in range(n):
        p = next((i for i in range(col, n) if a[i][col]))
        a[col], a[p] = (a[p], a[col])
        z = a[col][col]
        a[col] = [v / z for v in a[col]]
        for i in range(n):
            if i == col or not a[i][col]:
                continue
            z = a[i][col]
            a[i] = [u - z * v for u, v in zip(a[i], a[col])]
    return [row[-1] for row in a]


def general_coeff(depths, length):
    D, K = (0, 0)
    c = []
    for i in range(length):
        D += depths(i)
        c.append(F(2**K * 3 ** depths(0), 3**D))
        K += depths(i + 1) + 1
    return c


def source_residue(depths, bits):
    modulus = 1 << bits
    D = K = 0
    i = 0
    residue = 0
    while K < bits:
        D += depths(i)
        residue += (1 << K) * pow(3, depths(0) - D, modulus)
        residue %= modulus
        K += depths(i + 1) + 1
        i += 1
    return residue


def numeric_pade(depths, m, n):
    c = general_coeff(depths, m + n + 1)
    b = [F(1)] + solve(
        [[c[k - j] for j in range(1, n + 1)] for k in range(m + 1, m + n + 1)],
        [-c[k] for k in range(m + 1, m + n + 1)],
    )
    p = [sum((b[j] * c[k - j] for j in range(min(k, n) + 1))) for k in range(m + 1)]
    P, Q = (sum(p), sum(b))
    den = lcm(P.denominator, Q.denominator)
    pi, qi = (int(P * den), int(Q * den))
    div = gcd(abs(pi), abs(qi))
    pi, qi = (pi // div, qi // div)
    height = max(abs(pi), abs(qi))
    bits = 2 * height.bit_length() + 100
    while True:
        err = (qi * source_residue(depths, bits) - pi) % (1 << bits)
        if err:
            ve = v2(err)
            break
        bits *= 2
    return dict(
        m=m,
        n=n,
        error_v2=ve,
        height_bits=height.bit_length(),
        margin=ve - log2(height),
        Q_v2=val2(qi),
    )


def perturbation_tests():
    out = []
    families = {
        'ramp': lambda i: 4 + i,
        'alternating': lambda i: 4 + i + i % 2,
        'period_three': lambda i: 4 + i + (1 if i % 3 == 1 else 0),
        'popcount': lambda i: 4 + i + i.bit_count() % 2,
        'quadratic': lambda i: 4 + i * i,
    }
    for name, depths in families.items():
        for t in (1, 2, 3):
            m, n = (8 * t, 5 * t)
            row = numeric_pade(depths, m, n)
            row['family'] = name
            out.append(row)
    q = F(2, 3)
    x = F(2**6, 3**5)
    m, n = (8, 5)
    P, Q = pade(m, n, q)
    base = general_coeff(lambda i: 4 + i, 40)
    changed = general_coeff(lambda i: 4 + i + (1 if i == 7 else 0), 40)
    B = [Q[j] * x**j for j in range(n + 1)]
    failures = []
    for k in range(m + 1, m + n + 1):
        require(
            sum((B[j] * base[k - j] for j in range(n + 1))) == 0,
            'sum((B[j] * base[k - j] for j in range(n + 1))) == 0',
        )
        value = sum((B[j] * changed[k - j] for j in range(n + 1)))
        if value:
            failures.append(dict(k=k, v2=val2(value)))
    require(failures, 'failures')
    return dict(adapted=out, old_annihilator_failure=failures)
