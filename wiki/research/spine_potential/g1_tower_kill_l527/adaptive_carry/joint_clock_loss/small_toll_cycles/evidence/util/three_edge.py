"""Bank-unbounded three-edge closure search; all bounds are explicit."""

from itertools import product
from math import gcd
from core import canonical, check_cycle, compare, from_key, require


def search(q, sign, E, T):
    tolls = [c for c in range(1, T + 1) if gcd(c, 2 * q) == 1]
    qs = [q**d for d in range(3 * E + 1)]
    twos = [1 << k for k in range(3 * E + 1)]
    best = {h: None for h in range(1, 5)}
    nonconstant = {h: None for h in range(1, 5)}
    counts = dict(
        exponent_tuples=0,
        wrong_sign=0,
        positivity_bound_excluded=0,
        coefficient_pairs=0,
        integer_cycles=0,
    )
    h_counts = {h: 0 for h in range(1, 5)}
    max_bank = 0
    for d0, d1, d2 in product(range(1, E + 1), repeat=3):
        a, b, c = qs[d0], qs[d1], qs[d2]
        qtotal = qs[d0 + d1 + d2]
        for k0, k1, k2 in product(range(1, E + 1), repeat=3):
            counts['exponent_tuples'] += 1
            delta = sign * (twos[k0 + k1 + k2] - qtotal)
            if delta <= 0:
                counts['wrong_sign'] += 1
                continue
            x, y, z = twos[k0], twos[k1], twos[k2]
            max_numerators = (
                T * (b * c + x * c + x * y),
                T * (c * a + y * a + y * z),
                T * (a * b + z * b + z * x),
            )
            if delta > min(max_numerators):
                counts['positivity_bound_excluded'] += 1
                continue
            inv = pow(x * y, -1, delta) if delta > 1 else 0
            r0 = (-b * c * inv) % delta
            r1 = (-x * c * inv) % delta
            hmax = min(4, d0, d1, d2, k0, k1, k2)
            for c0 in tolls:
                for c1 in tolls:
                    counts['coefficient_pairs'] += 1
                    residue = (r0 * c0 + r1 * c1) % delta
                    if residue == 0:
                        residue = delta
                    for c2 in range(residue, T + 1, delta):
                        if gcd(c2, 2 * q) != 1:
                            continue
                        numerator = b * c * c0 + x * c * c1 + x * y * c2
                        require(numerator % delta == 0, 'three-edge closure numerator')
                        m0 = numerator // delta
                        v1 = a * m0 + sign * c0
                        require(v1 % x == 0, 'three-edge first divisibility')
                        m1 = v1 // x
                        v2 = b * m1 + sign * c1
                        require(v2 % y == 0, 'three-edge second divisibility')
                        m2 = v2 // y
                        require(
                            c * m2 + sign * c2 == z * m0, 'three-edge final equality'
                        )
                        if min(m0, m1, m2) <= 0 or any(
                            gcd(m, 2 * q) != 1 for m in (m0, m1, m2)
                        ):
                            continue
                        counts['integer_cycles'] += 1
                        max_bank = max(max_bank, m0, m1, m2)
                        edges = [
                            dict(m=m0, n=m1, D=d0, K=k0, C=c0),
                            dict(m=m1, n=m2, D=d1, K=k1, C=c1),
                            dict(m=m2, n=m0, D=d2, K=k2, C=c2),
                        ]
                        k = k0 + k1 + k2
                        p = c0 * c1 * c2
                        rec = (k, p, canonical(edges))
                        for h in range(1, hmax + 1):
                            h_counts[h] += 1
                            old = best[h]
                            if old is None or compare(k, p, old[0], old[1]) > 0:
                                best[h] = rec
                            if len({m0, m1, m2}) > 1:
                                old = nonconstant[h]
                                if old is None or compare(k, p, old[0], old[1]) > 0:
                                    nonconstant[h] = rec
    rows = []
    for h in range(1, 5):
        row = dict(E=E, C=T, h=h, t=3, ordered_integer_cycles=h_counts[h])
        for label, recs in [('maximum', best), ('nonconstant_maximum', nonconstant)]:
            rec = recs[h]
            if rec is not None:
                edges = from_key(rec[2])
                row[label] = check_cycle(edges, q, sign, h=h)
                row[label]['edges'] = edges
        rows.append(row)
    return dict(
        q=q,
        sign=sign,
        modulus=2 * q,
        E=E,
        C=T,
        counts=counts,
        max_bank=max_bank,
        rows=rows,
    )
