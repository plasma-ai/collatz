"""Exact all-prime content, signed-height and dip tests.

All asserted equalities use integers/Fractions. Logarithms are diagnostics.
Run through the owning evidence/main.py entry point.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, log2
from pathlib import Path
import json
import random


from .checks import require


def word_data(w, base=3, sign=1):
    a, b, e = 1, 1, 0
    for bit in w:
        if bit == '1':
            a *= base
            e *= base
        else:
            e += sign * b
        b *= 2
    A = a - b
    g = gcd(A, e) or 1  # The empty prefix needs only a,b,e.
    return a, b, e, A, g, A // g, e // g


def bezout(a, b):
    aa, bb = abs(a), abs(b)
    old_s, s, old_t, t = 1, 0, 0, 1
    while bb:
        q, r = divmod(aa, bb)
        aa, bb = bb, r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    require(aa == 1, 'primitive Bezout')
    return old_s * (1 if a >= 0 else -1), old_t * (1 if b >= 0 else -1)


def content_test(u, v, base=3, sign=1):
    au, bu, eu, Au, gu, ku, nu = word_data(u, base, sign)
    av, bv, ev, Av, gv, kv, nv = word_data(v, base, sign)
    aw, bw, ew, Aw, gw, kw, nw = word_data(u + v, base, sign)
    d = gcd(gu, gv)
    U, V = gu // d, gv // d
    s, t = bezout(ku, nu)
    r = s * kv + t * nv
    J = ku * nv - nu * kv
    X = av * U + bu * V * r
    prediction = d * gcd(X, J)
    require(prediction == gw, 'all-prime content formula', (u, v, base, sign))
    require(J == 0 or (d * J) % gw == 0, 'determinant divisibility')
    require(gcd(gw // d, U * V) == 1, 'unequal-content primes add nothing')
    return dict(u=u, v=v, base=base, sign=sign, gu=gu, gv=gv, gw=gw,
                inherited=d, new=gw // d, J=J, X=X,
                common_multiplier=gcd(Au, Av))


def all_content_checks():
    words = [''.join(w) for n in range(1, 7) for w in product('01', repeat=n)
             if '1' in w]
    count = 0
    for base, sign in ((3, 1), (3, -1), (5, 1)):
        for u in words:
            for v in words:
                content_test(u, v, base, sign)
                count += 1
    # Longer random primitive words and repeated words check large factors.
    rng = random.Random(4300)
    for _ in range(1000):
        u = '1' + ''.join(rng.choice('01') for _ in range(rng.randrange(1, 75)))
        v = '1' + ''.join(rng.choice('01') for _ in range(rng.randrange(1, 75)))
        content_test(u * rng.randrange(1, 6), v * rng.randrange(1, 6))
        count += 1
    common = [content_test('110' * k, '101' * k) for k in (1, 2, 4, 8, 16, 32)]
    return dict(pairs=count, equal_multiplier_family=common)


def signed_budget(tape, t, s):
    ap, bp, ep, _, _, _, _ = word_data(tape[:t])
    a, b, e, A, g, k, nn = word_data(tape[t:s])
    require('1' in tape[t:s], 'nonzero odd count')
    raw_a, raw_b = A * ap, A * ep + bp * e
    G = gcd(raw_a, raw_b)
    a0, b0 = raw_a // G, raw_b // G
    H = abs(a0) + abs(b0)
    P, R = F(ap, bp), F(ep, bp)
    lam, dep = F(a, b), F(e, b)
    D = (lam - 1) * (P + R) + dep
    K = abs(lam - 1) * P + abs((lam - 1) * R + dep)
    require(F(H, bp * b) == K / G, 'signed height')
    if A > 0:
        require(K == D and D > 0, 'expanding height')
    else:
        require(K == max(D + 2 * (1 - lam) * P, -D), 'contracting height')
    require(K >= abs(D), 'absolute difference lower bound')
    M = s
    while M < len(tape) and tape[M] == tape[t + (M - t) % (s - t)]:
        M += 1
    if M == len(tape):
        return None
    return dict(t=t, s=s, A=A, H=H, M=M, surplus=M-log2(H),
                log_Yt=log2(P+R), log_Pt=log2(P), G=G,
                D=str(D), K=str(K))


def all_signed_checks():
    rng = random.Random(4301)
    tape = ''.join(rng.choice(('10', '110', '1110', '100', '0')) for _ in range(100))
    count = pos = neg = 0
    best_gain = None
    for t in range(0, len(tape)-61, 3):
        for s in range(t+1, min(t+60, len(tape)-1)):
            if '1' not in tape[t:s]:
                continue
            row = signed_budget(tape, t, s)
            count += 1
            if row is None:
                continue
            if row['A'] > 0:
                pos += 1
            else:
                neg += 1
                if best_gain is None or row['surplus'] > best_gain['surplus']:
                    best_gain = row
    return dict(pairs=count, expanding=pos, contracting=neg, best_contracting=best_gain)


def dip_test(prefix, w):
    ap, bp, ep, _, _, _, _ = word_data(prefix)
    Yt = F(ap+ep, bp)
    a, b, e, A, g, k, nn = word_data(w)
    if A <= 0:
        return None
    lam = F(a, b)
    Z = F(e, A)
    if Z < Yt:
        return None
    y = Yt
    ys = [y]
    for bit in w:
        y = F(3, 2) * y if bit == '1' else (y+1)/2
        ys.append(y)
    # Exact same witness as the proof: maximize the suffix multiplier after a zero.
    candidates = [(F(3**w[i+1:].count('1'), 2**len(w[i+1:])), i+1)
                  for i, bit in enumerate(w) if bit == '0']
    Lambda, j = max(candidates)
    cap = F(len(w), 2) * (2*lam-1)/(lam-1)
    require(ys[j] <= cap, 'dip lemma', (prefix, w, j))
    if lam >= 2:
        require(ys[j] <= F(3*len(w), 2), 'unconditional strong-expansion dip')
    return dict(prefix=prefix, w=w, L=len(w), j=j, Yt=str(Yt), Z=str(Z),
                Yj=str(ys[j]), bound=str(cap), lam=str(lam))


def all_dip_checks():
    count = 0
    witnesses = []
    for prefix in ('', '1'*4, '1'*10, '110'*12):
        for n in range(2, 12):
            for bits in product('01', repeat=n):
                row = dip_test(prefix, ''.join(bits))
                if row:
                    count += 1
                    if len(witnesses) < 3 or (prefix and row['j'] > 5 and len(witnesses) < 6):
                        witnesses.append(row)
    planted = []
    # Drop to a prescribed large floor, then recover; no infinitely-small dip is presumed.
    for m in (10, 20, 40, 80):
        prefix = '1110' * m
        ap, bp, ep, *_ = word_data(prefix)
        floor_log = m // 5
        zero_len = max(1, int(log2(F(ap+ep, bp))) - floor_log)
        # First expansion above one after the drop; then an extra 01 mismatch.
        ones = 1
        while 3**ones <= 2**(zero_len+ones):
            ones += 1
        w = '0'*zero_len + '1'*ones
        tape = prefix + w + '011001110100'
        row = signed_budget(tape, len(prefix), len(prefix)+len(w))
        dp = dip_test(prefix, w)
        planted.append(dict(m=m, zeros=zero_len, ones=ones, dip=dp, form=row))
    return dict(near_balance_cases=count, witnesses=witnesses, planted=planted)
