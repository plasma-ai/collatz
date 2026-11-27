"""Exact positive guards discovered while testing joint native suffix edits."""
from pathlib import Path
from fractions import Fraction as F
import json
from .common import DATA, EVIDENCE_ROOT, TRITS, need, lift_exponents
source = DATA

def coeff(w):
    u, b, d = (1, 0, 1)
    for ch in w:
        if ch == 'E':
            u, b = (2 * u, 2 * b + d)
        else:
            u, b, d = (2 * u, 2 * b, 3 * d)
    return (u, b, d)

def apply(w, h):
    u, b, d = coeff(w)
    return (u * h - b) / d

def Rmod(j, m):
    N = source['N0'] + source['P'] * j
    md = source['D'] * m
    val = (pow(2, N + 36, md) - source['C0']) % md
    need(val % source['D'] == 0, 'full source divisor')
    return (val // source['D'] + 1) % m

def replay(j, w):
    N = source['N0'] + source['P'] * j
    m = 3 ** (w.count('O') + 4)
    h = (pow(2, N + 2, m) - 4) % m
    for i, ch in enumerate(w):
        if ch == 'E':
            h = (2 * h - 1) % m
        else:
            if h % 3:
                return dict(native=False, failed_letter=i + 1)
            h = 2 * h // 3
            m //= 3
            h %= m
    u, b, d = coeff(w)
    L = d * 2 ** 36 - 4 * source['D'] * u
    K = d * (source['D'] - source['C0']) + source['D'] * (4 * u + b)
    need(N > abs(K).bit_length() + 2, 'exact price dominance')
    return dict(native=True, O=w.count('O'), E=w.count('E'), residue=h % 81, canonical=h % 3 != 0, L=L, K=K, pays=L > 0 or (L == 0 and K > 0))

def T(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2

def iterate(n, t):
    for _ in range(t):
        n = T(n)
    return n

def val3(x):
    need(x != 0, 'precision exhausted')
    a = 0
    while x % 3 == 0:
        a += 1
        x //= 3
    return a

def control(w, h, a, c):
    for ch in w:
        h = 2 * h - 1 if ch == 'E' else (2 * h + a - c - 2) / a
    return h

def run_checks():
    P = 'OOOEE' + 'OOE' * 8 + 'O'
    tails = {'double_reserve': 'EEOOOEOOOEOOO', 'lift_and_reserve': 'OEOEEOEOOOOOO'}
    checks = 0
    for R in [F(28), F(124), F(13, 7), F(98765)]:
        H = (27 * R + 12) / 16
        need(apply(tails['double_reserve'], H) == (512 * R - 344) / 729, 'double reserve endpoint')
        need(apply(tails['lift_and_reserve'], H) == 64 * (8 * R - 5) / 729, 'lift reserve endpoint')
        checks += 2
    classes = {}
    for name, aa, bb in [('double_reserve', 64, 43), ('lift_and_reserve', 8, 5)]:
        good = [j for j in range(243) if (aa * Rmod(j, 3 ** 6) - bb) % 3 ** 6 == 0]
        need(len(good) == 1, 'unique depth-six guard in ordinary j family')
        j0 = good[0]
        classes[name] = dict(j0=j0, period=243, guard=f'3^6 divides {aa}R-{bb}', full_word=P + tails[name], base=replay(j0, P + tails[name]), fixed_source=replay(source['j'], P + tails[name]))
        need(classes[name]['base']['native'] and classes[name]['base']['pays'], 'positive calibration')
        need(j0 % 27 != 25, 'new guard outside old j25 class')
        for t in range(7):
            j = j0 + 243 * t
            R = Rmod(j, 3 ** 20)
            value = aa * R - bb
            valuation = 0
            while value % 3 == 0:
                value //= 3
                valuation += 1
            need(valuation >= 6 and valuation < 20, 'complete final normalization')
            result = replay(j, P + tails[name] + 'O' * (valuation - 6))
            need(result['native'] and result['canonical'] and result['pays'], 'whole normalized word pays')
            checks += 1
    need(classes['double_reserve']['j0'] == 7, 'discovered j7 certificate')
    ordinary = []
    for name, aa, bb, offset in [('double_reserve', 64, 43, 344), ('lift_and_reserve', 8, 5, 320)]:
        residue = bb * pow(aa, -1, 729) % 729
        base = residue + 729 * ((12 - residue) * pow(729, -1, 16) % 16)
        samples = []
        for k in range(20):
            R = base + 11664 * k
            numerator = 512 * R - offset
            need(numerator % 729 == 0, 'whole guarded donor')
            Q = numerator // 729
            s = 0
            while Q % 3 == 0:
                Q = 2 * Q // 3
                s += 1
            need(R % 16 == 12 and R % 3 and (0 < Q < R) and (Q % 2 == 0) and Q % 3, 'canonical strict price')
            need(iterate(R - 1, 4) == iterate(Q - 1, 13 + s), 'actual source4 / donor13+s clocks')
            samples.append([R, Q, s])
        ordinary.append(dict(name=name, R_residue=base, period=11664, samples=samples))
    transport = []
    for delta in [1, 2, 3, 9, 27, 81, 243, 729]:
        residue = (Rmod(7 + delta, 3 ** 20) - Rmod(7, 3 ** 20)) % 3 ** 20
        v = val3(residue)
        need(v == 1 + val3(delta), 'source residue transport')
        transport.append([delta, v])
    control_checks = 0
    for a, c in [(3, 1), (3, -1), (5, 1)]:
        for r in range(1, 13):
            for H in [F(7), F(17), F(53, 7)]:
                defect = control('OE' + 'O' * (r - 1), H, a, c) - control('EE' + 'O' * r, H, a, c) / 2
                expected = F(0) if (a, c) == (3, 1) else F(1) if a == 3 else (1 - F(2, 5) ** r) / 3
                need(defect == expected, 'control-specific half identity')
                control_checks += 1
    out = dict(identity_and_positive_checks=checks, classes=classes, ordinary_guards=ordinary, trit_transport_checks=transport, control_identity_checks=control_checks, scope='Two positive native guards; no classification of all four-E tails and no complement coverage')
    return out
