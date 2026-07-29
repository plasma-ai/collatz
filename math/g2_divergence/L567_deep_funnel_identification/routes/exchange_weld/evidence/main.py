#!/usr/bin/env python3
"""Exchange-weld probe. Exact integers; exit 0 = all green.
P1 exchange identity/class/minimality/NPT; P2 degeneracy census; P3 F1 +
boundary 4; P4 rung-(8,5) label read; P5 creature at (27,17); P6 factor-4."""
from math import gcd
from itertools import product
import sys

ok = True
def check(c, m):
    global ok
    if not c: ok = False; print("FAIL:", m)

def word_data(w):
    tau, A, c, Ai = len(w), sum(w), 0, 0
    for i, a in enumerate(w):
        c += 3 ** (tau - (i + 1)) * 2 ** Ai; Ai += a
    return tau, A, c, 2 ** A - 3 ** tau

def rep(z, M):
    r = z % M
    return r if r else M

def gamma_mod(w, mod3):
    tau, A, c, D = word_data(w)
    return (c * pow(2, -A, mod3)) % mod3

# P1 -----------------------------------------------------------------
for P in [(1,1,2),(1,3),(2,3),(1,1,1,2),(2,1,1,1),(3,),(4,),(1,2,2),(2,2,1)]:
    p, A, cP, DP = word_data(list(P))
    for m in range(1, 6):
        L = 3 ** (p * m)
        mw = rep(gamma_mod(list(P) * m, L), L)
        for j in (0, 1, 5):
            check((DP * (mw + j * L) - cP) % L == 0, f"P1 div {P},{m}")
        g = (DP * mw - cP) // L
        check(g % abs(DP) == (-cP * pow(3, -(p*m), abs(DP))) % abs(DP), f"P1 cls3 {P},{m}")
        check(g % abs(DP) == (-cP * pow(2, -(A*m), abs(DP))) % abs(DP), f"P1 cls2 {P},{m}")
        if DP > 0:
            check((cP + L*g) // DP > 0 and (cP + L*(g - abs(DP))) <= 0, f"P1 side {P},{m}")
        else:
            check((cP + L*g) < 0 and (cP + L*(g + abs(DP))) >= 0, f"P1 side {P},{m}")
        check(mw >= (L - abs(cP)) / abs(DP), f"P1 NPT {P},{m}")

# P2 -----------------------------------------------------------------
def primitive(w):
    return all(w != w[:q] * (len(w)//q) for q in range(1, len(w)) if len(w) % q == 0)
degen = []
for n in range(1, 8):
    for w in product(range(1, 5), repeat=n):
        if not primitive(w): continue
        tau, A, c, D = word_data(list(w))
        d = abs(D) // gcd(c, abs(D))
        check((d == 1) == (c % D == 0), f"P2 {w}")
        if d == 1: degen.append((w, c // D))
want = {(1,): -1, (2,): 1, (1,2): -5, (2,1): -7}
check(all(x in dict(degen).items() for x in want.items()), "P2 small fibers")
check(sorted(x for w, x in degen if len(w) == 7) == [-91,-61,-55,-41,-37,-25,-17], "P2 17-family")

# P3 -----------------------------------------------------------------
for k1 in (1,2,3,4):
    for k2 in (0,1,2,5):
        w = [1,2]*k1 + [2] + [1,2]*k2
        tau, A, c, D = word_data(w)
        mw = rep(gamma_mod(w, 3**tau), 3**tau)
        M = rep(pow(2, -(3*k2+1), 3**(2*k1)), 3**(2*k1))
        check(mw + 5 == 3**(2*k2+1) * M, f"P3 {k1},{k2}")
check(rep(pow(2, 2, 3**6), 3**6) == 4, "P3 boundary 4")

# P4 -----------------------------------------------------------------
n4 = 0
for w in product(range(1, 5), repeat=5):
    if sum(w) != 8: continue
    tau, A, c, D = word_data(list(w))
    if D != 13: continue
    n4 += 1
    cos = {(pow(5,-1,13) * s * pow(2,i,13)) % 13 for i in range(12) for s in (1,12)}
    check((-c) % 13 in cos, f"P4 {w}")
check(n4 == 35, "P4 word count")

# P5 -----------------------------------------------------------------
Dc = 2**27 - 3**17; check(Dc == 5077565, "P5 conductor")
n = n0 = 2273747284; par = []; vals = [n0]
for _ in range(27):
    if n % 2 == 0: par.append(0); n //= 2
    else: par.append(1); n = (3*n + Dc) // 2
    vals.append(n)
check(n == n0 and sum(par) == 17, "P5 closes 27 steps / 17 odd")
idx = [i for i, q in enumerate(par) if q]
word = [ (idx[(j+1) % 17] - i) % 27 for j, i in enumerate(idx) ]
check(sorted(word) == sorted([2,1]*8 + [3]), "P5 word shape (2,1)^8 with one 3-defect")
tau, A, cC, DC = word_data(word)
check(DC == Dc and gcd(cC, Dc) == 1, "P5 D_P and gcd")
L = 3**17; mw = rep(gamma_mod(word, L), L); g = DC * mw - cC
check(g % L == 0, "P5 div"); g //= L
check(g % Dc == (-cC * pow(3, -17, Dc)) % Dc == (-cC * pow(2, -27, Dc)) % Dc, "P5 class")
odds = {v for v in vals[:27] if v % 2}
rots = {word_data(word[r:] + word[:r])[2] for r in range(17)}
check(odds == rots, "P5 planted realizers = rotation carries")

# P6 -----------------------------------------------------------------
nn = 8; Mod = 3**nn; Pn = 2 * 3**(nn-2)
Mv = {k: rep(pow(2, -(1+3*k), Mod), Mod) for k in range(-1, Pn)}
check(Mv[Pn-1] == 4 and min(Mv[k] for k in range(Pn)) == 4, "P6 L561(c)")
worst = 0
for c0 in (1, 3, 10, 50):
    for Lw in (4, 8, 16):
        seg = min(Mv[k] for k in range(c0, c0+Lw))
        full = min(rep(pow(2, e, Mod), Mod)
                   for e in range(-(1+3*(c0+Lw-1)), -(1+3*c0) + 1))
        check(seg >= full, "P6 subset"); worst = max(worst, seg/full)
check(abs(worst - 4.0) < 1e-9, "P6 factor 4 attained")

print("ALL GREEN" if ok else "FAILURES"); sys.exit(0 if ok else 1)
