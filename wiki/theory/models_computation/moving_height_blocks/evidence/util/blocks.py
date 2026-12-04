"""Exact native blocks, carry guards, valuation insertion, and finite fibres."""

from dataclasses import dataclass
from fractions import Fraction


def require(ok, message):
    """A failed obligation raises even under python -O."""
    if not ok:
        raise ValueError(message)


def v2(n):
    require(n > 0, 'valuation domain')
    return (n & -n).bit_length() - 1


@dataclass(frozen=True)
class Block:
    source: int
    end: int
    h: int
    vals: tuple
    A: int
    C: int

    @property
    def t(self):
        return len(self.vals)


def block(x, d=3, c=1):
    require(x > 0 and x % 2 == 1, 'positive odd source')
    require((d, c) in ((3, 1), (3, -1), (5, 1)), 'native map')
    n, A, C = x, 0, 0
    h, vals = x.bit_length() - 1, []
    while A <= h and n != 1:
        m = d * n + c
        a = v2(m)
        C = d * C + c * (1 << A)
        A += a
        vals.append(a)
        n = m >> a
    require((1 << A) * n == d ** len(vals) * x + C, 'block affine identity')
    return Block(x, n, h, tuple(vals), A, C)


def B(x, d=3, c=1):
    """Endpoint-only implementation for finite orbit and inverse searches."""
    h, A = x.bit_length() - 1, 0
    while A <= h and x != 1:
        m = d * x + c
        a = v2(m)
        A += a
        x = m >> a
    return x


def boundaries(x, count=16, d=3, c=1):
    out = [x]
    for _ in range(count):
        x = B(x, d, c)
        out.append(x)
    return out


def carry_cap(h, t):
    require(1 <= t <= h + 1, 'carry-cap clock domain')
    if t == 1:
        return 1
    return 3 ** (t - 1) + (1 << (h - t + 2)) * (3 ** (t - 1) - 2 ** (t - 1))


def reserve(x, d=3, c=1):
    L, p = 0, 1
    while p < x + 2:
        L, p = L + 1, p * d
    beta = Fraction(1) if c == -1 else min(
        1 + Fraction(d + 2, 3 * d * d),
        1 + Fraction(1, d * x) + Fraction(4, d * (d - 2) * (1 << L)),
    )
    return L, beta


def decode(t, C, count=None):
    if t < 1:
        return None
    count = t - 1 if count is None else count
    vals = []
    for r in range(t, t - count, -1):
        E = C - 3 ** (r - 1)
        if E <= 0 or E % 2:
            return None
        a = v2(E)
        vals.append(a)
        C = E >> a
    return tuple(vals), C


def compatible(y, t, A, C):
    decoded = decode(t, C)
    if decoded is None or decoded[1] != 1:
        return False
    h, s = y.bit_length() - 1, sum(decoded[0])
    numerator = 3**t * y + C
    return (s <= h < A and A > s and numerator > (1 << A)
            and numerator % (1 << (A + 1)) == 1 << A)


def prefix_data(vals, i, d=3, c=1):
    A, C = 0, 0
    for a in vals[:i]:
        C = d * C + c * (1 << A)
        A += a
    return A, C


def inserted_source(x, i, m=1, d=3, c=1):
    w = block(x, d, c)
    require(1 <= i <= w.t and m >= 1, 'insertion domain')
    Q = (d - 1) * d ** (i - 1) * m
    _, C = prefix_data(w.vals, i, d, c)
    s = 1 << Q
    require((s - 1) % d**i == 0, 'insertion integrality')
    return s * x + (s - 1) * C // d**i, Q


