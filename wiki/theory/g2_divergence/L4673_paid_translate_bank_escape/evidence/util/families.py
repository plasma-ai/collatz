"""Exact local attacks on the original-source continuation bridge.

All fixtures retain their originals and complete D; finite
prefixes are not asserted to realize a divergent integer orbit.
"""

from support import require, OUTPUT, ASSETS
from fractions import Fraction as F
from pathlib import Path
import itertools
import json
import sys
from core import T, d, D, E, seed, depthword, word, Jless, A, BETA


def tq(x, p=3, c=1):
    require(x.denominator % 2, 'families: check 17')
    return (p * x + c) / 2 if x.numerator % 2 else x / 2


def orbit_cycle(x, limit=10000, p=3, c=1):
    seen, vals, bits = ({}, [], [])
    for t in range(limit):
        if x in seen:
            j = seen[x]
            return (vals[:j], bits[:j], vals[j:], bits[j:])
        seen[x] = t
        vals.append(x)
        bits.append(x.numerator % 2)
        x = tq(x, p, c)
    return None


def inverse_word(x, w):
    for bit in reversed(w):
        x = (2 * x - 1) / 3 if bit else 2 * x
    return x


def lift(w, ternary=0, extra=20):
    odd = sum(w)
    c = ((5 * 3**odd + 1) ** 3).bit_length() // 2 + 2
    complete = w + [0] * c
    modulus = 2 ** len(complete)
    base = seed(complete)
    h = next((h for h in (1, 2, 3) if (base + h * modulus) % 3 == ternary))
    n = base + h * modulus
    require(
        word(n, len(complete)) == complete and n % 3 == ternary, 'families: check 52'
    )
    y = n
    for bit in complete:
        y = T(y)
    require(y < 5 * 3**odd, 'families: check 55')
    require((y + 1) ** 3 < 2 ** (2 * len(complete)), 'families: check 56')
    return n


def pair(n, a, b, length, shift=0):
    yq = a * (n + 1) + b - 1
    require(yq.denominator == 1 and yq > 0, 'families: check 62')
    y0 = int(yq)
    m = y0
    for _ in range(shift):
        m = T(m)
    require(m > 0 and Jless(m, n), 'families: check 67')
    x, y, delta, bt = (n, y0, 0, b)
    lo, hi, bmax, floor = (0, 0, abs(b), True)
    trace = []
    for t in range(length + 1):
        require(y + 1 == a * F(3) ** delta * (x + 1) + bt, 'families: check 72')
        lo, hi, bmax = (min(lo, delta), max(hi, delta), max(bmax, abs(bt)))
        floor &= not Jless(x, n)
        trace.append((delta, str(bt)))
        ex, ey = (x % 2, y % 2)
        an = a * F(3) ** (delta + ey - ex)
        bt = (F(3) ** ey * bt + 1 - ey - an * (1 - ex)) / 2
        x, y, delta = (T(x), T(y), delta + ey - ex)
    return dict(
        n=str(n),
        source=str(m),
        y0=str(y0),
        Dn=D(n),
        Dm=D(m),
        depth_n=d(n),
        depth_m=d(m),
        delta_range=[lo, hi],
        bmax=str(bmax),
        original_J_floor=floor,
        final_state=trace[-1],
    )


def payment_guards():
    rows = [
        ((2, 3, 2), 0, 2),
        ((2, 4, 2), 1, 2),
        ((3, 2, 3), 1, 3),
        ((3, 3, 2, 3), 4, 4),
        ((4, 2, 3), 2, 3),
        ((4, 3, 2, 3), 5, 4),
    ]
    out = []
    for depths, shift, lower_depth in rows:
        w = depthword([(dd, 1) for dd in depths])
        residue, modulus = (seed(w), 2 ** len(w))
        n = residue or modulus
        h = A * (n + 1) + BETA[depths[0]] - 1
        require(h.denominator == 1, 'families: check 97')
        m = int(h)
        for _ in range(shift):
            m = T(m)
        out.append(
            dict(
                depths=depths,
                shift=shift,
                residue=residue,
                modulus=modulus,
                source_at_residue=m,
                dm=d(m),
            )
        )
        for j in (0, 1, 2, 3, 17, 2**30):
            nn = n + modulus * j
            mm = A * (nn + 1) + BETA[depths[0]] - 1
            require(mm.denominator == 1, 'families: check 106')
            mm = int(mm)
            for _ in range(shift):
                mm = T(mm)
            require(
                mm > 0 and mm < nn and (d(mm) >= lower_depth) and Jless(mm, nn),
                'families: check 110',
            )
    failures = []
    for depths, shift in [
        ((2, 3), 0),
        ((2, 4), 1),
        ((3, 2), 1),
        ((3, 3, 2), 4),
        ((4, 2), 2),
        ((4, 3, 2), 5),
    ]:
        w = depthword([(dd, 1) for dd in depths])
        for j in range(32):
            n = seed(w) + 2 ** len(w) * j
            yq = A * (n + 1) + BETA[depths[0]] - 1
            require(yq.denominator == 1, 'families: check 119')
            y = int(yq)
            for _ in range(shift):
                y = T(y)
            if y > 0 and (not Jless(y, n)):
                failures.append(
                    dict(depths=depths, n=n, m=y, dn=d(n), dm=d(y), paid=False)
                )
                break
    exact = []
    for aa, bb, k, h in [
        (43, -137, 6, 2),
        (43, -137, 7, 2),
        (43, -141, 7, 3),
        (387, -821, 10, 4),
        (129, -239, 8, 3),
        (1161, -1255, 11, 4),
    ]:
        modulus = 2 ** (k + h)
        residue = -(bb + 2**k) * pow(aa, -1, modulus) % modulus
        nn = residue
        mm = (aa * nn + bb) // 2**k
        require(
            mm > 0 and mm < nn and (d(mm) >= h) and Jless(mm, nn), 'families: check 134'
        )
        exact.append(
            dict(
                a=aa,
                b=bb,
                k=k,
                h=h,
                residue=residue,
                modulus=modulus,
                input_bits=''.join(map(str, word(nn, k + h))),
                m=mm,
            )
        )
    require(d(137) == 1 and Jless(137, 411), 'families: check 137')
    return dict(rows=out, exact_guards=exact, omitted_lookahead=failures)


