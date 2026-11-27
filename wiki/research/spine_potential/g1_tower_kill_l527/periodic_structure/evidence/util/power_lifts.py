"""Exact first tests of polynomial norms and positive full-power lifts.

No orbit census: the input is the repunit coefficient polynomial at a
specified exponent. The output separates polynomial divisibility, prime
valuation, unit-coefficient matching, and coefficient height.
"""

from __future__ import annotations

import json
from pathlib import Path

from checks import check

OUT = Path(__file__).resolve().parent.parent / 'output'


def vp(x, p):
    check(x, 'x')
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def lucas(k, s, c):
    a, b = (2, s)
    for j in range(k):
        if j == 0:
            continue
        a, b = (b, s * b - c * a)
    return 2 if k == 0 else b


def s1_for(q, e):
    if q == 3:
        return (-1) ** (e + 1)
    check(q == 5 and e % 2 == 0, 'q == 5 and e % 2 == 0')
    return (-1) ** (e // 2 + 1)


def norm_test():
    counts = {'cases': 0, 'three_valuation_cases': 0, 'unit_matches': 0}
    examples = []
    matching = []
    for q, s in [(3, 1), (3, -1), (5, 1)]:
        for e in range(1, 33):
            if q == 5 and e % 2:
                continue
            x = 1 << e
            s2 = s * s1_for(q, e)
            for v in range(1, 65):
                F = 2 * v * x * x - s * x + s2
                for k in range(2, 13):
                    L = lucas(k, s, 2 * v * s2)
                    R = (2 * v) ** k * x ** (2 * k) - L * x**k + s2**k
                    check(R % F == 0, 'R % F == 0')
                    check(L % 2, 'L % 2')
                    counts['cases'] += 1
                    if q == 3 and v % 3 and (F % 9 == 0):
                        check(
                            vp(R, 3) == vp(F, 3) + 2 * vp(k, 3),
                            'vp(R, 3) == vp(F, 3) + 2 * vp(k, 3)',
                        )
                        counts['three_valuation_cases'] += 1
                    same_sign_match = s == L and s2**k == s * s1_for(q, k * e)
                    if same_sign_match:
                        counts['unit_matches'] += 1
                        if len(matching) < 12:
                            matching.append(dict(q=q, s=s, e=e, v=v, k=k))
                    if (q, s, e, v) in [(3, -1, 1, 1), (5, 1, 2, 4)] and k in (
                        2,
                        3,
                        4,
                        9,
                    ):
                        examples.append(
                            dict(
                                q=q,
                                s=s,
                                e=e,
                                v=v,
                                k=k,
                                old_val=vp(F, q),
                                norm_val=vp(R, q),
                                L=L,
                                unit_match=same_sign_match,
                            )
                        )
    return dict(counts=counts, matches=matching, controls=examples)


def full_power_lift(q, s, e, v, k):
    x = 1 << e
    F = 2 * v * x * x - s * x + s * s1_for(q, e)
    ep = k * e
    xp = x**k
    s2p = s * s1_for(q, ep)
    modulus = 2 * xp * xp
    G = (s2p - s * xp) * pow(pow(F, k, modulus), -1, modulus) % modulus
    check(0 < G < modulus, '0 < G < modulus')
    numerator = G * F**k + s * xp - s2p
    check(numerator % modulus == 0, 'numerator % modulus == 0')
    vnew = numerator // modulus
    check(vnew > 0, 'vnew > 0')
    Fnew = 2 * vnew * xp * xp - s * xp + s2p
    check(Fnew == G * F**k, 'Fnew == G * F ** k')
    return (G, vnew, F, Fnew)


def square_formula_checks():
    count = 0
    for e in range(6, 15):
        x = 1 << e
        eps = (-1) ** (e + 1)
        for v in range(1, 2 * x + 1):
            G, vnew, F, Fnew = full_power_lift(3, 1, e, v, 2)
            g = -1 - 2 * eps * x - (4 - 4 * v * eps) * x * x - (6 * eps - 12 * v) * x**3
            check((G - g) % x**4 == 0, '(G - g) % x ** 4 == 0')
            check(G % x == x - 1, 'G % x == x - 1')
            if 24 * v < x:
                check(x**3 <= g < x**4, 'x ** 3 <= g < x ** 4')
                check(x**3 <= G, 'G >= x ** 3')
            else:
                check(1152 * v * v * G >= x**3, '1152 * v * v * G >= x ** 3')
            check(2304 * vnew >= x**3, '2304 * vnew >= x ** 3')
            count += 1
    check(
        2**256 > 2304 * 1081 * (8 * 256) ** 14,
        '2 ** 256 > 2304 * 1081 * (8 * 256) ** 14',
    )
    check(257**14 < 2 * 256**14, '257 ** 14 < 2 * 256 ** 14')
    check(
        3**16 >= 16**4 and 17**4 < 3 * 16**4,
        '3 ** 16 >= 16 ** 4 and 17 ** 4 < 3 * 16 ** 4',
    )
    return count


def lift_height_test():
    rows = []
    for e in (4, 6, 8, 10, 12, 14):
        x = 1 << e
        for k in (2, 3, 4):
            best = None
            cases = 0
            for v in range(1, x + 1):
                F = 2 * v * x * x - x + (-1) ** (e + 1)
                if v % 3 == 0 or F % 9:
                    continue
                G, w, _, Fn = full_power_lift(3, 1, e, v, k)
                cases += 1
                if best is None or w < best['vnew']:
                    best = dict(
                        v=v,
                        G=G,
                        vnew=w,
                        new_bank_cap_scale=x**k,
                        vnew_bits=w.bit_length(),
                        old_val=vp(F, 3),
                        new_val=vp(Fn, 3),
                    )
            row = dict(e=e, k=k, cases=cases, best=best)
            rows.append(row)
    controls = []
    for q, s, e, v in [(3, -1, 1, 1), (5, 1, 2, 4)]:
        for k in (2, 3, 4):
            G, w, F, Fn = full_power_lift(q, s, e, v, k)
            controls.append(
                dict(
                    q=q,
                    s=s,
                    e=e,
                    v=v,
                    k=k,
                    G=G,
                    vnew=w,
                    old_val=vp(F, q),
                    new_val=vp(Fn, q),
                )
            )
    return dict(rows=rows, controls=controls)


def main():
    norms = norm_test()
    print('norm', json.dumps(norms), flush=True)
    squares = square_formula_checks()
    print('square coefficient checks', squares, flush=True)
    lifts = lift_height_test()
    out = dict(norms=norms, square_checks=squares, lifts=lifts)
    (OUT / 'power_lifts.json').write_text(json.dumps(out, indent=2) + '\n')
    print('power lifts', json.dumps(lifts), flush=True)


if __name__ == '__main__':
    main()
