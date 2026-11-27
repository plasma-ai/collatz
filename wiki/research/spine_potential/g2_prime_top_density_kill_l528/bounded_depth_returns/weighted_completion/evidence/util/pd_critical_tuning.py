"""Same-bank odd source tuning, with the complete original pair and all costs."""

from util.common import need
from fractions import Fraction as F
from math import gcd, log2
from util.finite_shadows import complete, v2
from util.selected_images import bank


def extend(ob, last):
    while len(ob['z']) <= last:
        t = len(ob['z']) - 1
        x = ob['xs'][-1]
        xx = (3 * x + 1) // 2 if x % 2 else x // 2
        oo = ob['O'][-1] + x % 2
        ee = 3 * ob['E'][-1] if x % 2 else ob['E'][-1] + 2**t
        ell = ob['ell'][-1]
        while 3 ** (ell + 1) * 2 ** (t + 1) <= 3**oo + ee:
            ell += 1
        while 3**ell * 2 ** (t + 1) > 3**oo + ee:
            ell -= 1
        ob['xs'].append(xx)
        ob['z'].append(xx + 1)
        ob['O'].append(oo)
        ob['E'].append(ee)
        ob['ell'].append(ell)
    high = None
    ob['pd'] = set()
    for t in reversed(range(len(ob['z']))):
        score = 3 * v2(ob['z'][t]) - 2 * t
        if high is None or score >= high:
            ob['pd'].add(t)
            high = score
    need(ob['xs'][-1] == 1, "ob['xs'][-1] == 1")


def full_pair(ob, coeff, T):
    aa = bb = 0
    for t, g in coeff.items():
        level = ob['ell'][t]
        modulus = 3**level
        r = ob['z'][t] % modulus
        const, rem = divmod(ob['E'][t] - 2**t * r, modulus)
        need(rem == 0, 'rem == 0')
        aa += g * 3 ** (ob['O'][t] - level) * 2 ** (T - t)
        bb += g * const * 2 ** (T - t)
    return (aa, bb)


def run():
    ob = complete(27)
    extend(ob, 160)
    old = sorted((t for t in ob['pd'] if 3 <= t < 40))
    z0 = ob['z'][0]
    k = [a - b for a, b in zip(ob['O'], ob['ell'])]
    j, T = (70, 72)
    out = []
    for m in (4, 8, 12, 16):
        selected = bank(ob, old, m, 0)
        need(int(selected['d']) == 1, "int(selected['d']) == 1")
        coeff = {t: 3 * int(g) for t, g in zip(old, selected['image_lifts'][0])}
        code = lambda t: [
            (ob['z'][t + s] // 3 ** ob['ell'][t + s], k[t + s] - k[t])
            for s in range(m + 2)
        ]
        need(code(j) == code(T), 'code(j) == code(T)')
        need(
            j in ob['pd'] and T in ob['pd'] and (min(k[j], k[T]) >= 1),
            "j in ob['pd'] and T in ob['pd'] and (min(k[j], k[T]) >= 1)",
        )
        C = 3 ** k[T] - 2 ** (T - j) * 3 ** k[j]
        need(C % 2 and C % 3 == 0 and (C != 0), 'C % 2 and C % 3 == 0 and (C != 0)')
        A0, B0 = full_pair(ob, coeff, T)
        need(
            A0 % 6 == 0 and A0 * z0 + B0 == 3 * 2 ** (T + m),
            'A0 % 6 == 0 and A0 * z0 + B0 == 3 * 2 ** (T + m)',
        )
        a0, c = (A0 // 3, C // 3)
        value = 2 ** (T + m)
        target = F(value - z0 * a0, z0 * c)
        ll = (target - 1) // 2
        candidates = [1 + 2 * ll, 1 + 2 * (ll + 1)]
        n = min(
            candidates,
            key=lambda nn: abs(a0 + nn * c) + abs(value - z0 * (a0 + nn * c)),
        )
        coeff[j] = -n
        coeff[T] = n
        A, B = full_pair(ob, coeff, T)
        g = gcd(A, B)
        a, b = (A // g, B // g)
        need(
            A == A0 + n * C and B == B0 - z0 * n * C,
            'A == A0 + n * C and B == B0 - z0 * n * C',
        )
        need(g == 3 and a % 2, 'g == 3 and a % 2')
        need(
            a * z0 + b == value and v2(a * z0 + b) == T + m,
            'a * z0 + b == value and v2(a * z0 + b) == T + m',
        )
        starts = sorted((t for t in ob['pd'] if old[0] <= t <= T))
        omega = [max((k[t + s] - k[t] for t in starts)) for s in range(m + 2)]
        N = []
        for s in range(m + 2):
            N.append(
                sum(
                    (
                        coeff.get(t, 0)
                        * 3 ** (omega[s] - k[t + s] + k[t])
                        * (ob['z'][t + s] // 3 ** ob['ell'][t + s])
                        for t in starts
                    )
                )
            )
        delta = [
            2 * N[s + 1] - 3 ** (omega[s + 1] - omega[s]) * N[s] for s in range(m + 1)
        ]
        need(
            sum(coeff.values()) == 0 and all((d == 0 for d in delta[:m])),
            'sum(coeff.values()) == 0 and all((d == 0 for d in delta[:m]))',
        )
        need(delta[m] % 2 and N[0] == 3 * 2**m, 'delta[m] % 2 and N[0] == 3 * 2 ** m')
        height = abs(a) + abs(b)
        need(
            F(value, z0) <= height <= F(value, z0) + (z0 + 1) * abs(c),
            'F(value, z0) <= height <= F(value, z0) + (z0 + 1) * abs(c)',
        )
        need(abs(c) < 2**T, 'abs(c) < 2 ** T')
        cost = sum((abs(x) for x in coeff.values()))
        row = dict(
            m=m,
            T=T,
            j=j,
            z0=z0,
            C=C,
            n=n,
            coefficient_l1=cost,
            coefficients={str(t): v for t, v in coeff.items()},
            content=g,
            primitive=[a, b],
            height=height,
            precision=T + m,
            ceiling_gap=log2(F(z0 * height, value)),
            exact_height_bound=str(F(value, z0) + (z0 + 1) * abs(c)),
        )
        out.append(row)
    return out