def synthetic_prefix_step(y):
    """The explicit nonnative transition of L9735; never an orbit step."""
    h, k = y.bit_length() - 1, (y.bit_length() - 1) // 5
    require(h >= 720, 'synthetic height')
    require((y + 1) % (1 << (k + 1)) == 0, 'synthetic prefix residue')
    require((1 << (h + 1)) - y >= 1 << (k + 3), 'synthetic complement')
    A = h + 1
    t, r = (2 * A + 2) // 3, (2 * A + 2) // 3 - k
    lo = 3**t - 2**t
    hi = 3**r * (3**k - 2**k) + (1 << k) * carry_cap(h - k, r)
    K = (t + 2) // 3 + 3
    M, den = 1 << K, 1 << A
    qnum = 3**t * y + lo
    z = ((qnum + den + M * den - 1) // (M * den)) * M - 1
    if (1 << z.bit_length()) - z == 1:
        z += M
    C = den * z - 3**t * y
    require(hi - lo > 2 * M * den, 'prefix interval width')
    require(qnum <= den * z < qnum + 2 * M * den, 'endpoint rounding')
    require(lo <= C <= hi <= carry_cap(h, t), 'prefix carry interval')
    require(y < z <= 3**t - 2, 'growth and integer cap')
    require((3**t * y + C) % (2 * den) == den, 'endpoint congruence')
    parsed = decode(t, C, k)
    require(parsed is not None and parsed[0] == (1,) * k, 'native prefix decode')
    require(3**r - 2**r <= parsed[1] <= carry_cap(h - k, r), 'tail bounds')
    hz = z.bit_length() - 1
    require((z + 1) % (1 << (hz // 5 + 1)) == 0, 'next prefix residue')
    require((1 << (hz + 1)) - z >= 1 << (hz // 5 + 3), 'next complement')
    require(not compatible(y, t, A, C), 'finite synthetic row is nonnative')
    return Block(y, z, h, (), A, C), t, hi


def inverse_fibre(z, U, d=3, c=1, node_limit=10_000_000):
    """Complete finite fibre; exhausted limits raise, never imply exclusion."""
    require(z > 1 and z % 2 == 1, 'inverse endpoint')
    if U <= 1:
        return [], 0
    H = U.bit_length() - 1
    powers = [d**j for j in range(H + 2)]
    beta = Fraction(1) if c == -1 else 1 + Fraction(d + 2, 3 * d * d)
    order = d - 1
    sources, nodes = {}, 0
    for t in range(1, H + 2):
        if powers[t] < z + 2:
            continue
        floor_bound = beta.numerator * powers[t] * U // (beta.denominator * z)
        Amax = floor_bound.bit_length() - 1
        if Amax < t:
            continue

        def visit(n, depth, A, rev):
            nonlocal nodes
            nodes += 1
            require(nodes <= node_limit, 'inverse node limit exhausted')
            r = t - depth
            if A + r > Amax:
                return
            if rev:
                last = rev[0]
                if A + r - last > H:
                    return
                if c == 1 and n <= powers[r] * (1 << (A - last)):
                    return
            if (1 << r) * ((d - 2) * n + c) > powers[r] * ((d - 2) * U + c):
                return
            if r == 0:
                h = n.bit_length() - 1
                if 1 < n <= U and A - rev[0] <= h < A:
                    vals = tuple(reversed(rev))
                    w = block(n, d, c)
                    require(w.end == z and w.vals == vals, 'inverse native replay')
                    sources[n] = vals
                return
            if n % d == 0:
                return
            a0 = next(a for a in range(1, order + 1) if ((1 << a) * n - c) % d == 0)
            for a in range(a0, Amax - A - r + 2, order):
                p = ((1 << a) * n - c) // d
                if p > 1:
                    visit(p, depth + 1, A + a, rev + (a,))

        visit(z, 0, 0, ())
    return sorted(sources.items()), nodes


def dlog2(target, p, t):
    """Base-p exponent lifting, without constructing an enormous power of 2."""
    M = p**t
    b = next(j for j in range(p - 1) if pow(2, j, p) == target % p)
    value, period = pow(2, b, M), p - 1
    generator, mod = pow(2, period, M), p
    for _ in range(1, t):
        mod *= p
        digit = next(j for j in range(p) if value * pow(generator, j, mod) % mod == target % mod)
        b += digit * period
        value = value * pow(generator, digit, M) % M
        generator = pow(generator, p, M)
        period *= p
    require(pow(2, b, M) == target % M and 0 <= b < period, 'exponent lift')
    return b, period


def image_family(z, d=3, c=1):
    require(z > 1 and z % 2 and z % d, 'image family endpoint')
    t = 1
    while d**t < z + 2:
        t += 1
    C = c * (d**t - 2**t) // (d - 2)
    a0, period = dlog2(C * pow(z, -1, d**t) % d**t, d, t)
    lower = 2 * t * d.bit_length() + 2
    A = a0 + max(0, (lower - a0 + period - 1) // period) * period
    return t, C, A, period
