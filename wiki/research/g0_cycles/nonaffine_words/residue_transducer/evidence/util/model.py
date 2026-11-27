"""Exact word arithmetic, canonical residue coordinates, and finite searches."""

from fractions import Fraction as Q
from math import gcd


def require(ok, message):
    if not ok:
        raise ValueError(message)


def prefixes(word):
    row = [0]
    for e in word:
        row.append(row[-1] + e)
    return lambda j: row[j % len(word)] + (j // len(word)) * row[-1]


def numerator(word, multiplier=3, base=2):
    result, s = 0, 0
    for e in word:
        result = multiplier * result + base**s
        s += e
    return result


def conductor(word, multiplier=3, base=2):
    return base ** sum(word) - multiplier ** len(word)


def values(word, multiplier=3, forcing=1, base=2):
    require(bool(word), 'nonempty word')
    x = Q(
        forcing * numerator(word, multiplier, base), conductor(word, multiplier, base)
    )
    out = []
    for e in word:
        out.append(x)
        x = (multiplier * x + forcing) / base**e
    require(x == out[0], 'literal closure')
    if base == 2:
        require(min(word) >= 1, 'positive exponents')
        require(
            all(z.numerator % 2 and z.denominator % 2 for z in out), 'exact odd phases'
        )
    return tuple(out)


def primitive(word):
    for k in range(1, len(word) + 1):
        if len(word) % k == 0 and word[:k] * (len(word) // k) == word:
            return word[:k]
    raise ValueError('empty word')


def canonical(word):
    return min(word[j:] + word[:j] for j in range(len(word)))


def compositions(a, k):
    if k == 1:
        yield (a,)
    else:
        for e in range(1, a - k + 2):
            for tail in compositions(a - e, k - 1):
                yield (e,) + tail


def power2(n):
    return isinstance(n, int) and n > 0 and n & (n - 1) == 0


def gauge(word, m=3, d=1):
    X, S = values(word, m, d), prefixes(word)
    k, a = len(word), sum(word)
    h = [k * S(j) - a * j for j in range(k)]
    P = tuple(1 << ((v - min(h)) // k) for v in h)
    clock = tuple(Q((1 << word[j]) * P[j], P[(j + 1) % k]) for j in range(k))
    require(all(c.denominator == 1 and power2(int(c)) for c in clock), 'integral clock')
    return X, P, tuple(map(int, clock)), tuple(p * x for p, x in zip(P, X))


def target_clock(word, clock):
    require(len(word) == len(clock), 'clock length')
    height = [0]
    for j in range(len(word) - 1):
        height.append(height[-1] + word[j] - (clock[j].bit_length() - 1))
    P = tuple(1 << (t - min(height)) for t in height)
    require(
        all(
            (1 << word[j]) * P[j] == clock[j] * P[(j + 1) % len(word)]
            for j in range(len(word))
        ),
        'target clock closure',
    )
    return P


def normalize(word, target, m=3, d=1):
    require((len(word), sum(word)) == (len(target), sum(target)), 'same counts')
    X, P, clock, Z = gauge(word, m, d)
    Y = values(target, m, d)
    b = X[0].denominator
    require(b % Y[0].denominator == 0, 'denominator divides source')
    PP = target_clock(target, clock)
    u, v = b * Z[0], b * PP[0] * Y[0]
    require(u.denominator == v.denominator == 1, 'integer anchor numerators')
    p = 1 if b == 1 else (2 * int(v) * pow(int(u), -1, b)) % b
    if p % 2 == 0:
        p += b
    r = tuple(p * z - 2 * pp * y for z, pp, y in zip(Z, PP, Y))
    require(all(z.denominator == 1 for z in r), 'all defects integral')
    return dict(
        source=word,
        target=target,
        m=m,
        d=d,
        p=p,
        q=2,
        P=P,
        a=clock,
        P_target=PP,
        defect=tuple(map(int, r)),
        X=tuple(map(str, X)),
        Y=tuple(map(str, Y)),
    )


def verify(record, rank=True, normalized=False):
    w, f = tuple(record['source']), tuple(record['target'])
    m, d, p, q = (record[key] for key in ('m', 'd', 'p', 'q'))
    k, a = len(w), sum(w)
    X, Y = tuple(map(Q, record['X'])), tuple(map(Q, record['Y']))
    P, clock, PP, r = (tuple(record[key]) for key in ('P', 'a', 'P_target', 'defect'))
    require(len(f) == k and sum(f) == a, 'presented counts')
    require(all(len(z) == k for z in (X, Y, P, clock, PP, r)), 'complete rows')
    require(X == values(w, m, d) and Y == values(f, m, d), 'literal fixed points')
    require(min(X) > 0 and min(Y) > 0, 'positivity')
    require(p > 0 and p % 2 and power2(q), 'scalar parameters')
    b, bt = X[0].denominator, Y[0].denominator
    for j in range(k):
        n = (j + 1) % k
        require(all(power2(z) for z in (P[j], PP[j], clock[j])), 'dyadic clock powers')
        require(isinstance(r[j], int), 'integer defect')
        require(clock[j] * P[n] == 2 ** w[j] * P[j], 'source clock')
        require(clock[j] * PP[n] == 2 ** f[j] * PP[j], 'target clock')
        require(
            p * d * P[j] + m * r[j] - clock[j] * r[n] == q * d * PP[j], 'forcing row'
        )
        require(p * P[j] * X[j] - r[j] == q * PP[j] * Y[j], 'forward row')
        require((q * PP[j] * Y[j] + r[j]) / (p * P[j]) == X[j], 'inverse row')
        z = p * P[j] * X[j]
        require(
            (z.numerator * pow(z.denominator, -1, q) - r[j]) % q == 0, 'residue row'
        )
        if b == 1:
            V = PP[j] * Y[j]
            require(V.denominator == 1 and int(V) & -int(V) == PP[j], 'forced low bit')
    require(bt == b // gcd(b, p), 'full denominator cancellation')
    D = abs(conductor(w, m))
    require(
        gcd(D, d * numerator(f, m)) == gcd(D, d * numerator(w, m)) * gcd(b, p),
        'full conductor',
    )
    if rank:
        require(
            (len(primitive(f)), max(Y)) < (len(primitive(w)), max(X)), 'original rank'
        )
    if normalized:
        H = 2 ** (a - k)
        require(
            q == 2 and p < 2 * b and min(PP) == 1 and max(PP) <= H,
            'canonical parameters',
        )
        require(
            max(map(abs, r))
            <= max((2 * b - 1) * max(z * x for z, x in zip(P, X)), 2 * H * max(Y)),
            'canonical finite radius',
        )
    return X, Y


def cmax(k, a, m=3):
    return m ** (k - 1) + 2 ** (a - k + 1) * (m ** (k - 1) - 2 ** (k - 1)) // (m - 2)


def upper_words(k, a):
    row = [0] * k

    def visit(j, s):
        if j == k:
            if s == a:
                yield tuple(row)
            return
        lower = max(1, (a * (j + 1) + k - 1) // k - s)
        for e in range(lower, a - s - (k - j - 1) + 1):
            row[j] = e
            yield from visit(j + 1, s + e)

    yield from visit(0, 0)


def drift(word, m=3, d=1):
    k, a = len(word), sum(word)
    D, L, C = 2**a - m**k, 2 ** (a + 1), d * numerator(word, m)
    r = ((1 << a) - C) * pow(m**k, -1, L) % L
    y = Q(m**k * r + C, 1 << a)
    require(y.denominator == 1 and int(y) % 2 and r % 2, 'odd branch endpoints')
    J = (int(y) - r) // 2
    require(D * r == C - L * J and gcd(abs(D), C) == gcd(abs(D), J), 'drift identity')
    return r, int(y), J


def lowbit(value):
    x = Q(value)
    require(x != 0 and power2(x.denominator), 'nonzero dyadic')
    n = abs(x.numerator)
    return Q(n & -n, x.denominator)


def F(value, c, m=3, d=1):
    return (m * value + d * lowbit(value)) / 2**c


def solve(matrix, rhs):
    rows = [[Q(x) for x in row] + [Q(b)] for row, b in zip(matrix, rhs)]
    n, det = len(rows), Q(1)
    for j in range(n):
        pivot = next(i for i in range(j, n) if rows[i][j])
        if pivot != j:
            rows[j], rows[pivot] = rows[pivot], rows[j]
            det = -det
        z = rows[j][j]
        det *= z
        rows[j] = [v / z for v in rows[j]]
        for i in range(n):
            if i != j:
                z = rows[i][j]
                rows[i] = [v - z * t for v, t in zip(rows[i], rows[j])]
    return tuple(row[-1] for row in rows), det
