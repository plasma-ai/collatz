"""First test: costed mixing of two distinct actual pd-fork banks.

One first failure and one genuine zero row are kept from each bank.
This bounded enumeration includes only the named finite histories.
"""

from fractions import Fraction
from math import gcd

from completion import bank_data
from forks import fork_data, history, odd, pd_times, v2


def test(z, second, C=24):
    H = history(z, 3, 10000)
    if not H[0][-1] in (2, 3):
        raise AssertionError('Exact obligation: H[0][-1] in (2, 3)')
    _, pd = pd_times(H[0], len(H[0]) - 1)
    defs = ((1, (13, 22, 46)), second)
    rs, bs = ([], [])
    for d, abc in defs:
        if not all((pd[t] and pd[t + 1] for t in abc)):
            raise AssertionError(
                'Exact obligation: all((pd[t] and pd[t + 1] for t in abc))'
            )
        R = fork_data(H, 3, d, *abc)
        rs.append(R)
        bs.append(bank_data(H, R))
    F, G = (rs[0]['F'], rs[1]['F'])
    k1, k2 = (bs[0]['K'][0], bs[1]['K'][0])
    e1, e2 = (F[0] * z + F[1], G[0] * z + G[1])
    best = pure = first = first_useful = None
    count = 0
    for u in range(C + 1):
        for v in range(-C + u, C - u + 1):
            e = u * e1 + v * e2
            if not e:
                continue
            rem = C - u - abs(v)
            A0 = u * F[0] + v * G[0]
            for t in range(-rem, rem + 1):
                rr = rem - abs(t)
                A1 = A0 + t * k1
                for w in range(-rr, rr + 1):
                    if gcd(gcd(gcd(u, v), t), w) != 1:
                        continue
                    A = A1 + w * k2
                    B = e - z * A
                    content = gcd(A, e)
                    ep = e // content
                    Q = Fraction(2 ** v2(ep), (abs(A) + abs(B)) // content)
                    row = dict(
                        weights=(u, v, t, w),
                        cost=u + abs(v) + abs(t) + abs(w),
                        primitive=(A // content, B // content),
                        primitive_value=ep,
                        content=content,
                        Q=Q,
                        both_failures=bool(u and v),
                    )
                    count += 1
                    if best is None or Q > best['Q']:
                        best = row
                    if Q > Fraction(z, 3) and (
                        first_useful is None or row['cost'] < first_useful['cost']
                    ):
                        first_useful = row
                    if odd(ep) == 1:
                        if pure is None or Q > pure['Q']:
                            pure = row
                        if first is None or row['cost'] < first['cost']:
                            first = row
    return dict(
        seed=z,
        first_bank=defs[0],
        second_bank=second,
        budget=C,
        completion_moduli=[b['completion_modulus'] for b in bs],
        zero_multiplier_gcd=gcd(k1, k2),
        checked=count,
        best=best,
        best_pure=pure,
        first_pure=first,
        first_above_third=first_useful,
    )
