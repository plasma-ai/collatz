#!/usr/bin/env python3
"""TIF* digit-rigidity survey probes. Exact integer arithmetic throughout."""

def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

# ---------------- PROBE 1: the Bernstein dictionary  ----------------
# nu(w) = lim(-C_N 3^{-O_N})  vs  Bernstein Phi(w) = -sum_i 2^{a_i} 3^{-(i+1)}
print("PROBE 1: nu(w) == Bernstein Phi(word-as-2adic) == n  (mod 2^N)")
NLET = 120
for n in (7, 27, 703, 26623):
    x, w = n, []
    for _ in range(NLET):
        w.append(x % 2)
        x = T(x)
    # corpus recursion: C_{k+1} = 3^{w_k} C_k + w_k 2^k ; O_N = sum w_k
    C, O = 0, 0
    xs = n
    ok_cyl = True
    for k in range(NLET):
        # check cylinder identity 2^k x_k = 3^{O_k} n + C_k at every prefix
        pass
    # recompute orbit alongside
    xk = n
    C, O = 0, 0
    for k in range(NLET):
        if 2**k * xk != 3**O * n + C:
            ok_cyl = False
        wk = xk % 2
        C = 3**wk * C + wk * 2**k
        O += wk
        xk = T(xk)
    M = 2**NLET
    inv3O = pow(3, -O, M)          # 3^{-O_N} mod 2^N
    R_N = (-C * inv3O) % M         # corpus residue
    # Bernstein series: ones positions a_i (i-th one gets 3^{-(i+1)})
    phi = 0
    i = 0
    for k, wk in enumerate(w):
        if wk:
            phi = (phi - 2**k * pow(3, -(i + 1), M)) % M
            i += 1
    print(f"  n={n:6d}: cylinder@allN={ok_cyl}, R_N==n mod 2^N: {R_N == n % M}, "
          f"Phi==n mod 2^N: {phi == n % M}, ones={O}, Phi==n mod 2 (BL 1.4): {phi % 2 == n % 2}")

# ---------------- PROBE 2: sparse-landing v3 records ----------------
# Enemy needs v3(m' 2^A - (2^g - 1)) >= d ~ 0.63*(A) at a deep hop landing on m'.
# Records for sparse m' should stay O(log A) (LTE for m'=1; two-log/subspace beyond).
print("\nPROBE 2: max v3(m'*2^A - (2^g-1)) over 1<=g<=12, A<=1500, sparse m'")
K = 64
P3 = 3**K
def v3(z, cap=K):
    if z == 0:
        return cap
    v = 0
    while z % 3 == 0 and v < cap:
        z //= 3
        v += 1
    return v
import math
for mp in (1, 3, 5, 9, 17, 257, 65537):
    best = (0, None)
    for g in range(1, 13):
        s = 2**g - 1
        for A in range(g + 1, 1501):
            w_ = (mp * pow(2, A, P3) - s) % P3
            v = v3(w_)
            if v > best[0]:
                best = (v, (A, g))
    A, g = best[1]
    need = int((A - g) / math.log2(3))
    print(f"  m'={mp:6d} (s_2={bin(mp).count('1')}): record v3={best[0]:2d} at (A,g)=({A},{g}); "
          f"enemy needs ~{need}; 4*ln(A)={4*math.log(A):.1f}")

# ---------------- PROBE 3: the Stewart hop channel on the orbit of 27 ----------------
print("\nPROBE 3: hop identity digit decomposition on the orbit of 27")
def s2(z):
    return bin(z).count("1")
def s3(z):
    c = 0
    while z:
        if z % 3:
            c += 1
        z //= 3
    return c
def anchor_hops(n, maxsteps=1000):
    """walk shortcut orbit; anchors are x = 2^d m - 1 entries (odd runs)."""
    hops = []
    x = n
    steps = 0
    # find first anchor: x odd with v2(x+1)=d
    while steps < maxsteps and x != 1:
        if x % 2 == 1:
            d = 0
            y = x + 1
            while y % 2 == 0:
                y //= 2
                d += 1
            m = y
            # run d odd steps then g halvings to next anchor
            z = x
            for _ in range(d):
                z = T(z)
            # now z even: count gap
            g = 0
            while z % 2 == 0:
                z = T(z)
                g += 1
            # z is next anchor start
            y2 = z + 1
            d2 = 0
            while y2 % 2 == 0:
                y2 //= 2
                d2 += 1
            m2 = y2
            hops.append((d, m, g, d2, m2))
            x = z
            steps += d + g
            if z == 1:
                break
        else:
            x = T(x)
            steps += 1
    return hops
hops = anchor_hops(27)
bad = 0
print("   d  m        g  d'  m'      s2(m') s3(m) s3(2^g-1) s2(B) s3(B)  loglogB")
for (d, m, g, d2, m2) in hops[:12]:
    B = 3**d * m + (2**g - 1)
    assert B == 2**(d2 + g) * m2, (d, m, g, d2, m2)
    sep = (2**g - 1) < 3**d
    ok = (s2(B) == s2(m2)) and ((s3(B) == s3(m) + s3(2**g - 1)) if sep else True)
    if not ok:
        bad += 1
    llB = math.log(math.log(B)) if B > 3 else 0.0
    print(f"  {d:2d} {m:8d} {g:2d} {d2:3d} {m2:7d}   {s2(m2):3d}   {s3(m):3d}    {s3(2**g-1):3d}"
          f"     {s2(B):3d}  {s3(B):3d}   {llB:5.2f}  sep={sep} ok={ok}")
print(f"  total hops={len(hops)}, decomposition failures on separated face: {bad}")

# and the全 orbit check over many seeds: does s2(B)=s2(m') & s3-split ever fail on separated face?
fails = 0
tot = 0
for n in range(3, 20001, 2):
    for (d, m, g, d2, m2) in anchor_hops(n, maxsteps=100000):
        B = 3**d * m + (2**g - 1)
        if (2**g - 1) < 3**d:
            tot += 1
            if s2(B) != s2(m2) or s3(B) != s3(m) + s3(2**g - 1):
                fails += 1
print(f"  seeds 3..19999 odd: separated-face hops={tot}, decomposition failures={fails}")
