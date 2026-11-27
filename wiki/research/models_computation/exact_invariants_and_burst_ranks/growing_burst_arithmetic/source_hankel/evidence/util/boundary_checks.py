"""Exact finite boundary, repetition, signed-form and control checks. No infinite-orbit conclusion."""
from util.guard import require
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, log2

def val(n, p):
    n = abs(n)
    if n == 0:
        raise ValueError('valuation of zero')
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a

def vf(q, p):
    return val(q.numerator, p) - val(q.denominator, p)

def periodic_rho(ks):
    a, b = (F(1), F(0))
    for i, k in enumerate(ks):
        d = 2 ** (1 + ks[(i + 1) % len(ks)])
        a, b = (3 ** k * a / d, (3 ** k * b - 1) / d)
    return b / (1 - a)

def classc_diagonal(q):
    """Whether [(q,q)] is in the class-C solenoid graph, exactly.

    A diagonal point in the graph must be represented by (rho,rho),
    rho in [1/11,1] and an odd 2-adic unit. Its rational orbit is bounded,
    so each candidate is decided by an exit or repeated (k,rho).
    """
    e = val(q.denominator, 2)
    odd = q.denominator >> e
    dyad = F(q.numerator * pow(odd, -1, 1 << e) % (1 << e), 1 << e)
    r = q - dyad
    shift = (r - F(1, 11)).__floor__()
    r -= shift
    if not F(1, 11) <= r <= 1 or r == 0 or vf(r, 2) != 0:
        return False
    for k0 in (2, 3):
        k, x, seen = (k0, r, set())
        while (k, x) not in seen:
            seen.add((k, x))
            y = 3 ** k * x - 1
            if y == 0:
                break
            next_k = vf(y, 2) - 1
            if next_k not in (2, 3):
                break
            x, k = (y / 2 ** (1 + next_k), next_k)
            if not F(1, 11) <= x <= 1:
                break
        else:
            return True
    return False

def solenoid_tests():
    q = periodic_rho((3,))
    require(q == F(1, 11) and q.denominator != 1, 'solenoid_tests: q == F(1, 11) and q.denominator != 1')
    require(classc_diagonal(q) and (not classc_diagonal(2 * q)), 'solenoid_tests: classc_diagonal(q) and (not classc_diagonal(2 * q))')
    require(classc_diagonal(3 * q) and (not classc_diagonal(9 * q)), 'solenoid_tests: classc_diagonal(3 * q) and (not classc_diagonal(9 * q))')
    seeds = [(ks, periodic_rho(ks)) for r in range(1, 5) for ks in product((2, 3), repeat=r)]
    for a, b in ((1, 0), (-1, 0), (0, 1), (0, 2), (-3, 2), (-4, 3), (-4, 2), (-3, 3)):
        scale = F(2) ** a * F(3) ** b
        bad = next(((ks, q) for ks, q in seeds if not classc_diagonal(scale * q)), None)
        require(bad is not None, 'solenoid_tests: bad is not None')
    lo, hi = (F(19, 11), F(5))
    i2 = (F(5, 9) + F(8, 9) * lo, F(5, 9) + F(8, 9) * hi)
    i3 = (F(19, 27) + F(16, 27) * lo, F(19, 27) + F(16, 27) * hi)
    require(i3[0] == lo and i2[1] == hi and (i2[0] <= i3[1]), 'solenoid_tests: i3[0] == lo and i2[1] == hi and (i2[0] <= i3[1])')

def bmap(n, k):
    x = n
    for _ in range(k):
        require(x % 2 == 1, 'bmap: x % 2 == 1')
        x = (3 * x + 1) // 2
    require(x % 2 == 0, 'bmap: x % 2 == 0')
    x //= 2
    require(x % 2 == 1, 'bmap: x % 2 == 1')
    return x

