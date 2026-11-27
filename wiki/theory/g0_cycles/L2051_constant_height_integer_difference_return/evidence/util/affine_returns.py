"""Exact normal, reversal, block and complete-period returns on 391 fixed samples."""
import sys, random
from fractions import Fraction as F
from words import *
rng = random.Random(1)
ntest = 0
for trial in range(400):
    H = rng.choice([1, 2, 3, 4, 5, 6])
    k = rng.choice([1, 1, 3, 3, 5])
    t = rng.randint(max(k, 2), 9)
    if k > t:
        continue
    alpha, J, s0 = random_ch_word(t, H, k, rng)
    w, s = build_word(alpha, J, H, s0)
    if w is None:
        continue
    a = sum(alpha)
    if 2 ** a <= 3 ** t:
        continue
    C, P = coords(w, H)
    B, b, c, D, M = (P['B'], P['b'], P['c'], P['D'], P['M'])
    m = [min(x, 0) for x in P['h']]
    al = [w[i] + m[(i + 1) % (2 * t)] - m[i] for i in range(t)]
    if not al == alpha:
        raise ValueError('Exact return identity failed: al == alpha')
    for i in range(t):
        p, q = (C[i], C[(i + 1) % t])
        A_ = alpha[i]
        if i in J:
            if not q['W'] == -(3 * p['W'] - c) / F(2) ** A_:
                raise ValueError("Exact return identity failed: q['W'] == -(3 * p['W'] - c) / F(2) ** A_")
            if not q['Y'] == (3 * p['Y'] + 1) / F(2) ** A_ - b * q['W'] / B:
                raise ValueError("Exact return identity failed: q['Y'] == (3 * p['Y'] + 1) / F(2) ** A_ - b * q['W'] / B")
            if not q['V'] == 3 * p['V'] / F(2) ** A_ + F(B + 1, B) * q['W']:
                raise ValueError("Exact return identity failed: q['V'] == 3 * p['V'] / F(2) ** A_ + F(B + 1, B) * q['W']")
        else:
            if not q['W'] == (3 * p['W'] - c) / F(2) ** A_:
                raise ValueError("Exact return identity failed: q['W'] == (3 * p['W'] - c) / F(2) ** A_")
            if not q['Y'] == (3 * p['Y'] + 1) / F(2) ** A_:
                raise ValueError("Exact return identity failed: q['Y'] == (3 * p['Y'] + 1) / F(2) ** A_")
            if not q['V'] == 3 * p['V'] / F(2) ** A_:
                raise ValueError("Exact return identity failed: q['V'] == 3 * p['V'] / F(2) ** A_")
        if not q['S'] == (3 * p['S'] + B + 1) / F(2) ** A_:
            raise ValueError("Exact return identity failed: q['S'] == (3 * p['S'] + B + 1) / F(2) ** A_")
    for i in range(t):
        Om = 0
        A_cum = 0
        for j in range(t):
            st = (i + j) % t
            A_cum += alpha[st]
            if st in J:
                qj = j + 1
                rj = C[(i + qj) % t]['W']
                Om += 3 ** (t - qj) * 2 ** A_cum * rj
        lhs = C[i]['Y']
        rhs = ((B + 1) * Om - B * D * C[i]['W']) / F(B * c * D)
        if not lhs == rhs:
            raise ValueError((lhs, rhs))
        if not Om == B * D * C[i]['V'] / F(B + 1):
            raise ValueError("Exact return identity failed: Om == B * D * C[i]['V'] / F(B + 1)")
    outs = sorted(((j + 1) % t for j in J))
    for idx, p0 in enumerate(outs):
        p1 = outs[(idx + 1) % len(outs)]
        n = (p1 - p0) % t or t
        A_ = sum((alpha[(p0 + j) % t] for j in range(n)))
        mu = F(3 ** n, 2 ** A_)
        r, s_ = (C[p0]['W'], C[p1]['W'])
        if not C[p1]['Y'] == mu * C[p0]['Y'] + (mu * r + s_ / F(B)) / c:
            raise ValueError("Exact return identity failed: C[p1]['Y'] == mu * C[p0]['Y'] + (mu * r + s_ / F(B)) / c")
        if not v2q(C[p0]['V']) == A_ - H:
            raise ValueError((v2q(C[p0]['V']), A_ - H))
    if k == 1:
        p0 = outs[0]
        rot = alpha[p0:] + alpha[:p0]
        R = rho(rot)
        r0 = C[p0]['W']
        N = 3 ** t + 2 ** (a - H)
        if not r0 == F(c * R, M):
            raise ValueError('Exact return identity failed: r0 == F(c * R, M)')
        if not C[p0]['Y'] == r0 * N / F(c * D):
            raise ValueError("Exact return identity failed: C[p0]['Y'] == r0 * N / F(c * D)")
        if not R < 2 ** (a - H) * F(3, 2) ** t:
            raise ValueError('Exact return identity failed: R < 2 ** (a - H) * F(3, 2) ** t')
        if not r0 > 0:
            raise ValueError('Exact return identity failed: r0 > 0')
    ntest += 1
print('identities verified on', ntest, 'random constant-height words')
if ntest != 391:
    raise ValueError("Incomplete return domain")
