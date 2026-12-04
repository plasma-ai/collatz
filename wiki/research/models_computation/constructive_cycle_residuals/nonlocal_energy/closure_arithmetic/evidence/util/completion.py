from checks import require

"""Complete two fixed native paths to a four-boundary balance exactly.

The two missing starting endpoints solve a factored hyperbola; all its factors
come from the four known endpoints and their differences. No ceiling on the
missing endpoints is used. Actual joining is checked afterward.
"""
from collections import Counter
from functools import lru_cache
from math import isqrt, prod, gcd
from sympy import factorint
from flows import verify


@lru_cache(maxsize=100000)
def factors(n):
    return tuple(((int(p), int(e)) for p, e in factorint(abs(n)).items()))


def factored_divisors(parts, cancel=1):
    ff = Counter()
    for n in parts:
        require(n, 'n')
        for p, e in factors(n):
            ff[p] += e
    for p, e in factors(cancel):
        ff[p] -= 2 * e
    require(all((e >= 0 for e in ff.values())), 'all((e >= 0 for e in ff.values()))')
    ds = [1]
    for p, e in ff.items():
        old = list(ds)
        power = 1
        for _ in range(e):
            power *= p
            ds.extend((d * power for d in old))
    return ds


def completions(a, b, c, d, kind, minimum=1, avoid_three=False):
    p = a * b
    q = c * d
    s = a + b
    t = c + d
    delta = s - t
    R = p - q
    diffs = (a - c, b - c, a - d, b - d)
    require(all(diffs), 'all(diffs)')
    if kind == 'Q01':
        p1 = (a + 1) * (b + 1)
        q1 = (c + 1) * (d + 1)
        F = q * p1 - p * q1
        G = q * (p1 - q1)
        B = q * (q1 * delta - (p1 - q1))
        parts = (c, d, c + 1, d + 1, *diffs)
    else:
        F = R
        G = -q * delta
        parts = (c, d, *diffs)
        B = q * (R - t * delta)
    if F:
        C = prod(parts)
        require(C == G * G + F * B, 'C == G * G + F * B')
        cancel = gcd(gcd(abs(F), abs(G)), abs(B))
        require(C % (cancel * cancel) == 0, 'C % (cancel * cancel) == 0')
        F //= cancel
        G //= cancel
        C //= cancel * cancel
        root = isqrt(abs(C))
        pairs = []
        for u in factored_divisors(parts, cancel):
            if u > root:
                continue
            for U, V in ((u, C // u), (-u, -C // u)):
                if (U - G) % F or (V - G) % F:
                    continue
                e, f = sorted(((U - G) // F, (V - G) // F))
                pairs.append((e, f))
    else:
        require(delta != 0, 'delta != 0')
        pairs = (
            (e, t - e)
            for e in range(minimum if minimum % 2 else minimum + 1, t // 2 + 1, 2)
        )
    for e, f in pairs:
        if (
            e < minimum
            or e >= f
            or any((n % 2 == 0 or (avoid_three and n % 3 == 0) for n in (e, f)))
        ):
            continue
        if p * e * f % q:
            continue
        endsum = e + f + delta
        endprod = p * e * f // q
        disc = endsum**2 - 4 * endprod
        if disc < 0:
            continue
        root = isqrt(disc)
        if root * root != disc or (endsum - root) % 2:
            continue
        g = (endsum - root) // 2
        h = (endsum + root) // 2
        if (
            g < minimum
            or g >= h
            or any((n % 2 == 0 or (avoid_three and n % 3 == 0) for n in (g, h)))
        ):
            continue
        aa = (a, b, e, f)
        bb = (c, d, g, h)
        if len(set(aa) | set(bb)) != 8:
            continue
        verify(aa, bb, kind)
        yield (aa, bb)