def conjugacy_tests():
    count = 0
    for n in range(3, 100000, 4):
        k = val(n + 1, 2)
        if k not in (2, 3):
            continue
        v = n + 1 >> k
        if val(3 ** k * v - 1, 2) != 1:
            continue
        y = bmap(n, k)
        if y % 4 != 3:
            continue
        require((y + 5) % 36 == 0, 'conjugacy_tests: (y + 5) % 36 == 0')
        count += 1
    for z in range(1, 5000):
        n = 36 * z - 5
        if z % 8 == 0:
            require(bmap(n, 2) == 36 * (9 * z // 8) - 5, 'conjugacy_tests: bmap(n, 2) == 36 * (9 * z // 8) - 5')
        if z % 16 == 3:
            require(bmap(n, 3) == 36 * ((27 * z - 1) // 16) - 5, 'conjugacy_tests: bmap(n, 3) == 36 * ((27 * z - 1) // 16) - 5')

def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[i + j] += u * v
    return out

def signed_nonlinear_tests():
    for h in (2, 3, 5, 10, 20, 40):
        U = [8 ** j * 9 ** (h - 1 - j) for j in range(h)]
        coeff = [(-1) ** j * comb(h - 1, j) for j in range(h)]
        require(sum((a * b for a, b in zip(coeff, U))) == 1, 'signed_nonlinear_tests: sum((a * b for a, b in zip(coeff, U))) == 1')
        require(sum((abs(a) for a in coeff)) == 2 ** (h - 1), 'signed_nonlinear_tests: sum((abs(a) for a in coeff)) == 2 ** (h - 1)')
        transformed = [sum(((-1) ** j * comb(i, j) * U[j] for j in range(i + 1))) for i in range(h)]
        require(transformed == [9 ** (h - 1 - i) for i in range(h)], 'signed_nonlinear_tests: transformed == [9 ** (h - 1 - i) for i in range(h)]')
        require(all((u != 0 for u in transformed)), 'signed_nonlinear_tests: all((u != 0 for u in transformed))')
        require(product_int(U) == product_int(transformed) * 8 ** (h * (h - 1) // 2), 'signed_nonlinear_tests: product_int(U) == product_int(transformed) * 8 ** (h * (h - 1) // 2)')
        restored_sum = sum(((-1) ** j * comb(h, j + 1) * transformed[j] for j in range(h)))
        require(restored_sum == 9 ** h - 8 ** h, 'signed_nonlinear_tests: restored_sum == 9 ** h - 8 ** h')
        V = (2 if h % 2 == 0 else 4) * 8 ** h - 1
        require(V % 3, 'signed_nonlinear_tests: V % 3')
        X = 9 ** h * V
        total = X + sum(U)
        require(total % 8 ** h == 0, 'signed_nonlinear_tests: total % 8 ** h == 0')
        v = V
        for _ in range(h):
            require(val(9 * v - 1, 2) == 1, 'signed_nonlinear_tests: val(9 * v - 1, 2) == 1')
            require((9 * v + 1) % 8 == 0, 'signed_nonlinear_tests: (9 * v + 1) % 8 == 0')
            v = (9 * v + 1) // 8
            require(v & 1, 'signed_nonlinear_tests: v & 1')
        old_prod = F(V, 8 ** h)
        new_prod = old_prod / 8 ** (h * (h - 1) // 2)
        require(new_prod > 0, 'signed_nonlinear_tests: new_prod > 0')
    for n0 in (27, 2 ** 40 - 1, 3 ** 60 + 2):
        x, a, b, polys, states = (n0, 1, 0, [1], [])
        prec = 0
        for t in range(1, 17):
            if x % 2:
                x, a, b = ((3 * x + 1) // 2, 3 * a, 3 * b + 2 ** (t - 1))
            else:
                x //= 2
            require(a * n0 + b == 2 ** t * x, 'signed_nonlinear_tests: a * n0 + b == 2 ** t * x')
            polys = poly_mul(polys, [b, a])
            prec += t + val(x, 2)
            value = sum((c * n0 ** i for i, c in enumerate(polys)))
            content = 0
            for c in polys:
                content = gcd(content, abs(c))
            require(value > 0, 'signed_nonlinear_tests: value > 0')
            primitive = [c // content for c in polys]
            actual = val(value // content, 2)
            require(actual == prec - val(content, 2), 'signed_nonlinear_tests: actual == prec - val(content, 2)')
            require(2 ** actual <= sum((abs(c) for c in primitive)) * n0 ** t, 'signed_nonlinear_tests: 2 ** actual <= sum((abs(c) for c in primitive)) * n0 ** t')
            states.append(x)

def product_int(values):
    out = 1
    for x in values:
        out *= x
    return out

def switch_tests():
    for r in (1, 2, 5, 20, 100):
        s = -pow(16, -r, 99) % 99
        if s % 2 == 0:
            s += 99
        t, rem = divmod(1 + 16 ** r * s, 99)
        require(rem == 0 and t > 0 and t % 2, 'switch_tests: rem == 0 and t > 0 and t % 2')
        z, n0 = (8 * t, 288 * t - 5)
        require(val(z, 2) == 3, 'switch_tests: val(z, 2) == 3')
        n = bmap(n0, 2)
        z = 9 * t
        require(n == 36 * z - 5 and val(11 * z - 1, 2) == 4 * r, 'switch_tests: n == 36 * z - 5 and val(11 * z - 1, 2) == 4 * r')
        for j in range(r):
            n = bmap(n, 3)
            z = (27 * z - 1) // 16
            require(n == 36 * z - 5, 'switch_tests: n == 36 * z - 5')

def self_encoding_test():
    raw = ''.join((f'{i:0{width}b}' for width in (2, 4, 6, 8, 10) for i in range(2 ** width)))
    w = ''.join(('0' * 9 + '1' * 9 + raw[i:i + 2] for i in range(0, len(raw) - 1, 2)))
    seen = {}
    for t in range(320, min(len(w) - 1, 10000)):
        ell = (t + 7) // 8
        suffix = w[t - ell:t]
        require(suffix not in seen, 'self_encoding_test: suffix not in seen')
        seen[suffix] = w[t]
    require(len(seen) == 9680, 'declared growing-decoder window coverage')

def mixed_pascal_test():

    def ks(kind, h):
        if kind == 'all2':
            return [2] * h
        if kind == 'all3':
            return [3] * h
        if kind == 'alternating':
            return [2 + i % 2 for i in range(h)]
        if kind == 'thue_morse':
            return [2 + i.bit_count() % 2 for i in range(h)]
        raise ValueError(kind)
    for h in (8, 16, 32, 64):
        for kind in ('all2', 'all3', 'alternating', 'thue_morse'):
            word = ks(kind, h + 1)
            a, N = (0, sum(word[1:h]))
            U = []
            for j in range(h):
                U.append(2 ** a * 3 ** N)
                a += 1 + word[j + 1]
                N -= word[j + 1]
            V = [sum(((-1) ** j * comb(i, j) * U[j] for j in range(i + 1))) for i in range(h)]
            zeros = sum((v == 0 for v in V))
            gain = sum((log2(abs(u)) - log2(abs(v)) for u, v in zip(U, V) if v))
            if kind in ('alternating', 'thue_morse'):
                require(zeros == 0 and product_int(abs(v) for v in V) > product_int(U),
                        'ordinary Pascal product worsens on the native mixed tape')
            A = sum((1 + word[j + 1] for j in range(h)))
            KK = sum(word[:h])
            carry, aa, kk = (0, 0, 0)
            for j in range(h):
                kk += word[j]
                carry += 2 ** aa * 3 ** (KK - kk)
                aa += 1 + word[j + 1]
            mod = 2 ** (A + 1)
            v0 = (2 ** A - carry) * pow(3, -KK, mod) % mod
            require(v0 > 0 and v0 & 1, 'mixed_pascal_test: v0 > 0 and v0 & 1')
            n = 2 ** word[0] * v0 - 1
            for k in word[:h]:
                n = bmap(n, k)
            require(val(n + 1, 2) == word[h], 'mixed_pascal_test: val(n + 1, 2) == word[h]')

def determinant(rows):
    a = [list(row) for row in rows]
    n, sign, prev = (len(a), 1, 1)
    for i in range(n - 1):
        pivot = next((j for j in range(i, n) if a[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            a[i], a[pivot] = (a[pivot], a[i])
            sign = -sign
        q = a[i][i]
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                a[j][k] = (q * a[j][k] - a[j][i] * a[i][k]) // prev
            a[j][i] = 0
        prev = q
    return sign * a[-1][-1]

def form_height_test():
    for h in range(2, 8):
        d = h + 1
        coords = [tuple((int(i == j) for j in range(d))) for i in range(d)]
        pascal = [tuple([0] + [(-1) ** j * comb(i, j) if j <= i else 0 for j in range(h)]) for i in range(h)]
        rows = sorted(set(coords + [tuple([1] * d)] + pascal))
        height = max((abs(determinant(choice)) for choice in combinations(rows, d)))
        require(height == (2, 3, 8, 20, 75, 315)[h - 2],
                'stated Pascal joint determinant height')
        require(abs(determinant([coords[0]] + pascal)) == 1, 'form_height_test: abs(determinant([coords[0]] + pascal)) == 1')
    for h in (4, 8, 16):
        U = [128 ** j * 243 ** (h - 1 - j) for j in range(h)]
        V = [sum(((-2) ** j * comb(i, j) * U[j] for j in range(i + 1))) for i in range(h)]
        require(V == [243 ** (h - 1 - i) * (-13) ** i for i in range(h)], 'form_height_test: V == [243 ** (h - 1 - i) * (-13) ** i for i in range(h)]')
        power = h * (h - 1) // 2

def control_tests():
    for q, c, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        n, states, word = (start, [], [])
        for _ in range(100):
            if n in states:
                break
            states.append(n)
            odd = n % 2
            word.append(odd)
            n = (q * n + c) // 2 if odd else n // 2
        require(n == start, 'control_tests: n == start')
        a, B = (1, 0)
        for j, odd in enumerate(word):
            if odd:
                a, B = (q * a, q * B + 2 ** j)
        Q = 2 ** len(word)
        require((a - Q) * start + c * B == 0, 'control_tests: (a - Q) * start + c * B == 0')
    require(3 ** 2 - 2 ** 3 == 1 and 5 ** 2 - 2 ** 3 == 17, 'control_tests: 3 ** 2 - 2 ** 3 == 1 and 5 ** 2 - 2 ** 3 == 17')
    for r in (1, 2, 5):
        m, p = (3 * r, 9 ** r)
        B = 5 * (p - 8 ** r)
        source = 2 ** m - 5
        endpoint = (p * source + B) // 2 ** m
        require(endpoint == p - 5 and endpoint == B * pow(2, -m, p) % p, 'control_tests: endpoint == p - 5 and endpoint == B * pow(2, -m, p) % p')

def short_chain(r):
    B = 3 ** 7 * (3 ** 8 * 699598486275416597 + 11185 * 2 ** 53) + 8479 * 2 ** 67
    M = 3 ** 54
    v0 = (9 * (5 * 2 ** 78 + B) - 2 ** 83) * pow(2, -85, M) % M
    if not v0 % 2:
        v0 += M
    modulus = 9 * M
    residue = (9 * v0 + 1) * pow(2, -(3 * r + 1), modulus) % modulus
    t = residue + modulus * ((7 - residue) * pow(modulus, -1, 8) % 8)
    C = 9 ** (r - 1) - 8 ** (r - 1)
    while gcd(18 * 8 ** (r - 1) * t - 1, C) != 1:
        t += 8 * modulus
    v, rem = divmod(2 ** (3 * r + 1) * t - 1, 9)
    u, rem2 = divmod(1 + 4 * v, 9)
    source, rem3 = divmod(2 ** 78 * (32 * u - 5) - B, 3 ** 51)
    require(rem == rem2 == rem3 == 0 and source > 0 and source % 2, 'short_chain: rem == rem2 == rem3 == 0 and source > 0 and source % 2')
    boundary = 9 * 8 ** r * t - 5
    y = source
    for _ in range(86):
        y = (3 * y + 1) // 2 if y % 2 else y // 2
    require(y == boundary, 'short_chain: y == boundary')
    return (source, boundary)

def actual_pascal_tests():

    def check(source, n, h, label):
        require(n > 0 and n & 1, 'check: n > 0 and n & 1')
        ks, es, vs = ([], [], [])
        x = n
        for _ in range(h + 1):
            k = val(x + 1, 2)
            v = (x + 1) // 2 ** k
            e = val(3 ** k * v - 1, 2)
            ks.append(k)
            es.append(e)
            vs.append(v)
            x = (3 ** k * v - 1) // 2 ** e
        X = 3 ** sum(ks[:h]) * vs[0]
        U, a = ([], 0)
        for j in range(h):
            U.append((2 ** es[j] - 1) * 2 ** a * 3 ** sum(ks[j + 1:h]))
            require(val(X + sum(U), 2) == a + es[j] + ks[j + 1], 'check: val(X + sum(U), 2) == a + es[j] + ks[j + 1]')
            a += es[j] + ks[j + 1]
        require(X + sum(U) == 2 ** a * vs[h], 'check: X + sum(U) == 2 ** a * vs[h]')
        g = X
        for u in U:
            g = gcd(g, u)
        outside = g // 3 ** val(g, 3)
        P = F(vs[0] // 3 ** val(vs[0], 3), 2 ** a * outside ** (h + 1))
        for e in es[:h]:
            c = 2 ** e - 1
            P *= c // 3 ** val(c, 3)
        V = [sum(((-1) ** j * comb(i, j) * U[j] for j in range(i + 1))) for i in range(h)]
        if any((v == 0 for v in V)):
            return
        ratio = F(product_int((abs(v) for v in V)), product_int(U))
        Q = P * ratio
    for r in (3, 5, 10):
        source, boundary = short_chain(r)
        check(source, boundary, r - 1, f'L5198 r={r} boundary at clock86')
        check(source, source, 10, f'L5198 r={r} original')
    for n in (27, 2 ** 40 - 1, 2 ** 101 - 1, 3 ** 60 + 2):
        check(n, n, 12, f'actual n={n}')
