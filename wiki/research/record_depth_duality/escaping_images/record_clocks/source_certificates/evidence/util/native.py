"""Exact scalar covers, native cylinders, shadows and paired source checks. No finite test proves stopping."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd
P, Q, R, A = (243, 128, 115, 106)

def cover_span(p, q, k, u):
    """Full k-prefix cube, with complete real binary tail intervals.

    All starts have denominator p**k; a common translation is irrelevant.
    Each arc has length u/((p-q)*p**k).  Long arcs cover the whole circle.
    """
    r = p - q
    if k == 0:
        return min(F(1), F(u, r))
    mod = p ** k
    weights = [u * p ** (k - 1 - i) * pow(q ** (k - i), -1, mod) % mod for i in range(k)]
    sums = [0]
    for w in weights:
        sums += [(s + w) % mod for s in sums]
    points = sorted(set(sums))
    gaps = [b - a for a, b in zip(points, points[1:])] + [points[0] + mod - points[-1]]
    return min(F(1), F(r * (mod - max(gaps)) + u, r * mod))

def scalar_audit():
    checked = 0
    for p in range(7, 20):
        for q in range(p // 2 + 1, p):
            if gcd(p, q) != 1:
                continue
            for k in (1, 2, 3):
                for u in range(1, 2 * (p - q) * p ** (k - 1) + 1):
                    span = cover_span(p, q, k, u)
                    if not span >= F(2, p):
                        raise ArithmeticError((p, q, k, u, span))
                    checked += 1
    for k in (1, 2):
        for u in range(1, 2 * R * P ** (k - 1) + 1):
            if not cover_span(P, Q, k, u) >= F(2, P):
                raise ArithmeticError('cover_span(P, Q, k, u) >= F(2, P)')
            checked += 1
    attained = []
    for k in range(1, 9):
        u = R * Q ** (k - 1)
        span = cover_span(P, Q, k, u)
        if not span == F(2, P):
            raise ArithmeticError('span == F(2, P)')
        for v in (1, R, Q - 1, Q + 1, u):
            if not cover_span(P, Q, k, P * v) == cover_span(P, Q, k - 1, v):
                raise ArithmeticError('cover_span(P, Q, k, P * v) == cover_span(P, Q, k - 1, v)')
        for v in (u - 1, u, u + 1, P * u, Q ** k - 1, Q ** k + 1):
            if not cover_span(P, Q, k, v) >= F(2, P):
                raise ArithmeticError('cover_span(P, Q, k, v) >= F(2, P)')
        attained.append(dict(k=k, u=str(u), span=str(span)))
    return dict(exact_checks=checked, attainments=attained)

def g_word(bits):
    """Least positive g with this full finite native macro prefix."""
    slope, den, carry = (1, 1, 0)
    for eps in bits:
        carry = P * carry + (A + eps) * den
        slope *= P
        den *= Q
    g = -carry * pow(slope, -1, den) % den
    if g == 0:
        g = den
    values = [g]
    for eps in bits:
        if not (P * g + A + eps) % Q == 0:
            raise ArithmeticError('(P * g + A + eps) % Q == 0')
        nx = 36 * g + 31
        word = '1101110' if eps else '1110110'
        for letter in word:
            if not nx % 2 == int(letter):
                raise ArithmeticError('nx % 2 == int(letter)')
            nx = (3 * nx + 1) // 2 if nx % 2 else nx // 2
        g = (P * g + A + eps) // Q
        if not nx == 36 * g + 31:
            raise ArithmeticError('nx == 36 * g + 31')
        values.append(g)
    return values

def native_audit():
    count = 0
    for bits in product((0, 1), repeat=10):
        values = g_word(bits)
        for eps, g, h in zip(bits, values, values[1:]):
            if not g % Q == (87 if eps else 18):
                raise ArithmeticError('g % Q == (87 if eps else 18)')
            if not h == -(-P * g // Q):
                raise ArithmeticError('h == -(-P * g // Q)')
            y = R * g + A
            z = R * h + A
            if not (y % R == A and y % Q == (127 if eps else 0)):
                raise ArithmeticError('y % R == A and y % Q == (127 if eps else 0)')
            if not Q * z == P * y + R * eps:
                raise ArithmeticError('Q * z == P * y + R * eps')
            if not z == -(-P * y // Q):
                raise ArithmeticError('z == -(-P * y // Q)')
        count += 1
    return dict(native_rows=count, blocks_per_row=10)

def shadow(bits):
    beta = F(Q, P)
    f = F(R, P) * sum((F(v) * beta ** j for j, v in enumerate(bits))) / (1 - beta ** len(bits))
    return (f - bits[0]) / Q

def shadow_audit():
    alt = [shadow([0, 1]), shadow([1, 0])]
    if not alt == [F(1, P + Q), -F(1, P + Q)]:
        raise ArithmeticError('alt == [F(1, P + Q), -F(1, P + Q)]')
    narrow = F(P + Q, P * P + P * Q + Q * Q)
    if not shadow([0, 1, 1]) == narrow:
        raise ArithmeticError('shadow([0, 1, 1]) == narrow')
    if not shadow([1, 0, 0]) == -narrow:
        raise ArithmeticError('shadow([1, 0, 0]) == -narrow')
    if not F(1, P) < 2 * narrow < F(2, P):
        raise ArithmeticError('F(1, P) < 2 * narrow < F(2, P)')
    checked = 0
    for n in range(2, 13):
        for bits in product((0, 1), repeat=n):
            if len(set(bits)) == 1:
                continue
            es = [shadow(bits[i:] + bits[:i]) for i in range(n)]
            if not max(es) - min(es) >= F(2, P + Q):
                raise ArithmeticError('max(es) - min(es) >= F(2, P + Q)')
            if all((not bits[i] == bits[(i + 1) % n] == bits[(i + 2) % n] for i in range(n))):
                if not (min(es) >= -narrow and max(es) <= narrow):
                    raise ArithmeticError('min(es) >= -narrow and max(es) <= narrow')
            checked += 1
    return dict(periodic_words_checked=checked, alternating_span=str(F(2, P + Q)), no_triples_span=str(2 * narrow), full_language_span=str(F(2, P)))

def filter_audit():
    c = (-1, 0, -1, 0, 1, 1, 1, 1, -1)
    bits = (1, 0, 0, 0, 0, 0, 0, 0, 0)
    v = g_word(bits)
    w0 = sum((a * b for a, b in zip(c, v)))
    w1 = sum((a * b for a, b in zip(c, v[1:])))
    digit = sum((a * b for a, b in zip(c, bits)))
    if not (digit == -1 and Q * w1 - P * w0 == A - 1):
        raise ArithmeticError('digit == -1 and Q * w1 - P * w0 == A - 1')
    if not 0 < w0 < v[0]:
        raise ArithmeticError('0 < w0 < v[0]')
    native = []
    for inds in combinations(range(7), 5):
        slope, den, carry = (1, 1, 0)
        word = ''.join((str(int(i in inds)) for i in range(7)))
        for bit in word:
            carry = 3 * carry + den if bit == '1' else carry
            slope *= 3 if bit == '1' else 1
            den *= 2
        if (carry - 251) % 36 == 0:
            native.append((word, carry, (carry - 251) // 36))
    if not native == [('1110110', 251, 0), ('1101110', 287, 1)]:
        raise ArithmeticError("native == [('1110110', 251, 0), ('1101110', 287, 1)]")
    return dict(input_eps=''.join(map(str, bits)), g_source=str(v[0]), x_source=str(36 * v[0] + 31), candidate_g=str(w0), candidate_next=str(w1), failed_digit=digit, lattice_native_words=native)

def paired_audit():
    count = 0
    for bits in product((0, 1), repeat=9):
        values = g_word(bits)
        full = values[0]
        for a in range(1, 9):
            b = 9 - a
            inc = bits[:a]
            out = bits[a:]
            ca = sum(((A + v) * P ** (a - 1 - i) * Q ** i for i, v in enumerate(inc)))
            cb = sum(((A + v) * P ** (b - 1 - i) * Q ** i for i, v in enumerate(out)))
            ma, mb = (Q ** a, Q ** b)
            ra = -ca * pow(P ** a, -1, ma) % ma
            ha = (P ** a * ra + ca) // ma
            rb = -cb * pow(P ** b, -1, mb) % mb
            t = (rb - ha) * pow(P ** a, -1, mb) % mb
            whole = ra + ma * t
            anchor = ha + P ** a * t
            if not (whole == full and anchor == values[a]):
                raise ArithmeticError('whole == full and anchor == values[a]')
            if not anchor % P ** a == ca * pow(ma, -1, P ** a) % P ** a:
                raise ArithmeticError('anchor % P ** a == ca * pow(ma, -1, P ** a) % P ** a')
            if not anchor % mb == rb:
                raise ArithmeticError('anchor % mb == rb')
            if not ma * anchor == P ** a * whole + ca:
                raise ArithmeticError('ma * anchor == P ** a * whole + ca')
            count += 1
    return dict(splits_checked=count)

def controls():
    out = []
    for multiplier, sign, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x = start
        seq = []
        while x not in seq:
            seq.append(x)
            x = (multiplier * x + sign) // 2 if x % 2 else x // 2
            if not len(seq) < 100:
                raise ArithmeticError('len(seq) < 100')
        if not x == start:
            raise ArithmeticError('x == start')
        out.append(dict(multiplier=multiplier, sign=sign, cycle=seq))
    return out
