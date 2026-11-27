"""Exact first tests of the mixed-index junction, without floating screens.

For J=2H+1 and X>=2, (2X-1)^H <= V_J(X) < (2X)^H.
Consequently floor(V_J(X)^(1/H))=2X-1. This gives an exact inverse.
Outputs and tests are exploratory author evidence, not universal exclusion.
"""

from math import gcd
from gmpy2 import mpz, iroot


def uv(h, x):
    a, b = mpz(0), mpz(1)
    for _ in range(h):
        a, b = b, 2 * x * b - a
    return a, b


def w(j, x):
    a, b = uv((j - 1) // 2, x)
    return a + b


def v(j, x):
    a, b = uv((j - 1) // 2, x)
    return b - a


def recover(j, target):
    root = iroot(target, (j - 1) // 2)[0]
    if root % 2 == 0:
        return None
    return (root + 1) // 2


def check(ok, data):
    if not ok:
        raise AssertionError(data)


def run(bound=1001):
    indices = [j for j in range(5, bound + 1, 2) if j % 3]
    out = dict(
        bound=bound,
        root_checks=0,
        M_candidates=0,
        P_candidates=0,
        integer_power_candidates=0,
        exact_hits=[],
        primitive_overlap=[],
    )
    for x in range(2, 101):
        for j in range(5, 102, 2):
            z = v(j, mpz(x))
            check(
                (2 * x - 1) ** ((j - 1) // 2) <= z < (2 * x) ** ((j - 1) // 2), (j, x)
            )
            check(recover(j, z) == x, (j, x))
            out['root_checks'] += 1

    def test(j, J, u, vin, left, right, meta):
        numerator = left * w(j, mpz(6 * u + 1))
        if numerator % right:
            return
        target = numerator // right
        xp = recover(J, target)
        if xp is None or (xp + 1) % vin:
            return
        q = (xp + 1) // vin
        if q < 4 or q & (q - 1):
            return
        ap = int(q.bit_length()) - 2
        out['integer_power_candidates'] += 1
        if v(J, xp) == target:
            out['exact_hits'].append(
                dict(meta, j=j, J=J, a=ap, input=str(u), incoming_output=str(vin))
            )

    # Complete declared boxes: no numerical exclusion is used.
    for j in indices:
        for J in indices:
            H = (J - 1) // 2
            d = abs(j - (-1) ** H * J)
            if not d:
                continue
            for u in range(5, d // 2 + 1, 2):
                if u % 3 and d % (2 * u) == 0:
                    out['M_candidates'] += 1
                    test(j, J, u, u, 1, 1, dict(type='M', u=u))
    for g in range(5, bound + 1, 2):
        if not g % 3:
            continue
        for s in range(1, 10, 2):
            for r in range(1, 10, 2):
                if r == s or gcd(r, s) != 1:
                    continue
                gs, gr = g**s, g**r
                e = g ** (abs(r - s) // 2)
                for j in indices:
                    if r > s and j % e:
                        continue
                    for J in indices:
                        if s > r and J % e:
                            continue
                        if g > max(j, J):
                            continue
                        sign = (-1) ** ((J - 1) // 2)
                        if r > s:
                            if (j - sign * J * e) % gs:
                                continue
                            left, right = 1, e
                        else:
                            if (sign * J - j * e) % gr:
                                continue
                            left, right = e, 1
                        out['P_candidates'] += 1
                        test(j, J, gs, gr, left, right, dict(type='P', g=g, r=r, s=s))

    # Test whether common lost primes can be primitive at unequal indices.
    # Exact divisibility at smaller odd indices certifies first occurrence.
    primes = [
        p for p in range(5, 2000, 2) if all(p % d for d in range(2, int(p**0.5) + 1))
    ]
    for g in (5, 7, 11, 13, 17, 19, 23, 25, 29, 31):
        for s, r in ((1, 3), (3, 1), (1, 5), (5, 1)):
            for ap in range(1, 7):
                # Previous fundamental candidate must be a positive odd 3-free input.
                previous, rem = divmod(2**ap * g**r - 1, 3)
                if rem or previous % 2 == 0 or previous % 3 == 0:
                    continue
                x, y = mpz(6 * g**s + 1), mpz(2 ** (ap + 1) * g**r - 1)
                iw = {}
                iv = {}
                for j in range(1, 80, 2):
                    a, b = w(j, x), v(j, y)
                    for p in primes:
                        if g % p == 0 or j % p == 0:
                            continue
                        if a % p == 0 and p not in iw:
                            iw[p] = j
                        if b % p == 0 and p not in iv:
                            iv[p] = j
                for p in sorted(iw.keys() & iv.keys()):
                    j, J = iw[p], iv[p]
                    if j >= 5 and J >= 5 and j % 3 and J % 3 and j != J:
                        out['primitive_overlap'].append(
                            dict(g=g, s=s, r=r, a=ap, p=p, j=j, J=J, previous=previous)
                        )
                        if len(out['primitive_overlap']) >= 12:
                            break
                if len(out['primitive_overlap']) >= 12:
                    break
            if len(out['primitive_overlap']) >= 12:
                break
        if len(out['primitive_overlap']) >= 12:
            break
    return out
