"""Construct five canonical swaps for the worked example and walk one round."""

from fractions import Fraction as F
from math import gcd, inf, lcm, prod

T, d, J = 4, 5, 2
U, b, ell, u, r = 1, 2, 4, 16, 5
X, Y, Z, K, P, L, Q, PLUS, MINUS = 7, 11, 13, 17, 19, 23, 29, 31, 41
primes = 2, 3, 5, 37, 43, X, Y, Z, K, P, L, Q, PLUS, MINUS


def require(ok, *data):
    if not ok:
        raise ArithmeticError(data)


def v(x, p):
    if not x:
        return inf
    n, m = x.numerator, x.denominator
    i = 0
    while n % p == 0:
        n //= p
        i += 1
    while m % p == 0:
        m //= p
        i -= 1
    return i


def crt(residues):
    x, m = 0, 1
    for a, n in residues:
        y = a.numerator * pow(a.denominator, -1, n) % n
        x += m * ((y - x) * pow(m, -1, n) % n)
        m *= n
    return x, m


def choose(conditions, lo, hi=None, factor=1):
    # y = factor*n/den, close to c mod p^k. Increase the real precision
    # using powers of a prime disjoint from the designated primes.
    den = prod(p ** max(0, -v(c, p), -k) for p, (c, k) in conditions.items())
    while True:
        n, m = crt(
            (F(c * den, factor), p ** (k + v(den, p)))
            for p, (c, k) in conditions.items()
        )
        n += m * ((F(lo * den, factor) - n) // m + 1)
        y = F(factor * n, den)
        if hi is None or y < hi:
            for p, (c, k) in conditions.items():
                require(v(y - c, p) >= k, p, k)
            return y
        den *= 47**32


def foreign(n):
    for p in primes:
        while n % p == 0:
            n //= p
    return n


def progression(c, step, conditions):
    residues = []
    for p, (a, k) in conditions.items():
        e = k - v(step, p)
        if e > 0:
            residues.append(((a - c) / step, p**e))
        else:
            require(v(a - c, p) >= k)
    i, m = crt(residues)
    return c + step * i, step * m


def construct():
    h0 = {
        2: (7, 4),
        3: (F(1, 3), 3),
        5: (2, 1),
        37: (8, 1),
        43: (42, 2),
        X: (F(1, X), 0),
        Y: (-1 + Y**2, 4),
        Z: (Z, 2),
        K: (-1 + K**b, b + 1),
        P: (F(P) ** (-ell), 1 - ell),
        L: (L, 2),
        Q: (F(1, Q), 0),
        PLUS: (PLUS, 2),
        MINUS: (F(1, MINUS), 0),
    }
    c0 = {
        2: (3, 2),
        3: (1 + 3**2 * (1 + 3), 5),
        5: (2, 1),
        37: (26, 1),
        43: (1 + F(43, 42**2), 3),
        X: (X**2, 3),
        Y: (1 + Y**3, 5),
        Z: (F(Z) ** -2, -1),
        K: (K**d, d + 1),
        P: (P ** (d - 2), d - 1),
        L: (F(L) ** -2, -1),
        Q: (1 + Q, 2),
        PLUS: (PLUS**2, 3),
        MINUS: (F(MINUS) ** -2, -1),
    }
    M = prod(primes) ** 12
    h = choose(h0, 1, 1 + F(1, M))
    C = choose(c0, 1, 1 + F(1, 20 * M))
    a, H = h * C, h * h * C
    f = (1 + h) / (a - h)
    A = h / f
    R = h + f * (h - 1)
    require(f > 10 * M and (1 - H) / (h - a) == R)
    D = {p: max(abs(v(t, p)) for t in (H, C, A)) for p in primes}
    surplus = foreign(
        lcm(*(i for t in (H, C, A) for i in (t.numerator, t.denominator)))
    )
    bv = {p: 0 for p in primes}
    gv = bv.copy()
    for p in (PLUS, MINUS, 2):
        bv[p] = 20 * D[p]
    bv.update({3: -1, Y: -1, Z: 4, P: 2 * ell})
    gv.update({3: -3, Y: 1, L: 4 * r + 4 * d * u, Q: -4})
    B = choose(
        {p: (F(p) ** i, i + (3 if p in (Y, 3) else 1)) for p, i in bv.items()},
        10 * M,
        factor=surplus**20,
    )
    G = choose(
        {p: (F(p) ** i, i + (3 if p in (Y, 3) else 1)) for p, i in gv.items()}, 10 * M
    )
    slopes = {'D': h, 'E': a, 'F': f, 'B': h * B, 'G': h * G}
    offsets = {'D': 0, 'E': 1 - H, 'F': h - f, 'B': h - h * B, 'G': h - h * G}
    require(len(set(slopes.values())) == 5 and min(slopes.values()) > 1)
    for p, expected in {
        X: (-1, 0, 2, 0, 0),
        Y: (1, -1, 0, 0, 1),
        Z: (0, 4, -2, 0, 0),
        K: (-b, 0, d, d, 0),
        P: (-ell, 2 * ell, d - 2, -d, 0),
        L: (0, 0, -2, 0, 4 * r + 4 * d * u),
        Q: (0, 0, 0, -2, -4),
        3: (1, -1, 0, -2, -3),
    }.items():
        require(tuple(v(t, p) for t in (A, B, C, H, G)) == expected, p)
    tests = {
        'D': {2: (0, 0), 5: (1, 1), 37: (0, 0)},
        'E': {
            2: (-1, 2),
            5: (0, 0),
            37: (0, 0),
            X: (0, -1),
            Y: (1, 1),
            Z: (0, 1),
            K: (h, 1),
            P: (0, -ell),
        },
        'F': {
            2: (1, 1),
            5: (0, 0),
            37: (0, 1),
            3: (1, 2),
            X: (0, -1),
            Y: (1, 1),
            Z: (0, 1),
            Q: (0, 0),
            PLUS: (0, 0),
            MINUS: (0, -1),
        },
    }
    for name in ('B', 'G'):
        tests[name] = {
            2: (1, 2),
            5: (1, 1),
            37: (0, 1),
            X: (2, 1),
            Y: (1, 1),
            Z: (1, 0),
            Q: (1, 0),
            K: (1, 0),
            P: (1, 0),
            L: (1, 0),
        }
    tests['G'].update(
        {Y: (1, 0), Z: (0, 1), Q: (1, 4), K: (2, 1), P: (1 + P ** (2 * d - 1), 2 * d)}
    )
    steps = {'D': R - 1, 'E': R - h, 'F': h - 1, 'B': F(1), 'G': F(1)}
    # Test the stronger common cut at h. At 43 the D
    # source excludes 1. The F source uses the full step h-1.
    for name in tests:
        tests[name][43] = (0, int(name == 'D'))
    cut = h
    pairs = {}
    for name, k in slopes.items():
        z, m = progression(
            h if name == 'E' else F(1),
            steps[name] / (1 if name == 'F' else M),
            tests[name],
        )
        z -= ((z - cut) // m) * m
        pairs[name] = z - cut, m, z * k + offsets[name] - cut, k * m
    scale = lcm(
        *(w.denominator for pair in pairs.values() for w in pair), cut.denominator
    )
    swaps = {}
    for name, pair in pairs.items():
        i, m, j, n = [int(w * scale) for w in pair]
        require(0 <= i < m and 0 <= j < n and (i - j) % gcd(m, n), name)
        swaps[name] = (i, m, j, n)
    # The fifth target is multiplied by q^m. Verify nesting via the
    # residue without constructing q^m, and disjointness modulo 5.
    i, m, j, n = swaps['G']
    exponent = lcm(*(p - 1 for p in primes))
    require(exponent == 55440)
    q_mod_n = pow(3 * Y * L ** (4 * r), exponent, n)
    require(0 < j < n and (q_mod_n - 1) * j % n == 0)
    require(m % 5 == 0 and n % 5 == 0 and (j - i) % 5)
    # Exact slack for the initial payload.
    slack = foreign(
        lcm(
            *(
                t.denominator
                for dx in steps.values()
                for t in (1 / dx, h / dx, f * h / dx)
            )
        )
    )
    n = 12
    vals = {p: 0 for p in primes}
    vals.update({Z: 2 * n, P: 2 * d - 1 + ell * n, L: 2 * r * n, 5: 1})
    for p in (2, PLUS, MINUS):
        vals[p] = 8 * n * D[p] + (2 if p == 2 else 0)
    base = slack * surplus ** (8 * n) * prod(p**i for p, i in vals.items())
    beta = 1 / h - 1
    units = {p: (1, 1) for p in primes}
    units.update(
        {
            Z: (-1, 1),
            Y: (beta + beta / f, 2),
            Q: (beta, 1),
            3: (beta, 3),
            37: (-1, 1),
            43: (-1, 1),
        }
    )
    factor, _ = crt((c * F(p ** vals[p], base), p**k) for p, (c, k) in units.items())
    x = base * factor
    return swaps, scale, cut, x


def walk(swaps, start, word):
    point = start
    for pos, letter in enumerate(word):
        i, m, j, n = swaps[letter.upper()]
        if letter.islower():
            i, m, j, n = j, n, i, m
        index, rem = divmod(point - i, m)
        require(rem == 0, pos, letter, 'missed source')
        point = j + n * index
    return point


def check_round(quick: bool) -> None:
    swaps, scale, cut, x = construct()
    origin = (1 - cut) * scale
    require(origin.denominator == 1)
    origin = origin.numerator
    start = origin + scale * x
    # Uppercase denotes the forward orientation, lowercase the inverse.
    # Trial 1 leaves W=12. Restore its remainder after the failed test.
    # Trial 2 reaches W=60. Six G moves exhaust the quotient of 12.
    word = (
        'DF'
        + 'Ed' * 12
        + 'fd'
        + 'ed' * 2
        + 'Df' * 24
        + 'Bd' * 24
        + 'DE' * 2
        + 'DF'
        + 'Ed' * 48
        + 'fd'
        + 'ed' * 12
        + 'Df' * 96
        + 'Gd' * 6
        + 'Bd' * 102
    )
    require(len(word) == 664)
    if quick:
        # After the first C block the twelve units of Z have become 24 of X.
        prefix = 'DF' + 'Ed' * 12 + 'fd'
        middle = walk(swaps, start, prefix)
        y, rem = divmod(middle - origin, scale)
        require(rem == 0 and v(y, X) == 24 and v(y, Z) == 0)
        require(walk(swaps, middle, prefix.swapcase()[::-1]) == start)
        return
    print(
        'Walking',
        len(word),
        'steps from a',
        start.bit_length(),
        'bit input',
        flush=True,
    )
    end = walk(swaps, start, word)
    y, rem = divmod(end - origin, scale)
    require(rem == 0)
    for p, k in {
        Z: 408,
        X: 0,
        Y: 0,
        Q: 0,
        K: 0,
        P: 2 * d - 1 + ell * 204,
        L: 2 * r * 204,
        3: 0,
    }.items():
        require(y % p**k == 0 and y % p ** (k + 1) != 0, p, k)
    print('12 -> 204 verified, reversing from', end.bit_length(), 'bits', flush=True)
    require(walk(swaps, end, word.swapcase()[::-1]) == start)
    print('Reverse walk recovered the exact starting integer.')
