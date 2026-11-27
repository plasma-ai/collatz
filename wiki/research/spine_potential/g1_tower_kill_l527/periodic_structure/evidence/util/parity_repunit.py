"""Complete finite first test of odd/even excess and both repunit factors.

This tests the stated sufficient arithmetic interface and its full decoder,
not arbitrary orbits. It deliberately permits a zero prime-power cut.
"""

from __future__ import annotations

import json
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

from checks import check
from repunit_factors import decode

OUT = Path(__file__).resolve().parent.parent / 'output'


def vp(x, p):
    check(x, 'x')
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def clocks(Q, A, E, s):
    if Q <= A or (s == -1 and Q - 1 <= A):
        return None
    H = 1 << E
    with localcontext() as ctx:
        ctx.prec = 60
        a = Decimal(E) * Decimal(2).ln()
        if s == 1:
            lo = int(a / (Decimal(Q + 1) / A).ln())
            hi = int(a / (Decimal(Q) / A).ln())
            low = lambda u: (Q + 1) ** u >= A**u * H
            high = lambda u: Q**u < A**u * H
        else:
            lo = int(a / (Decimal(Q) / A).ln())
            hi = int(a / (Decimal(Q - 1) / A).ln())
            low = lambda u: Q**u > A**u * H
            high = lambda u: (Q - 1) ** u <= A**u * H
    while lo > 0 and low(lo - 1):
        lo -= 1
    while not low(lo):
        lo += 1
    while hi >= 0 and (not high(hi)):
        hi -= 1
    while high(hi + 1):
        hi += 1
    return (max(lo, 1), hi)


def wcap(Q, A, e, eta, s, s1, u):
    x = 1 << e
    H = (1 << eta) * x * x
    T = x + s1
    X, Y = (A**u * H, Q**u)
    D = abs(X * X - Y * Y)
    return Fraction(
        (H - 1) * (Q + A * H) * Y * Y + T * Q * (s * x - s * s1) * D, T * Q * x * x * D
    )


def main():
    result = {
        'domain': dict(
            d_min=1,
            d_max=8,
            h=[1, 2],
            e_min=1,
            e_max=64,
            eta=[0, 1],
            s1=[-1, 1],
            clock_scope='Q>A; for the negative sign also Q-1>A. The excluded equality case has an unbounded clock interval.',
        ),
        'counts': {},
        'admissions': [],
    }
    for name, q, s in [('native', 3, 1), ('negative', 3, -1), ('five', 5, 1)]:
        stats = Counter()
        for d in range(1, 9):
            Q = q**d
            for h in (1, 2):
                A = 1 << h
                B = Q - A
                for e in range(1, 65):
                    x = 1 << e
                    for eta in (0, 1):
                        E = 2 * e + eta
                        H = 1 << E
                        I = clocks(Q, A, E, s)
                        if I is None or I[0] > I[1]:
                            continue
                        for s1 in (-1, 1):
                            T = x + s1
                            k = vp(T, q)
                            C = T // q**k
                            for u in range(max(I[0], k // d + 1), I[1] + 1):
                                M = q ** (d * u - k)
                                W = wcap(Q, A, e, eta, s, s1, u)
                                ceiling = W.numerator // W.denominator
                                residue = (s * x - s * s1) * pow(x * x, -1, M) % M
                                first = residue or M
                                stats[f'clocks_eta{eta}_cut{int(k > 0)}'] += 1
                                number = max(0, (ceiling - first) // M + 1)
                                check(
                                    number <= 10000, (name, d, h, e, eta, s1, u, number)
                                )
                                for w in range(first, ceiling + 1, M):
                                    stats[f'size_eta{eta}_cut{int(k > 0)}'] += 1
                                    value = w * T - s
                                    if value <= 0 or vp(value, 2) != eta:
                                        continue
                                    stats[f'bit_eta{eta}_cut{int(k > 0)}'] += 1
                                    if value % B:
                                        continue
                                    stats[f'arith_eta{eta}_cut{int(k > 0)}'] += 1
                                    F = w * x * x - s * x + s * s1
                                    check(F > 0 and F % M == 0, 'F > 0 and F % M == 0')
                                    z = C * (F // M)
                                    Y = Q**u
                                    X = A**u * H
                                    Z = Fraction(
                                        (H - 1) * Q ** (u - 1) * (Q + A * H),
                                        abs(X * X - Y * Y),
                                    )
                                    check(z <= Z, 'z <= Z')
                                    check(
                                        Y * z == s + x * x * (w * T - s),
                                        'Y * z == s + x * x * (w * T - s)',
                                    )
                                    n = value // ((1 << eta) * B)
                                    m = (A**u * z - s) // B
                                    check(
                                        n > 0 and n % 2 and ((A**u * z - s) % B == 0),
                                        'n > 0 and n % 2 and ((A ** u * z - s) % B == 0)',
                                    )
                                    alpha = (w * T + s * ((1 << eta) - 1)) // (1 << eta)
                                    check(alpha == B * n + s, 'alpha == B * n + s')
                                    a0 = vp(alpha, 2)
                                    first_drop_possible = (
                                        a0 % h == 0 and 1 <= a0 // h <= u
                                    )
                                    stats['first_drop_pass'] += int(first_drop_possible)
                                    verdict, cycle = decode(Q, s, h, u, E, z)
                                    stats['decoder_' + verdict] += 1
                                    item = dict(
                                        q=q,
                                        s=s,
                                        d=d,
                                        h=h,
                                        e=e,
                                        eta=eta,
                                        s1=s1,
                                        k=k,
                                        u=u,
                                        w=w,
                                        z=z,
                                        n=n,
                                        m=m,
                                        a0=a0,
                                        first_drop_possible=first_drop_possible,
                                        verdict=verdict,
                                    )
                                    if cycle:
                                        check(
                                            first_drop_possible, 'first_drop_possible'
                                        )
                                        r = next(
                                            (
                                                j + 1
                                                for j, K in enumerate(cycle['word'][u:])
                                                if h != K
                                            )
                                        )
                                        check(
                                            r == a0 // h
                                            and cycle['word'][u + r - 1] > h,
                                            "r == a0 // h and cycle['word'][u + r - 1] > h",
                                        )
                                        item['cycle'] = cycle
                                    result['admissions'].append(item)
        result['counts'][name] = dict(stats)
        print(name, json.dumps(dict(stats)), flush=True)
    (OUT / 'parity_repunit.json').write_text(json.dumps(result, indent=2) + '\n')
    print('admissions', json.dumps(result['admissions']), flush=True)


if __name__ == '__main__':
    main()
