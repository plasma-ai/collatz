"""Exact arithmetic checks for the stated return envelope; no sampling inference."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from .return_words import (PRE, EXP, MID, SUF, LOOPS, BPAIR, NEUTRAL, PREFIXES, A0, B0, C0, R, Q, K0, K1, K2, K3, UNIT, rho, profile, signed_check, paircheck)

def check_short_returns(need):
    state = (3, -5)
    todo = [(state, ())]
    found = []
    for L in range(1, 7):
        new = []
        for (h, U), w in todo:
            for e in range(1, 6):
                for v in range(1, 6):
                    hn = h + v - e
                    al = e - max(-hn, 0) + max(-h, 0)
                    if al < 1:
                        continue
                    num = 3 * U + 2 ** max(-h, 0) - 2 ** max(h, 0)
                    if num % 2 ** al:
                        continue
                    un = num // 2 ** al
                    if abs(hn) > 6 or abs(un) > 5000:
                        continue
                    w1 = w + ((e, v),)
                    if (hn, un) == state:
                        found.append(w1)
                    else:
                        new.append(((hn, un), w1))
        todo = new
    rows = []
    for w in found:
        v = tuple((x[1] for x in w))
        L, s = (len(v), sum(v))
        center = F(rho(v), 2 ** s - 3 ** L)
        need(5 * s >= 9 * L and 0 < center <= 4, '5 * s >= 9 * L and 0 < center <= 4')
        rows.append({'pairs': w, 'length': L, 'total': s, 'fixed_point': str(center)})
    need(len(rows) == 107, 'len(rows) == 107')
    need(max((F(row['fixed_point']) for row in rows)) == F(283, 269), 'exact short-return center maximum')
    for row in rows:
        words = tuple((tuple((edge[j] for edge in row['pairs'])) for j in range(2)))
        paircheck(words, need=need)
        L, s = (row['length'], row['total'])
        need(29 * s >= 46 * L and F(row['fixed_point']) <= 76, 'short return also preserves stronger reset envelope')
    paircheck(BPAIR, need=need, first=True)
    paircheck(NEUTRAL, need=need, first=True)
    need((len(BPAIR[1]), sum(BPAIR[1]), rho(BPAIR[1])) == (14, 22, R), 'expanding return numerator')
    need(3 ** 14 - 2 ** 22 == Q and Q > 0, 'expanding return slope')
    need((len(NEUTRAL[1]), sum(NEUTRAL[1]), rho(NEUTRAL[1])) == (32, 51, 1969163099405953), 'near-neutral return numerator')
    need(0 < F(rho(NEUTRAL[1]), 2 ** 51 - 3 ** 32) < 5, 'near-neutral return center')
    for loop, den, minnum in [(BPAIR, 4161402112536390541, 1025239914927860963), (NEUTRAL, 2301430867561640370727077941, 361153370714228112455753659)]:
        words = tuple((PRE[j] + MID[j] + loop[j] + SUF[j] for j in range(2)))
        signed_check(*words, need=need)
        source = profile(words[0] + words[1])
        need(min(source['x']) == F(minnum, den), 'explicit positive counterexample minimum')
        need(all((x.denominator == den for x in source['x'])), 'exact reduced source denominator')
        need(all((u.denominator == 1 for u in source['U'])), 'all-phase full integer U')
        need(max(source['H']) == 3 and len(set(source['x'])) == 2 * source['t'], 'height-three primitive counterexample source')
        need(all(x.denominator == den for x in source['S']), 'every S phase has the missing denominator')
        need(source['D'] > 0 and source['a'] < 2*source['t'] and len(set(source['H'])) > 1, 'all source domain inequalities')
        need(gcd(den, source['M']) == 1 and source['D'] % den == 0, 'counterexample lacks exactly ordinary S')
