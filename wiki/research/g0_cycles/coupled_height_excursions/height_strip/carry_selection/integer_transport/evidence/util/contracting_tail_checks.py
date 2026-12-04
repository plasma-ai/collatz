"""Exact arithmetic checks for the stated return envelope; no sampling inference."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from .return_words import (PRE, EXP, MID, SUF, LOOPS, BPAIR, NEUTRAL, PREFIXES, A0, B0, C0, R, Q, K0, K1, K2, K3, UNIT, rho, profile, signed_check, paircheck)

def check_contracting_tails(need):

    def af(w):
        return (F(3 ** len(w), 2 ** sum(w)), F(rho(w), 2 ** sum(w)))

    def coefficients(P, M, Z):
        ap, bp = af(P[1])
        am, bm = af(M[1])
        az, bz = af(Z[1])
        c = (bp + 5) / ap
        d = bm - 5 * am
        cden, cnum = (c.denominator, c.numerator)
        coeff = (8 * cnum + cden * (bz - 1), cden * az * d, cden * az)
        den = lcm(*(x.denominator for x in coeff))
        need(den & den - 1 == 0, 'den & den - 1 == 0')
        raw = tuple((int(x * den) for x in coeff))
        common = gcd(*raw)
        unit = 1
        for prime in (2, 3):
            while common % prime == 0:
                common //= prime
                unit *= prime
        norm = tuple((x // unit for x in raw))
        t0 = len(P[0]) + len(M[0]) + len(Z[0])
        a0 = sum(P[1]) + sum(M[1]) + sum(Z[1]) + 3
        b = den.bit_length() - 1
        need(a0 - 3 - b >= 0, 'a0 - 3 - b >= 0')
        A, B, C = norm
        lower = A + min(B, 0)
        upper = A + max(B, 0) + 4 * C
        return (cden, cnum, den, unit, norm, t0, a0, F(lower, 2 ** a0), F(upper, 2 ** a0))
    expected = [(23, 40, (213629996032, -1219657095, 14693280768), 759, 597), (23, 41, (387896511488, -1219657095, 14693280768), 428, 370), (25, 42, (143245380608, -1219657095, 14693280768), 1343, 947), (26, 45, (6558904632320, -32930741565, 396718580736), 682, 551)]
    for P, wanted in zip(PREFIXES, expected):
        cden, cnum, den, unit, co, t0, a0, lo, hi = coefficients(P, MID, SUF)
        need(0 < lo < hi < F(1, 4), 'uniform coefficient interval')
        unit_test = unit
        for prime in (2, 3):
            while unit_test % prime == 0:
                unit_test //= prime
        need(unit_test == 1, 'removed factors are units modulo D')
        cden_test = cden
        while cden_test % 3 == 0:
            cden_test //= 3
        need(cden_test == 1, 'seam coefficient is a power of three')
        K = 8 * t0 + 5 - 5 * a0
        finite = []
        for n in range(40):
            for L in range(max(0, n + K)):
                upper = (8 * L + n + K - 1) // 5
                for s in range((9 * L + 4) // 5, upper + 1):
                    if L == 0 and s != 0:
                        continue
                    D = 2 ** (a0 + 3 * n + s) - 3 ** (t0 + 2 * n + L)
                    if D > 0:
                        need(D > 2 ** (a0 - 2 + s), 'every positive-D connector remainder')
                    finite.append((n, L, s, D > 0))
        need((t0, a0, co, len(finite), sum((z[3] for z in finite))) == wanted, 'complete connector coefficients and finite set')
        need(F(8, 5) * (t0 + K) + 1 <= 34, 'uniform height bound for Rhin')
        for n in (0, 1, 8, 32):
            for letters in ('', 'C', 'J', 'CJ', 'JC', 'CJCJ'):
                tail = tuple((sum((LOOPS[z][j] for z in letters), ()) for j in range(2)))
                words = tuple((P[j] + EXP[j] * n + MID[j] + tail[j] + SUF[j] for j in range(2)))
                signed_check(*words, need=need)
                L, s = (len(tail[1]), sum(tail[1]))
                t = t0 + 2 * n + L
                a = a0 + 3 * n + s
                need(len(words[0]) == t and sum(words[0]) == a + 3 and (sum(words[1]) == a - 3), 'connector word totals')
                D = 2 ** a - 3 ** t
                g = rho(words[1]) - 2 ** (a - 3)
                J = co[0] * 2 ** s + co[1] * 3 ** L + co[2] * rho(tail[1])
                power = a0 - 3 - (den.bit_length() - 1) + 3 * n
                need(cden * g + cnum * D == 2 ** power * unit * J, 'independent connector affine identity')
                need((g % D == 0) == (J % D == 0), 'exact ordinary divisor equivalence')
    need(3 ** 10 * 234 ** 133 < 8 ** 400 and 239 ** 133 < 8 ** 10 * 234 ** 133, 'common infinite Rhin tail base and ratio')
    need(3 ** 10 * 221 ** 133 < 8 ** 400 and 226 ** 133 < 8 ** 10 * 221 ** 133, 'original prefix sharper tail base and ratio')

    def divisor(n, letters):
        w = sum((LOOPS[z][1] for z in letters), ())
        D = 2 ** (40 + 3 * n + sum(w)) - 3 ** (23 + 2 * n + len(w))
        J = A0 * 2 ** sum(w) + B0 * 3 ** len(w) + C0 * rho(w)
        return (D, J)
    D0, J0 = divisor(0, 'CCCC')
    D1, J1 = divisor(0, 'CCCCJ')
    need(J1 * D0 - J0 * D1 == 46131938699129351968752717004800 > 0, 'decreasing ratio shortcut is false')
    need(divisor(0, 'CJ')[1] == 227262014442715 and divisor(0, 'JC')[1] == 226997535388891, 'ordered words have different divisors')
    need(af(LOOPS['C'][1] + LOOPS['J'][1])[1] == F(599, 1024) and af(LOOPS['J'][1] + LOOPS['C'][1])[1] == F(581, 1024), 'the actual loops do not commute')
