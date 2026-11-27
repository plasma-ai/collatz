"""Exact positivity threshold for all native inverse histories, no slope bound.

V_H(a) is max T_w(1) over words with H odd steps whose inverse is integral
on Y=a mod 3^H. V_0=1. Reading backwards, choose e even predecessors
then one odd predecessor, giving (3 V_(H-1)(a')+1)/2^(e+1).
For units a and H>0, V_H(a)>=1/13; V_H<=2*(3/2)^H-1. Thus a finite
discount cutoff proves completeness even though word lengths are unbounded.
"""

from fractions import Fraction as F
from functools import cache
from itertools import product


@cache
def value(H, a):
    if H == 0:
        return (F(1), None, None)
    if a % 3 == 0:
        return None
    mod, submod = (3**H, 3 ** (H - 1))
    upper = 2 * F(3, 2) ** H - 1
    e, y, best, best_e, best_a = (0, a, None, None, None)
    while F(2) ** e * (best if best is not None else F(1, 13)) <= upper:
        if y % 3 == 2:
            aa = (2 * y - 1) // 3 % submod
            v = value(H - 1, aa)
            if v is not None:
                cand = (3 * v[0] + 1) / 2 ** (e + 1)
                if best is None or cand > best:
                    best, best_e, best_a = (cand, e, aa)
        y = 2 * y % mod
        e += 1
    if not (best is not None and F(1, 13) <= best <= upper):
        raise ArithmeticError(
            'Certificate obligation failed: best is not None and F(1, 13) <= best <= upper'
        )
    return (best, best_e, best_a)


def witness(H, a):
    if H == 0:
        return ''
    v = value(H, a)
    if not v is not None:
        raise ArithmeticError('Certificate obligation failed: v is not None')
    return witness(H - 1, v[2]) + '1' + '0' * v[1]


def run(t, h=5, b=7, d=106, A=17, C=12):
    p, q = (3**h, 2**b)
    out = {}
    for bits in product((0, 1), repeat=t):
        carry = 0
        for i, e in enumerate(bits):
            carry = p * carry + (d + e) * q**i
        residue = -carry * pow(p**t, -1, q**t) % q**t or q**t
        Y = A * (p**t * residue + carry) // q**t + C
        L = F(A * p**t, q**t)
        Y0 = Y - L * residue
        opts = []
        for H in range(h * t + 1):
            a = Y % 3**H
            v = value(H, a)
            if v is not None:
                opts.append((v[0], H, a))
        threshold, H, a = max(opts)
        word = witness(H, a)
        n = len(word)
        u = L * F(2**n, 3**H)
        initial_values = []
        for lift in (0, 1):
            z = Y + A * p**t * lift
            for bit in reversed(word):
                if bit == '0':
                    z *= 2
                else:
                    if not (2 * z - 1) % 3 == 0:
                        raise ArithmeticError(
                            'Certificate obligation failed: (2 * z - 1) % 3 == 0'
                        )
                    z = (2 * z - 1) // 3
                    if not z % 2 == 1:
                        raise ArithmeticError(
                            'Certificate obligation failed: z % 2 == 1'
                        )
            initial_values.append(z)
            yy = z
            for bit in word:
                if not yy % 2 == int(bit):
                    raise ArithmeticError(
                        'Certificate obligation failed: yy % 2 == int(bit)'
                    )
                yy = (3 * yy + 1) // 2 if yy % 2 else yy // 2
            if not yy == Y + A * p**t * lift:
                raise ArithmeticError(
                    'Certificate obligation failed: yy == Y + A * p ** t * lift'
                )
        if not initial_values[1] - initial_values[0] == u * q**t:
            raise ArithmeticError(
                'Certificate obligation failed: initial_values[1] - initial_values[0] == u * q ** t'
            )
        c = initial_values[0] - u * residue
        floor = (threshold - Y0) / L
        if not floor == (1 - c) / u:
            raise ArithmeticError('Certificate obligation failed: floor == (1 - c) / u')
        out[''.join(map(str, bits))] = dict(
            floor=str(floor),
            threshold=str(threshold),
            u=str(u),
            c=str(c),
            H=H,
            length=n,
            word=word,
        )
    low = min((F(v['floor']) for v in out.values()))
    return dict(
        t=t,
        p=p,
        q=q,
        worst_floor=str(low),
        minimizing_words=[s for s, v in out.items() if F(v['floor']) == low],
        words=out,
        cache_size=value.cache_info().currsize,
    )
