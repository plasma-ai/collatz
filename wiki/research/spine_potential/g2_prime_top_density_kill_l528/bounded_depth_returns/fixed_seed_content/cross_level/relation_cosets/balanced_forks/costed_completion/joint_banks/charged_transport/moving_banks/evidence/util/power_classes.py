"""Complete finite modular witnesses and map controls; no huge power allocation."""

from math import gcd
from fractions import Fraction
import arithmetic as mb


def run():

    def ck(b, s):
        if not b:
            raise AssertionError(s)

    H = mb.history(28, 500)
    X = mb.exits(28, H)
    bank = X[10:13]
    tp = mb.bank_tuple(28, bank)
    L, P = (33354363399333093, 77826847931777322)
    ck(tp['g0'] == 1 and tp['d'] == 2 and (tp['u'] == 48), 'huge-period bank')
    ck(
        pow(2, L, tp['eta_o']) == tp['eps'] % tp['eta_o'],
        'huge modular exponent witness',
    )
    ck(pow(2, P, tp['eta_o']) == 1, 'huge exponent period')
    ck(tp['eta_o'] == 3**34 * 49, 'modulus factorization')
    ck(L % (2 * 3**33) == -45 % (2 * 3**33) and L % 21 == 12, 'two exponent classes')
    ck(pow(2, 12, 49) == tp['eps'] % 49, 'small local class')
    ck(all((pow(2, j, 49) != 1 for j in range(1, 21))), 'order modulo49')
    prices = [mb.raw_square_coeff(e, 28, H) for e in bank]
    H = mb.history(566, 500)
    tp = mb.bank_tuple(566, mb.exits(566, H)[:3])
    ck(tp['a'] == 3 and tp['g0'] == 5, 'residual hypothesis counterexample')
    mod = tp['eta_o'] * tp['g0']
    orbit = []
    res = 1
    while True:
        orbit.append(res)
        res = 2 * res % mod
        if res == 1:
            break
        ck(len(orbit) <= mod, 'finite power orbit')
    found = None
    for r in range(1, 48, 2):
        for g in (1, 5):
            for sign in (1, -1):
                for L, res in enumerate(orbit):
                    numerator = (sign * g * r * res - tp['eps']) % mod
                    if numerator % tp['eta_o']:
                        continue
                    theta = numerator // tp['eta_o'] % tp['g0']
                    B = tp['Bst'] + tp['M'] // 2 * tp['tau_o'] * theta
                    if gcd(B, tp['g0']) == g:
                        found = dict(r=r, g=g, sign=sign, L=L, period=len(orbit))
                        break
                if found:
                    break
            if found:
                break
        if found:
            break
    ck(found == dict(r=47, g=1, sign=-1, L=58, period=564), 'complete cofactor minimum')
    N = -47 * 2**58
    theta = (N - tp['eps']) // tp['eta_o']
    R, _ = mb.ell2G_row(tp, theta)
    ck(R[0] * 566 + R[1] == 2 ** (tp['u'] - 1) * N and gcd(*R) == 1, 'cofactor witness')
    count = 0
    for z in (10, 16, 28):
        H = [(z, 1, 0)]
        for t in range(90):
            y, a, e = H[-1]
            H.append(
                (5 * y // 2, 5 * a, 5 * e)
                if y % 2 == 0
                else ((y + 1) // 2, a, e + 2**t)
            )
            ck(H[-1][0] % 3 == 1, 'quinary shifted lattice')
        X = []
        for T in range(1, len(H) - 2):
            y, a, e = H[T]
            if y % 2 == 1 and H[T - 1][0] % 2 == 0:
                b = e - 2**T
                u = mb.v2(a * z + b)
                X.append(dict(T=T, y=y, a=a, b=b, u=u, q=(a * z + b) // 2**u))
        for k in range(min(8, len(X) - 2)):
            bank = X[k : k + 3]
            a, b, u = (bank[0]['a'], bank[0]['b'], bank[0]['u'])
            d = mb.v2(z)
            if u - d < 2:
                continue
            v = 2**u
            M = 2 ** (u - d)
            s = b // 2**d
            C = [e['a'] // a for e in bank]
            D = [(e['b'] - c * b) // v for e, c in zip(bank, C)]
            J = [2 * s * c * dd + M * dd * dd for c, dd in zip(C, D)]
            gg, w1, w2 = mb.egcd(J[1], J[2])
            g0 = gg // 2
            ck(gg % 2 == 0 and g0 % 2 and g0 % 5, 'quinary residual unit')
            wstar = [-(C[1] ** 2) * w1 - C[2] ** 2 * w2, w1, w2]
            Delta = D[1] * D[2] * (C[1] * D[2] - C[2] * D[1])
            G = bank[1]['u'] - u
            ck(Delta % g0 == 0 and mb.v2(Delta) == G, 'quinary determinant')
            tauo = Delta // g0 // 2**G
            Bstar = sum((w * c * dd for w, c, dd in zip(wstar, C, D)))
            eps = 2 * (a * Bstar * z + 2**d * g0) // v
            eta = a * (z // 2**d) * tauo
            for theta in (-2, 0, 1, 5):
                B = Bstar + M // 2 * tauo * theta
                R = (a * B, 2**d * g0)
                value = R[0] * z + R[1]
                ck(
                    value == 2 ** (u - 1) * (eps + eta * theta) and value % 5,
                    'quinary value, nonvanishing',
                )
                g = gcd(*R)
                ck(g == gcd(B, g0), 'quinary complete content')
                rho = Fraction(
                    2 ** (u - 1) * abs(eps + eta * theta),
                    abs(2 ** (u - 1) * (eps + eta * theta) - 2**d * g0) + 2**d * g0 * z,
                )
                ck(
                    mb.Qfrac(R, z) / z == Fraction(g, mb.odd(eps + eta * theta)) * rho,
                    'quinary height identity',
                )
                count += 1
    y = 4
    a = 1
    e = 0
    for t in range(3):
        y, a, e = (
            (3 * y // 2, 3 * a, 3 * e) if y % 2 == 0 else ((y - 1) // 2, a, e - 2**t)
        )
    ck(
        y == 4 and (a - 2**3, e) == (1, -4) and ((a - 8) * 4 + e == 0),
        'signed vanishing form',
    )
    return {
        'quinary_rows': count,
        'least_huge_exponent': 33354363399333093,
        'cofactor_minimum': 47,
        'cofactor_period': 564,
    }
