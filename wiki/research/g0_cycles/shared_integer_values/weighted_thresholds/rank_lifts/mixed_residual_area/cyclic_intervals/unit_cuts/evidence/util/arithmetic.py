"""Literal rational rows and cyclic interval quotient predicates."""

from __future__ import annotations

from itertools import accumulate, product
from math import gcd


def cycle(word):
    K = len(word)
    D = (1 << sum(word)) - 3**K
    if D <= 0:
        return None
    n, s = (0, 0)
    for e in word:
        n = 3 * n + (1 << s)
        s += e
    g = gcd(n, D)
    z, q = ([n // g], D // g)
    for e in word[:-1]:
        v = 3 * z[-1] + q
        if not v % (1 << e) == 0:
            raise ValueError('Exact check: v % (1 << e) == 0')
        z.append(v >> e)
    if not 3 * z[-1] + q == (1 << word[-1]) * z[0]:
        raise ValueError('Exact check: 3 * z[-1] + q == (1 << word[-1]) * z[0]')
    if not all((x & 1 for x in z)):
        raise ValueError('Exact check: all((x & 1 for x in z))')
    if not gcd(q, 6) == 1:
        raise ValueError('Exact check: gcd(q, 6) == 1')
    return (z, q)


def gaps(z, q):
    x = sorted(z)
    return [(x[0] - 3 * q) // 2] + [(v - u - 2 * q) // 2 for u, v in zip(x, x[1:])]


def floors(a, q, mod):
    qi = pow(q, -1, mod)
    return all((n >= q * (n * qi % mod) for n in a))


def branch(a, q, d):
    i2, i3 = (pow(q, -1, 2 * d), pow(q, -1, 3 * d))
    ratio = None
    seen_v = seen_w = False
    for r in range(len(a)):
        s = 0
        for n in a[r:] + a[:r]:
            s += n
            v = 3 * (s - q * (s * i2 % (2 * d)))
            w = 2 * (s - q * (s * i3 % (3 * d)))
            seen_v |= bool(v)
            seen_w |= bool(w)
            if ratio is None and (v or w):
                ratio = (v, w)
            elif ratio is not None and v * ratio[1] != w * ratio[0]:
                return 'strict'
    if not seen_v or not seen_w:
        return 'zero'
    return 'central' if 2 * ratio[0] == 3 * ratio[1] else 'noncentral'


def zero_checks():
    a = [6] * 6
    counter = dict(
        a=a,
        S=sum(a),
        max_le_S_over_6=max(a) * 6 <= sum(a),
        scales={d: branch(a, 1, d) for d in [1, 2, 4, 8, 16]},
    )
    checked = 0
    for K in range(1, 5):
        for aa in product(range(7), repeat=K):
            S = sum(aa)
            if S < 3:
                continue
            dz = 1
            while 3 * dz <= S:
                dz *= 2
            sums = []
            for r in range(K):
                sums.extend(accumulate(aa[r:] + aa[:r]))
            if S < 2 * dz:
                dependent = not any(
                    (dz <= t < 3 * dz // 2 or 2 * dz <= t < 3 * dz for t in sums)
                )
            else:
                dependent = not any((dz <= t < 2 * dz for t in sums))
            if not dependent == (branch(list(aa), 1, dz // 2) != 'strict'):
                raise ValueError(
                    "Exact check: dependent == (branch(list(aa), 1, dz // 2) != 'strict')"
                )
            if 6 * max(aa) <= S:
                if not not dependent:
                    raise ValueError('Exact check: not dependent')
            checked += 1
    return dict(counter=counter, exact_proposition_checks=checked)


def cut_ok(a):
    s = a[0]
    for j in range(1, len(a)):
        if 2 * a[j] > j - 1 + s:
            return False
        s += a[j]
    return True


def shear_strict(a, d):
    bad = next((j for j, x in enumerate(a) if x % (6 * d)), None)
    vals = list(a)
    if bad is not None:
        i = (bad + 1) % len(a)
        vals.extend((a[i] + n * a[bad] for n in range(12 * d + 1)))
    rat = None
    for val in vals:
        v, w = (val // (2 * d), val // (3 * d))
        if rat is None and (v or w):
            rat = (v, w)
        elif rat is not None and v * rat[1] != w * rat[0]:
            return True
    return False


def controls():
    out = []
    for m, c, start in [
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 5, 19),
        (3, 5, 23),
        (3, 5, 187),
        (3, 5, 347),
        (3, 59, 217),
    ]:
        y = start
        ys = []
        es = []
        while y not in ys:
            ys.append(y)
            z = m * y + c
            e = (z & -z).bit_length() - 1
            es.append(e)
            y = z >> e
        if not y == start:
            raise ValueError('Exact check: y == start')
        x = sorted(ys)
        a = [(x[0] - 3) // 2] + [(v - u) // 2 - 1 for u, v in zip(x, x[1:])]
        dz = 1
        while 3 * dz <= sum(a):
            dz *= 2
        ds = [1, dz, 2 * dz]
        if not all((shear_strict(a, d) for d in ds)):
            raise ValueError('Exact check: all((shear_strict(a, d) for d in ds))')
        out.append(
            dict(
                m=m,
                c=c,
                source=ys,
                word=es,
                dz=dz,
                original_at_dz=branch(a, 1, dz),
                shear_scales=ds,
            )
        )
    return out
