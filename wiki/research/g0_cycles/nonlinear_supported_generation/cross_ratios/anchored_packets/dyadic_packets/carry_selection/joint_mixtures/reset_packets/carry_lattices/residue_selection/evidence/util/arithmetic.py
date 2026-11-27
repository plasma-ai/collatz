"""Exact literal-word arithmetic and complete affine guards."""

from fractions import Fraction as Q

BLOCKS = tuple(tuple(map(int, s)) for s in ("22221111", "222211", "2222111111"))


def require(condition, message="exact obligation failed"):
    if not condition:
        raise ValueError(message)


def carry(w):
    c, a = 0, 0
    for e in w:
        c, a = 3 * c + 2**a, a + e
    return c


def det(w):
    return 2**sum(w) - 3**len(w)


def integer_prefix(w):
    p, c, q = 1, 0, 1
    out = [(p, c, q)]
    for e in w:
        p, c, q = 3 * p, 3 * c + q, q * 2**e
        out.append((p, c, q))
    return out


def prefix(w):
    return [(Q(p, q), Q(c, q)) for p, c, q in integer_prefix(w)]


def comps(n, a):
    if n == 1:
        if a > 0:
            yield (a,)
        return
    for e in range(1, a - n + 2):
        for tail in comps(n - 1, a - e):
            yield (e,) + tail


def decode(c, n, a):
    out = []
    power = 3 ** (n - 1)
    while n > 1:
        r = c - power
        if r <= 0:
            return None
        e = (r & -r).bit_length() - 1
        if e < 1 or e > a - n + 1:
            return None
        out.append(e)
        c, a, n, power = r >> e, a - e, n - 1, power // 3
    return tuple(out + [a]) if c == 1 and a > 0 else None


def strip(q):
    for p in (2, 3):
        while q % p == 0:
            q //= p
    return q


def required_floor(w):
    return max(Q(17 * q - b, a) for a, b, q in integer_prefix(w))


def ordinary_floor(w):
    floor = required_floor(w)
    a = sum(w)
    modulus = 2 ** (a + 1)
    r = (2**a - carry(w)) * pow(3 ** len(w), -1, modulus) % modulus
    if r < floor:
        gap = floor - r
        r += ((gap.numerator + gap.denominator * modulus - 1)
              // (gap.denominator * modulus)) * modulus
    return Q(r)


def guarded(src, v, a, b, q, floor):
    """Find one affine source-prefix upper guard per target phase."""
    fn, fd = floor.numerator, floor.denominator
    out = []
    for c, d, p in integer_prefix(v):
        aa, bb, qq = c * a, c * b + d * q, p * q
        found = None
        for i, (e, f, s) in enumerate(src):
            slope, intercept = e * qq - aa * s, f * qq - bb * s
            if slope >= 0 and fn * slope + fd * intercept > 0:
                found = i
                break
        if found is None:
            return None
        out.append(found)
    return out


def verify_map(u, v, lam, mu, indices, floor=Q(17)):
    require(len(u) == len(v) and sum(u) == sum(v), "clock")
    require(carry(v) == lam * carry(u) + mu * det(u), "literal conjugacy")
    require(decode(carry(v), len(v), sum(v)) == tuple(v), "decoder")
    src, dst = prefix(u), prefix(v)
    require(len(indices) == len(dst), "complete guards")
    for (a, b), i in zip(dst, indices):
        c, d = src[i]
        slope, intercept = c - a * lam, d - a * mu - b
        require(slope >= 0 and floor * slope + intercept > 0, "strict guard")
        require(a * (floor * lam + mu) + b > 1, "positive nonunit target")


def literal_states(w, x, k=1, multiplier=3):
    require(isinstance(x, int), "integer anchor")
    out = [x]
    for e in w:
        require(x % 2 == 1, "odd source")
        z = multiplier * x + k
        require(z % 2**e == 0, "integer successor")
        x = z // 2**e
        require(x % 2 == 1, "exact exponent")
        out.append(x)
    return out
