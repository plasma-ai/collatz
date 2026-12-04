"""Exact arithmetic checks for the stated return envelope; no sampling inference."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from .return_words import (PRE, EXP, MID, SUF, LOOPS, BPAIR, NEUTRAL, PREFIXES, A0, B0, C0, R, Q, K0, K1, K2, K3, UNIT, rho, profile, signed_check, paircheck)

def check_return_envelopes(need):

    def check_constants():
        k = F(R, Q)
        b = F(3 ** 14, 2 ** 22)
        need(b < F(6, 5) and b ** 4 < 2, 'b < F(6, 5) and b ** 4 < 2')
        need(B0 + C0 * k > 0, 'B0 + C0 * k > 0')
        need(A0 + 2 * B0 > 0, 'A0 + 2 * B0 > 0')
        need(A0 + 160 * C0 + 2 * (B0 + C0 * k) < 3 * 2 ** 40, 'A0 + 160 * C0 + 2 * (B0 + C0 * k) < 3 * 2 ** 40')
        need(K0 + K2 > 0 and K2 == -k * K3, 'K0 + K2 > 0 and K2 == -k * K3')
        need(K0 + K1 + 160 * K3 < 2 ** 63, 'K0 + K1 + 160 * K3 < 2 ** 63')
        need(2 * 3 ** 23 * b < 2 ** 39, '2 * 3 ** 23 * b < 2 ** 39')
        need(841921 * pow(2, -22, 531441) % 531441 == 169390, '841921 * pow(2, -22, 531441) % 531441 == 169390')
        unit = UNIT
        for prime in (2, 3):
            while unit % prime == 0:
                unit //= prime
        need(unit == 1, 'unit == 1')
        need(3 ** 41 < 2 ** 65, '3 ** 41 < 2 ** 65')
        need(6 ** 20 * (715 * 80) ** 266 < 2 ** (55 * 80), '6 ** 20 * (715 * 80) ** 266 < 2 ** (55 * 80)')
        need(81 ** 266 < 2 ** 55 * 80 ** 266, '81 ** 266 < 2 ** 55 * 80 ** 266')
        need((715 * 10) ** 133 < 2 ** (10 * (21 * 10 - 23)), '(715 * 10) ** 133 < 2 ** (10 * (21 * 10 - 23))')
        need(11 ** 133 < 2 ** 210 * 10 ** 133, '11 ** 133 < 2 ** 210 * 10 ** 133')
        need(3 ** 4 < 2 ** 13, '3 ** 4 < 2 ** 13')
        macro = []
        for j in range(5):
            w = BPAIR[1] * j + LOOPS['C'][1]
            lam = F(3 ** len(w), 2 ** sum(w))
            beta = F(rho(w), 2 ** sum(w))
            center = beta / (1 - lam)
            need(lam < 1 and center <= 76 and (29 * sum(w) >= 46 * len(w)), 'lam < 1 and center <= 76 and (29 * sum(w) >= 46 * len(w))')
            need(beta + k * (1 - lam) > 0, 'beta + k * (1 - lam) > 0')
            macro.append({'j': j, 'length': len(w), 'total': sum(w), 'center': str(center)})
        need(b ** 4 * (76 + k) - k < 160, 'b ** 4 * (76 + k) - k < 160')
        return macro

    def finite():
        three = 1
        for t in range(1, 33621):
            three *= 3
            a = three.bit_length()
            D = 2 ** a - three
            need(D << 16 > 1 << a, 'D << 16 > 1 << a')
        triples = []
        for n in range(1, 7):
            for p in range(n + 1):
                maxL = 203 * n + 232 * p - 2033
                if maxL < 0:
                    continue
                three = 3 ** (23 + 2 * n + 14 * p)
                for L in range(maxL + 1):
                    a = three.bit_length()
                    s = a - 40 - 3 * n - 22 * p
                    if s >= L and 29 * s >= 46 * L - 24 and (L != 0 or s == 0):
                        D = 2 ** a - three
                        boundA = 3 * 2 ** (40 + s) * 3 ** (14 * p)
                        boundB = 2 ** (63 + s) * 9 ** n
                        need(D >= min(boundA, boundB), 'D >= min(boundA, boundB)')
                        triples.append((n, p, L, s))
                    three *= 3
        return {'log_grid_t_max': 33620, 'grid_delta_strict_lower': '1/65536', 'remaining_triples': len(triples), 'triples': triples}

    def tailcheck(W):
        L, s = (len(W[1]), sum(W[1]))
        lam = F(3 ** L, 2 ** s)
        beta = F(rho(W[1]), 2 ** s)
        need(0 < lam < 2 and 0 <= beta < 160, '0 < lam < 2 and 0 <= beta < 160')
        need(beta >= F(R, Q) * (lam - 1), 'beta >= F(R, Q) * (lam - 1)')
        need(29 * s >= 46 * L - 24, '29 * s >= 46 * L - 24')
        return (L, s, lam, beta)

    def wordchecks():
        tails = []
        for runs in product(range(5), repeat=3):
            for terminal in (0, 4):
                W = tuple((sum((BPAIR[k] * j + LOOPS['C'][k] for j in runs), ()) + BPAIR[k] * terminal for k in range(2)))
                tails.append(W)
        tails += [((), ()), BPAIR, tuple((BPAIR[k] * 4 for k in range(2))), NEUTRAL, tuple(((BPAIR[k] * 4 + LOOPS['C'][k]) * 20 for k in range(2))), tuple(((BPAIR[k] + LOOPS['C'][k] + BPAIR[k] * 3 + LOOPS['C'][k]) * 17 for k in range(2)))]
        records = []
        checks = 0
        positive = 0
        for ix, W in enumerate(tails):
            L, s, lam, beta = tailcheck(W)
            paircheck(W, need=need)
            for n, p in ((0, 0), (0, 1), (1, 2), (5, 5), (7, 4), (20, 2), (2, 12), (80, 6)):
                w = tuple((PRE[k] + EXP[k] * n + MID[k] + BPAIR[k] * p + W[k] + SUF[k] for k in range(2)))
                signed_check(*w, need=need)
                t = 23 + 2 * n + 14 * p + L
                a = 40 + 3 * n + 22 * p + s
                D = 2 ** a - 3 ** t
                g = rho(w[1]) - 2 ** (a - 3)
                JA = A0 * 2 ** (22 * p + s) + B0 * 3 ** (14 * p + L) + C0 * rho(BPAIR[1] * p + W[1])
                KB = (K0 * 9 ** n + K1 * 8 ** n) * 2 ** s + K2 * 9 ** n * 3 ** L + K3 * 9 ** n * rho(W[1])
                need(531441 * g + 841921 * D == 2 ** (3 * n + 22) * JA, '531441 * g + 841921 * D == 2 ** (3 * n + 22) * JA')
                need(3 ** (23 + 2 * n) * Q * (531441 * g + 841921 * D) + D * 2 ** (3 * n + 22) * (Q * B0 + C0 * R) == 2 ** (3 * n + 22 + 22 * p) * UNIT * KB, '3 ** (23 + 2 * n) * Q * (531441 * g + 841921 * D) + D * 2 ** (3 * n + 22) * (Q * B0 + C0 * R) == 2 ** (3 * n + 22 + 22 * p) * UNIT * KB')
                need(0 < JA < 3 * 2 ** (40 + s) * 3 ** (14 * p), '0 < JA < 3 * 2 ** (40 + s) * 3 ** (14 * p)')
                need(0 < KB < 2 ** (63 + s) * 9 ** n, '0 < KB < 2 ** (63 + s) * 9 ** n')
                checks += 1
                if D > 0:
                    need(JA % D or KB % D, 'JA % D or KB % D')
                    positive += 1
                    if ix in (0, 124, 249, 250, 251, 252, 253, 254, 255) and n in (0, 5):
                        z = profile(w[0] + w[1])
                        f = z['x'][0].denominator
                        need(min(z['x']) > 0 and f > 1, "min(z['x']) > 0 and f > 1")
                        need(all((u.denominator == 1 for u in z['U'])), "all((u.denominator == 1 for u in z['U']))")
                        need(z['h'][0] == 3 and z['U'][0] == 1, "z['h'][0] == 3 and z['U'][0] == 1")
                        need(gcd(f, z['M']) == 1 and z['D'] % f == 0, "gcd(f, z['M']) == 1 and z['D'] % f == 0")
                        records.append({'tail_index': ix, 'n': n, 'p': p, 't': t, 'a': a, 'f_D': f, 'f_M': 1, 'maxH': max(z['H']), 'primitive': len(set(z['x'])) == 2 * t})
        cb = LOOPS['C'][1] + BPAIR[1]
        bc = BPAIR[1] + LOOPS['C'][1]
        difference = F(rho(cb) - rho(bc), 2 ** sum(cb))
        need(difference == F(9671403, 16777216), 'difference == F(9671403, 16777216)')
        return {'tails': len(tails), 'identity_checks': checks, 'D_positive_cases': positive, 'full_source_records': records, 'swap_CB_minus_BC': str(difference)}
    m = check_constants()
    f = finite()
    w = wordchecks()
    need(len(m) == 5 and f['remaining_triples'] == 117, 'five reset macros and complete 117-case remainder')
    need((w['tails'], w['identity_checks'], w['D_positive_cases'], len(w['full_source_records'])) == (256, 2048, 1754, 27), 'all stated independent reset witnesses')
    need((K0 * UNIT, K1 * UNIT, K2 * UNIT, K3 * UNIT) == (3 ** 23 * Q * A0, (Q * B0 + C0 * R) * 2 ** 40, -3 ** 23 * C0 * R, 3 ** 23 * Q * C0), 'second-pole coefficient derivation')
