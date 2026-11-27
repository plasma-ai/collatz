"""Joint lattice and prefix inequalities on literal changed-forcing controls."""
import json, math, sys
from fractions import Fraction as F
from math import gcd

def need(c, msg):
    if not c:
        raise SystemExit("FAIL: " + msg)

def v2(x):
    return (x & -x).bit_length() - 1

def oddpart(x):
    return x >> v2(x)

def v3(x):
    c = 0
    while x % 3 == 0:
        x //= 3; c += 1
    return c

def period(w):
    n = len(w)
    for p in range(1, n + 1):
        if n % p == 0 and w == w[p:] + w[:p]:
            return p

def analyse(f, cyc):
    es = []
    K = len(cyc)
    for j, x in enumerate(cyc):
        z = 3 * x + f
        e = v2(z)
        need(z >> e == cyc[(j + 1) % K], "literal cycle")
        es.append(e)
    t, a = K // 2, sum(es) // 2
    hh = [sum((es + es)[j:j + t]) - a for j in range(t)]
    H = abs(hh[0])
    B = 1 << H
    C = B * B - 1
    # oriented pairs at each phase j<t
    pairs = []
    for j in range(t):
        x, y = cyc[j], cyc[j + t]
        l, s = max(x, y), min(x, y)
        need(s < l < B * B * s, "cone")
        S, W = l + B * s, l - B * s
        need((S + W) % 2 == 0 and ((S + W) // 2) % 2 == 1, "grid l odd")
        need((S - W) % (2 * B) == 0 and ((S - W) // (2 * B)) % 2 == 1, "grid sigma odd")
        pairs.append((l, s))
    beta = [(es[j] + es[j + t]) // 2 for j in range(t)]
    rev = [j for j in range(t) if es[j] != es[j + t]]
    r = len(rev)
    need(r % 2 == 1, "odd reversal count")
    for j in rev:
        need(abs(es[j] - es[j + t]) == 2 * H, "reversal gap 2H")
    D, M = (1 << a) - 3 ** t, (1 << a) + 3 ** t
    a0 = a - r * H
    need(a0 >= t, "reduced word positive")
    M0 = (1 << a0) + 3 ** t
    g = gcd(M0, C)
    need(gcd(D, B + 1) * gcd(M, B - 1) == g, "J1 joint conductor")
    Om = C // g
    # J2 laws
    for j in range(t):
        l, s = pairs[j]
        l2, s2 = pairs[(j + 1) % t]
        Dl, Ga = l - s, B * B * s - l
        Dl2, Ga2 = l2 - s2, B * B * s2 - l2
        al = beta[j]
        if j in rev:
            need(Dl2 << (al + H) == 3 * Ga + f * C, "J2 reversal Delta")
            need(Ga2 << (al - H) == 3 * Dl, "J2 reversal Gamma")
        else:
            need(Dl2 << al == 3 * Dl, "J2 normal Delta")
            need(Ga2 << al == 3 * Ga + f * C, "J2 normal Gamma")
    # cuts: phase right after each reversal letter
    cuts = sorted(((j + 1) % t) for j in rev)
    blocks = []
    for i, p in enumerate(cuts):
        q = cuts[(i + 1) % r]
        length = (q - p) % t or t
        letters = [beta[(p + u) % t] for u in range(length)]
        blocks.append((p, length, letters))
    om, T, m = [], [], []
    for (p, length, letters) in blocks:
        l, s = pairs[p]
        Dl = l - s
        A = sum(letters)
        need(v2(Dl) == A - H, "J3 exact valuation")
        w = oddpart(Dl)
        need(w % Om == 0, "J3 Omega divides omega")
        om.append(w); T.append(A - H); m.append(length)
    for i in range(r):
        ip = (i + 1) % r
        need((om[ip] * pow(2, T[ip], C) + pow(3, m[i], C) * om[i]) % C == 0, "J4 congruence")
        im = (i - 1) % r
        letters = blocks[i][2]
        R, P = 0, 0
        for u, al in enumerate(letters):
            R += 3 ** (len(letters) - 1 - u) * (1 << P)
            P += al
        lhs = om[ip] << (T[i] + T[ip] + 2 * H)
        rhs = 3 ** (m[im] + m[i]) * om[im] + f * C * R
        need(lhs == rhs, "J4 double-step law")
    # J5 block element bounds
    for i, (p, length, letters) in enumerate(blocks):
        vi = om[i] // Om
        for u in range(length):
            l, s = pairs[(p + u) % t]
            need(l > (1 << length) * Om * vi, "J5 l bound")
            need(s * g > (1 << length) * vi, "J5 sigma bound")
    # sum period data
    n = period(beta)
    k = t // n
    gam = beta[:n]
    h = sum(e > H for e in gam)
    b = sum(gam)
    res = dict(f=f, H=H, t=t, a=a, r=r, n=n, k=k, h=h, g=g, Omega=Om,
               min_v=min(x // Om for x in om))
    # J6 per-cut prefix bound, and averaged bound with forcing factor
    if h:
        X, Y = 1 << b, 3 ** n
        best = None
        for j in range(n):
            if gam[(j - 1) % n] > H:
                l, s = pairs[j]
                Rad = F((B - 1) * (l + B * s), B + 1)
                tot, cnt = 0, 0
                for u in range(n):
                    tot += gam[(j + u) % n]
                    if gam[(j + u) % n] > H:
                        cnt += 1
                        if Rad < (1 << tot):
                            break
                need(k <= 1 << (cnt - 1) or Rad >= (1 << tot), "J6 per-cut bound")
                if Rad < (1 << tot):
                    best = cnt if best is None else min(best, cnt)
        res["percut_kmax"] = None if best is None else 1 << (best - 1)
        # averaged bound for forcing f: least m with
        # 2^(m b) >= (f (3/2)^n X/(X-Y))^h
        lhs0 = (X - Y) ** h * (1 << (n * h))
        rhs = (f * 3 ** n * X) ** h
        mm = next((mm for mm in range(1, 64) if lhs0 << (mm * b) >= rhs), None)
        if mm is not None and mm <= h:
            need(k <= 1 << (mm - 1), "J6 averaged bound")
        res["avg_m"] = mm
    l, s = pairs[0]
    Wv = l - B*s
    d = F(Wv, f*(B-1)).denominator
    # J8 twisted residue
    Sv = l + B * s
    dz = F(Sv, f * (B + 1)).denominator
    if (B + 1) % dz == 0:
        need(M0 % dz == 0, "J8 sum denominator divides M0")
    if (B - 1) % d == 0:
        need(M0 % d == 0, "J8 difference denominator divides M0")
    res["den_z"], res["den_w"] = dz, d
    return res
