"""Exact odd-next/source images, with explicit lifts on completed pd banks.

No floating-point decisions, unbounded orbit search, or optimizer inference.
The image is computed in (q,A), where N_0=2^m q and the complete
evaluation is 2^(T+m) q.  Odd q selects the exact valuation class.
"""

from __future__ import annotations

from math import gcd

from flint import fmpz_mat
from util.finite_shadows import complete, need, v2
from util.literal_banks import int_kernel


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)))


def bank(ob, starts, m, h):
    n = len(starts)
    need(all(t in ob['pd'] for t in starts), 'original global pd support')
    k = [o - a for o, a in zip(ob['O'], ob['ell'])]
    omega = [max(k[t + s] - k[t] for t in starts) for s in range(m + 2)]
    rows = []
    for s in range(m + 2):
        row = []
        for t in starts:
            J = ob['ell'][t + s] - h
            need(0 <= J <= ob['O'][t + s], 'available original residue level')
            row.append(3 ** (omega[s] - k[t + s] + k[t]) * (ob['z'][t + s] // 3**J))
        rows.append(row)
    delta = [
        [
            2 * b - 3 ** (omega[s + 1] - omega[s]) * a
            for a, b in zip(rows[s], rows[s + 1])
        ]
        for s in range(m + 1)
    ]
    K = int_kernel([[1] * n] + delta[:m], n)
    T = max(starts)
    S = T + m
    sources = [3 ** (h + k[t]) * 2 ** (T - t) for t in starts]
    values = [dot(g, rows[0]) for g in K]
    need(all(N % 2**m == 0 for N in values), 'full initial value divisibility')
    image = [[N // 2**m, dot(g, sources)] for g, N in zip(K, values)]
    for g, (q, A) in zip(K, image):
        need((dot(g, delta[m]) - q) % 2 == 0, 'odd-next is exactly odd q')
        B = 2**S * q - A * ob['z'][0]
        BB = 0
        for gg, t in zip(g, starts):
            J = ob['ell'][t] - h
            r = ob['z'][t] % 3**J
            need((ob['E'][t] - 2**t * r) % 3**J == 0, 'integral constant')
            BB += gg * ((ob['E'][t] - 2**t * r) // 3**J) * 2 ** (T - t)
        need(BB == B, 'independently rebuilt full constant')
    out = dict(
        seed=str(ob['z'][0] - 1),
        starts=starts,
        m=m,
        h=h,
        S=S,
        kernel_rank=len(K),
        image_rank=fmpz_mat(image).rank(),
    )
    if out['image_rank'] != 2:
        out['image'] = [[str(a) for a in r] for r in image]
        primitive = set()
        for q, A in image:
            B = 2**S * q - A * ob['z'][0]
            g = gcd(A, B)
            if not g:
                continue
            a, b = (A // g, B // g)
            if a < 0 or (a == 0 and b < 0):
                a, b = (-a, -b)
            primitive.add((a, b))
        if out['image_rank'] == 1:
            need(
                len(primitive) == 1,
                'rank-one image has one complete primitive direction',
            )
            a, b = next(iter(primitive))
            out['rank_one_primitive'] = [str(a), str(b)]
            out['rank_one_precision'] = (
                v2(a * ob['z'][0] + b) if a * ob['z'][0] + b else None
            )
            out['odd_next'] = bool(gcd(*(q for q, A in image)) % 2)
        return out
    H, U = fmpz_mat(image).hnf(transform=True)
    d, a, c = (int(H[0, 0]), int(H[0, 1]), int(H[1, 1]))
    need(d > 0 and c > 0 and (int(H[1, 0]) == 0), 'triangular image basis')
    lifts = [
        [sum(int(U[i, j]) * K[j][v] for j in range(len(K))) for v in range(n)]
        for i in (0, 1)
    ]
    need(
        [(dot(g, rows[0]) // 2**m, dot(g, sources)) for g in lifts] == [(d, a), (0, c)],
        'full exact image lifts',
    )
    out.update(
        d=str(d),
        a=str(a),
        c=str(c),
        v2_d=v2(d),
        v2_a=v2(a) if a else None,
        v2_c=v2(c),
        odd_next=bool(d % 2),
        image_lifts=[[str(x) for x in g] for g in lifts],
    )
    if not d % 2:
        return out
    beta = min(v2(a) if a else v2(c), v2(c))
    out.update(
        max_primitive_precision=max(0, S - beta),
        min_source_v2=beta,
        extra_dyadic_congruence_bits=max(0, v2(c) - beta),
    )
    witnesses = []
    for y in (0, 1):
        g = [x + y * z for x, z in zip(*lifts)]
        A, q = (dot(g, sources), dot(g, rows[0]) // 2**m)
        B = 2**S * q - A * ob['z'][0]
        content = gcd(A, B)
        ev = A // content * ob['z'][0] + B // content
        prec = v2(ev)
        need(prec == max(0, S - (v2(A) if A else S)), 'complete precision formula')
        witnesses.append(
            dict(
                y=y,
                q=str(q),
                source=str(A),
                content=str(content),
                primitive=[str(A // content), str(B // content)],
                precision=prec,
            )
        )
    need(
        max(w['precision'] for w in witnesses) == out['max_primitive_precision'],
        'maximum precision is attained by the two explicit lifts',
    )
    out['witnesses'] = witnesses
    checked = 0
    for q in range(-15, 16, 2):
        for A in range(-20, 21):
            defect = d * A - a * q
            odd_lift_exists = defect % 2 ** v2(c) == 0
            from fractions import Fraction as F

            x = F(q, d)
            y = F(defect, d * c)
            need(
                odd_lift_exists == (x.denominator % 2 == 1 and y.denominator % 2 == 1),
                'odd saturation iff retained dyadic congruence',
            )
            if odd_lift_exists:
                mult = (
                    x.denominator * y.denominator // gcd(x.denominator, y.denominator)
                )
                gg = [int(mult * x) * v + int(mult * y) * w for v, w in zip(*lifts)]
                need(
                    mult % 2 == 1
                    and dot(gg, sources) == mult * A
                    and (dot(gg, rows[0]) == 2**m * mult * q),
                    'odd lift with both coefficients',
                )
            checked += 1
    out['odd_saturation_cases'] = checked
    return out


def abstract_tests():
    from fractions import Fraction as F

    count = 0
    for S in (2, 5, 9):
        for d in (1, 3, 5):
            for a in (0, 1, 2, 4, 6, 12):
                for c in (1, 2, 4, 8, 12, 24):
                    beta = min(v2(a) if a else v2(c), v2(c))
                    attained = []
                    for x in (-3, -1, 1, 3):
                        for y in range(-3, 4):
                            q, A = (d * x, a * x + c * y)
                            B = 2**S * q - 28 * A
                            g = gcd(A, B)
                            precision = v2(A // g * 28 + B // g)
                            need(
                                precision == max(0, S - (v2(A) if A else S)),
                                'complete abstract primitive precision',
                            )
                            need(
                                precision <= max(0, S - beta),
                                'abstract maximal precision bound',
                            )
                            attained.append(precision)
                    need(
                        max(attained) == max(0, S - beta),
                        'abstract maximal precision attained',
                    )
                    for q in (-3, -1, 1, 3):
                        for A in range(-5, 6):
                            x, y = (F(q, d), F(d * A - a * q, d * c))
                            need(
                                ((d * A - a * q) % 2 ** v2(c) == 0)
                                == (x.denominator % 2 == 1 and y.denominator % 2 == 1),
                                'nontrivial dyadic odd-saturation congruences',
                            )
                    count += 1
    return count


def run():
    abstract_count = abstract_tests()
    ob = complete(1980976057694848447)
    out = []
    for m, h in ((2, 6), (4, 6), (4, 30), (5, 6)):
        n = 2 * m + 2
        out.append(bank(ob, list(range(384 - n, 384)), m, h))
    out.append(bank(complete(2**300 - 1), list(range(290, 300)), 4, 6))
    return dict(banks=out, abstract_count=abstract_count)
