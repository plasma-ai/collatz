"""Exact arithmetic checks for the stated return envelope; no sampling inference."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from .return_words import (PRE, EXP, MID, SUF, LOOPS, BPAIR, NEUTRAL, PREFIXES, A0, B0, C0, R, Q, K0, K1, K2, K3, UNIT, rho, profile, signed_check, paircheck)

def check_recomputed_pole(need):
    E = tuple((BPAIR[j] * 5 + LOOPS['C'][j] for j in range(2)))
    ell, sigma = (len(E[1]), sum(E[1]))
    r = rho(E[1])
    q = 3 ** ell - 2 ** sigma
    k = F(r, q)
    b = F(3 ** ell, 2 ** sigma)
    raw = (3 ** 23 * q * A0, (q * B0 + C0 * r) * 2 ** 40, -3 ** 23 * C0 * r, 3 ** 23 * q * C0)
    unit = 1
    gg = gcd(*raw)
    for prime in (2, 3):
        while gg % prime == 0:
            gg //= prime
            unit *= prime
    co = tuple((z // unit for z in raw))

    def constants():
        paircheck(E, need=need)
        need((ell, sigma) == (72, 114) and b > 1 and (b < F(6, 5)) and (b ** 4 < 2), '(ell, sigma) == (72, 114) and b > 1 and (b < F(6, 5)) and (b ** 4 < 2)')
        need(A0 + 4 * C0 + B0 + C0 * k < 2 ** 41, 'A0 + 4 * C0 + B0 + C0 * k < 2 ** 41')
        need(co[0] + co[1] + 4 * co[3] < 2 ** 154, 'co[0] + co[1] + 4 * co[3] < 2 ** 154')
        need(q * B0 + C0 * r > 0, 'q * B0 + C0 * r > 0')
        need(3 ** 23 * b < 2 ** 39, '3 ** 23 * b < 2 ** 39')
        need(841921 * pow(2, -22, 531441) % 531441 == 169390, '841921 * pow(2, -22, 531441) % 531441 == 169390')
        need(3 ** 5 < 2 ** 8, '3 ** 5 < 2 ** 8')
        need(4 ** 20 * (151 * 72) ** 266 < 2 ** (55 * 72), '4 ** 20 * (151 * 72) ** 266 < 2 ** (55 * 72)')
        need(73 ** 266 < 2 ** 55 * 72 ** 266, '73 ** 266 < 2 ** 55 * 72 ** 266')
        need((151 * 3) ** 133 < 2 ** (10 * (113 * 3 - 114)), '(151 * 3) ** 133 < 2 ** (10 * (113 * 3 - 114))')
        need(4 ** 133 < 2 ** 1130 * 3 ** 133, '4 ** 133 < 2 ** 1130 * 3 ** 133')
        return {'ell': ell, 'sigma': sigma, 'rho': r, 'q': q, 'pole_magnitude': str(k), 'coefficients': co, 'unit_removed': unit}

    def finite():
        power = 1
        for t in range(1, 5764):
            power *= 3
            a = power.bit_length()
            need(2 ** a - power << 16 > 2 ** a, '2 ** a - power << 16 > 2 ** a')
        triples = []
        for n in range(1, 7):
            for p in range(n + 1):
                power = 3 ** (23 + 2 * n + 72 * p)
                for L in range(max(0, n + 6 * p - 11)):
                    a = power.bit_length()
                    s = a - 40 - 3 * n - 114 * p
                    if s >= L and 5 * s >= 9 * L and (L or s == 0):
                        D = 2 ** a - power
                        need(D >= min(2 ** (41 + s) * 3 ** (72 * p), 2 ** (154 + s) * 9 ** n), 'D >= min(2 ** (41 + s) * 3 ** (72 * p), 2 ** (154 + s) * 9 ** n)')
                        triples.append((n, p, L, s))
                    power *= 3
        return triples

    def words():
        out = []
        count = 0
        tails = [((), ()), LOOPS['C'], LOOPS['J'], tuple(((LOOPS['C'][j] + LOOPS['J'][j]) * 4 for j in range(2)))]
        for n in (0, 1, 6, 12, 72):
            for p in (0, 1, 2, 3, 12):
                for W in tails:
                    L, s = (len(W[1]), sum(W[1]))
                    w = tuple((PRE[j] + EXP[j] * n + MID[j] + E[j] * p + W[j] + SUF[j] for j in range(2)))
                    signed_check(*w, need=need)
                    t = 23 + 2 * n + 72 * p + L
                    a = 40 + 3 * n + 114 * p + s
                    D = 2 ** a - 3 ** t
                    g = rho(w[1]) - 2 ** (a - 3)
                    JA = A0 * 2 ** (114 * p + s) + B0 * 3 ** (72 * p + L) + C0 * rho(E[1] * p + W[1])
                    K = (co[0] * 9 ** n + co[1] * 8 ** n) * 2 ** s + co[2] * 9 ** n * 3 ** L + co[3] * 9 ** n * rho(W[1])
                    need(531441 * g + 841921 * D == 2 ** (3 * n + 22) * JA, '531441 * g + 841921 * D == 2 ** (3 * n + 22) * JA')
                    need(3 ** (23 + 2 * n) * q * (531441 * g + 841921 * D) + D * 2 ** (3 * n + 22) * (q * B0 + C0 * r) == 2 ** (3 * n + 22 + 114 * p) * unit * K, '3 ** (23 + 2 * n) * q * (531441 * g + 841921 * D) + D * 2 ** (3 * n + 22) * (q * B0 + C0 * r) == 2 ** (3 * n + 22 + 114 * p) * unit * K')
                    need(JA < 2 ** (41 + s) * 3 ** (72 * p) and K < 2 ** (154 + s) * 9 ** n, 'JA < 2 ** (41 + s) * 3 ** (72 * p) and K < 2 ** (154 + s) * 9 ** n')
                    count += 1
                    if D > 0 and g > 0:
                        need(K > 0 and JA > 0 and (JA % D or K % D), 'K > 0 and JA > 0 and (JA % D or K % D)')
                        if n == 0 and p in (1, 2):
                            z = profile(w[0] + w[1])
                            f = z['x'][0].denominator
                            need(all((v.denominator == 1 for v in z['U'])), "all((v.denominator == 1 for v in z['U']))")
                            need(min(z['x']) > 0 and f > 1 and (gcd(f, z['M']) == 1), "min(z['x']) > 0 and f > 1 and (gcd(f, z['M']) == 1)")
                            out.append({'n': n, 'p': p, 'L': L, 't': t, 'a': a, 'f_D': f, 'f_M': 1})
        return {'identities': count, 'full_source_examples': out}
    c = constants()
    need((r,q,unit)==(100565524670168865801808281883874465,1759212110799863897718162557892257,132239526912), 'displayed recomputed center and removed unit')
    need(co==(267551882017552641568968991483990668357499179,12268044873387704287766719247519476346613923840,-1051950908094976413940822424595913134012661395,18401980037961747214460246103722943438849171), 'displayed recomputed coefficient quadruple')
    f = finite()
    w = words()
    need(len(f) == 0 and w['identities'] == 100 and (len(w['full_source_examples']) == 8), 'recomputed-pole finite remainder and direct examples')
    need(co[0] + co[2] < 0, 'uniform positivity shortcut really fails at the new pole')
