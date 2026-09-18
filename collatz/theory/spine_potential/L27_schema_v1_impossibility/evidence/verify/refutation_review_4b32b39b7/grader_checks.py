#!/usr/bin/env python3
"""Grader spot checks for L27 -- independent of author and reviewer code.

Primitives differ from both: trailing ones by binary-string rstrip;
class-determined windows by member SAMPLING (not the (B1) iterator);
partitions generated as random complete prefix codes.
Exact integer / Fraction arithmetic. Exit 0 iff all checks pass.
"""
import random, sys
from fractions import Fraction
random.seed(7)
bad = []
def chk(name, ok):
    print(('ok  ' if ok else 'FAIL') + ' ' + name)
    if not ok: bad.append(name)

def t(n):  # trailing ones via string
    b = bin(n)
    return len(b) - len(b.rstrip('1'))
def v2(n):
    return len(bin(n)) - len(bin(n).rstrip('0'))
def syr(n):
    y = 3*n + 1; v = v2(y); return y >> v, v

# Load-bearing step 1: (D2) exact drop, odd n < 2^20, plus (D3) affine identity
ok = True
for n in range(3, 2**20, 4):          # t(n) >= 2 iff n = 3 mod 4
    m = t(n); s, v = syr(n)
    if v != 1 or t(s) != m - 1: ok = False; break
chk('(D2) v = 1 and t drops by exactly 1 for every odd n < 2^20 with t >= 2', ok)
ok = True
for L in range(1, 16):
    for m in range(L+1, L+6):
        for u in (0, 1, 2, 3, 12345, 2**30 + 1):
            n = 2**m - 1 + 2**(m+1)*u; x = n; vals = []
            for _ in range(L):
                x, v = syr(x); vals.append(v)
            if vals != [1]*L or 2**L * x != 3**L * n + 3**L - 2**L or t(x) != m - L: ok = False
chk('(D3) all-ones window, 2^L Syr^L(n) = 3^L n + 3^L - 2^L, t drop = L (L <= 15)', ok)

# Load-bearing step 2: (ii) forced class on random partitions (prefix codes)
def det_window(r, d, samples=40, maxL=40):
    """Class-determined valuations by SAMPLING members r + 2^d k."""
    seqs = []
    for k in range(samples):
        x = r + 2**d * k; vs = []
        for _ in range(maxL):
            x, v = syr(x); vs.append(v)
        seqs.append(vs)
    L = 0
    while L < maxL and len({s[L] for s in seqs}) == 1: L += 1
    return seqs[0][:L]
def end_res(r, d, L):
    x = r
    for _ in range(L): x, _ = syr(x)
    return x
def random_prefix_code(maxd):
    leaves, stack = [], [(1, 1)]
    while stack:
        r, d = stack.pop()
        if d < maxd and random.random() < 0.65:
            stack += [(r, d+1), (r + 2**d, d+1)]
        else: leaves.append((r, d))
    return leaves
ok = True; ncls = 0
for trial in range(300):
    cl = random_prefix_code(random.randint(2, 10)); ncls += len(cl)
    # partition check on odd n < 2^12
    cover = {}
    for r, d in cl:
        for n in range(r, 2**12, 2**d): cover[n] = cover.get(n, 0) + 1
    if any(cover.get(n, 0) != 1 for n in range(1, 2**12, 2)): ok = False; print('partition bug'); break
    dstar = max(d for _, d in cl); n0 = 2**(dstar+1) - 1
    hold = [(r, d) for r, d in cl if n0 % 2**d == r]
    if len(hold) != 1: ok = False; break
    r, d = hold[0]
    if r != 2**d - 1: ok = False; print('holder not all-ones', r, d)
    w = det_window(r, d)
    if w != [1]*(d-1): ok = False; print('window not d-1 ones', r, d, w)
    tau = random.randint(0, min(d for _, d in cl))
    q = Fraction(random.randint(1, 999999), 10**6)
    g = {res: Fraction(random.randint(1, 10**7), random.randint(1, 10**7)) for res in range(1, 2**tau, 2)} if tau else None
    for L in range(1, len(w)+1):
        s = L
        if s > d - 1 or d - s < tau: continue
        e = end_res(r, d, L)
        gs = g[r % 2**tau] if tau else Fraction(1); ge = g[e % 2**tau] if tau else Fraction(1)
        K = q*gs*2**s - 3**L*ge
        if not (gs == ge and K < 0): ok = False; print('K not negative or gauge mismatch', r, d, L, K)
chk(f'(ii) 300 random partitions ({ncls} classes): holder of 2^(d*+1)-1 is -1 mod 2^d, window = d-1 ones, K < 0 with g_start = g_end', ok)
# depth-1 lone class: block 1 undetermined
chk('(C2) fails at depth 1: block 1 of (1,1) is not class-determined', det_window(1, 1) == [])
# alpha = 1 threshold reading of (C4): N_c = ceil(rho g_end / K) is the exact decrease threshold for Phi = n*gamma
import math
ok = True; tested = 0
for trial in range(400):
    d = random.randint(2, 9); r = random.randrange(1, 2**d, 2); tau = random.randint(0, d)
    g = {res: Fraction(random.randint(1, 50), random.randint(1, 50)) for res in range(1, 2**tau, 2)} if tau else None
    q = Fraction(random.randint(600, 999), 1000)
    w = det_window(r, d)
    for L in range(1, len(w)+1):
        s = sum(w[:L])
        if s > d - 1 or d - s < tau: continue
        e = end_res(r, d, L)
        gs = g[r % 2**tau] if tau else Fraction(1); ge = g[e % 2**tau] if tau else Fraction(1)
        K = q*gs*2**s - 3**L*ge
        if K <= 0: continue
        rho = 2**s * e - 3**L * r
        Nc = max(1, math.ceil(Fraction(rho) * ge / K)); tested += 1
        for k in range(50):
            n = r + 2**d * k; x = n
            for _ in range(L): x, _ = syr(x)
            if (x * ge <= q * n * gs) != (n >= Nc): ok = False
chk(f'(C4) threshold N_c is the exact Phi = n*gamma decrease threshold on {tested} good (class, L) pairs', ok)
print('ALL GRADER CHECKS PASS' if not bad else f'FAILURES: {bad}')
sys.exit(1 if bad else 0)