FILTERS = [
    ('43', F(43, 64), F(-5, 4), 2),
    ('23', F(23, 32), F(-1, 2), 0),
    ('17_acquired', F(1377, 1024), F(-103, 64), 1),
]


def product_search():
    tail = F(-19, 11)
    for count in range(1, 5):
        for middle in itertools.product((2, 3, 4, 5), repeat=count):
            depths = (4, 2, 3, 2) + middle
            w = depthword([(dd, 1) for dd in depths])
            nstar = inverse_word(tail, w)
            cycles = []
            for name, a, b, shift in FILTERS:
                ystar = a * (nstar + 1) + b - 1
                cyc = orbit_cycle(ystar)
                if cyc is None:
                    break
                _, pref, vals, bits = cyc
                rho = F(sum(bits), len(bits))
                if rho == F(3, 4):
                    break
                cycles.append(
                    dict(
                        name=name,
                        source_shadow=str(ystar),
                        transient=''.join(map(str, pref)),
                        cycle=[str(v) for v in vals],
                        bits=''.join(map(str, bits)),
                        rho=str(rho),
                    )
                )
            if len(cycles) == len(FILTERS):
                return dict(depths=depths, nstar=str(nstar), cycles=cycles)
    return None


def product_fixtures(spec):
    out = []
    depths = spec['depths']
    for r in (4, 12, 32, 80, 160):
        w = depthword([(dd, 1) for dd in depths] + [(3, 1)] * r)
        for mod3 in (0, 1):
            n = lift(w, mod3)
            cases = []
            for name, a, b, shift in FILTERS:
                case = pair(n, a, b, len(w) - 8, shift)
                case['filter'] = name
                cases.append(case)
            out.append(dict(r=r, mod3=mod3, cases=cases))
    return out


def signed_quinary():
    out = []
    for p, c, seeds in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        for x in seeds:
            cy = orbit_cycle(F(x), p=p, c=c)
            require(cy is not None, 'families: check 196')
            pref, pb, vals, bits = cy
            out.append(
                dict(
                    p=p,
                    c=c,
                    start=x,
                    transient=[str(v) for v in pref],
                    cycle=[str(v) for v in vals],
                    bits=''.join(map(str, bits)),
                )
            )
    for n in range(1, 101):
        z = 3 * n + 1
        tn = (5 * n + 1) // 2 if n % 2 else n // 2
        require(
            3 * tn + 1 == (5 * z // 2 if n % 2 else (z + 1) // 2), 'families: check 205'
        )
    native_five_deposit = F(43, 64) * 4 + 8 * F(-15, 8) - 25 * F(-29, 16)
    require(
        native_five_deposit == 33 and native_five_deposit != 4, 'families: check 207'
    )
    return out


if __name__ == '__main__':
    guards = payment_guards()
    spec = product_search()
    require(spec is not None, 'families: check 214')
    fixtures = product_fixtures(spec)
    result = dict(
        guards=guards, product=spec, fixtures=fixtures, controls=signed_quinary()
    )
    (OUTPUT / 'families.json').write_text(json.dumps(result, indent=2) + '\n')
    print('payment guards', guards)
    print('product escape', spec)
    for f in fixtures:
        print(
            'r',
            f['r'],
            'mod3',
            f['mod3'],
            [
                (c['filter'], c['Dn'], c['Dm'], c['delta_range'], c['original_J_floor'])
                for c in f['cases']
            ],
        )
    print('controls', result['controls'])
