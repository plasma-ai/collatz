"""Grader spot-check for L335 as of 2026-09-18: exercise the (b)->(c) mechanism
arc by arc (own implementation, exact rationals), a third route to p_j(m)
(sampled itineraries), the pointwise no-11 fact, and the (e)/(f) constants."""
from fractions import Fraction as F
import sys
J = int(sys.argv[1]) if len(sys.argv) > 1 else 14

def gamma(j): return F(2**(j+2) - 1, 3)
def emin(L): m = L - 1; return m + m // 2
def lstar(j):
    L = 2
    while emin(L) < j + 1: L += 1
    return L
def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c
def syr(x):
    y = 3 * x + 1; v = v2(y); return y >> v, v
def letter(j, x): return 1 if x < gamma(j) else 2
def fmap(j, x): return F(3 * x + 1, 2) if x < gamma(j) else F(3 * x + 1, 4)
def itinerary(j, x, m):
    w = []
    for _ in range(m):
        w.append(letter(j, x)); x = fmap(j, x)
    return tuple(w)
def cuts(j, m):
    """S_m = {seam} u {f^{-k}(gamma): 0 <= k <= m-1}, own backward chain."""
    g = gamma(j); lo, hi = F(2**j), F(2**(j+1))
    S = {lo}
    cur = g
    for k in range(m):
        if cur is None: break
        S.add(cur)
        x1, x2 = F(2 * cur - 1, 3), F(4 * cur - 1, 3)
        cands = [x for x in (x1,) if lo <= x < g] + [x for x in (x2,) if g <= x < hi]
        assert len(cands) <= 1
        cur = cands[0] if cands else None
    return sorted(S)
def dwell(j, x):
    lo, hi = 2**j, 2**(j+1); c = 0
    while lo <= x < hi:
        c += 1; x, _ = syr(x)
    return c

# 0. pointwise no-11: f maps the letter-1 cell into the letter-2 cell, exactly
print("no-11 pointwise ((3 2^j+1)/2 >= gamma_j), j=2..200:",
      all(F(3 * 2**j + 1, 2) >= gamma(j) for j in range(2, 201)))

# 1. the (c) mechanism arc by arc
mech_bad = []; worst = F(0)
for j in range(2, J + 1):
    lo, hi = 2**j, 2**(j+1)
    odd = list(range(lo + 1, hi, 2))
    dw = {x: dwell(j, x) for x in odd}
    top = max(dw.values())
    for L in range(2, top + 2):
        m = L - 1
        S = cuts(j, m)
        arcs = [(S[i], S[i+1] if i + 1 < len(S) else F(hi)) for i in range(len(S))]
        assert len(arcs) <= L and sum(b - a for a, b in arcs) == 2**j
        realizers = [x for x in odd if dw[x] >= L]
        total_bound = F(0); counted = 0
        for a, b in arcs:
            w = itinerary(j, a, m)            # right-continuity: the cut point's own itinerary
            xs = [x for x in realizers if a <= x < b]
            counted += len(xs)
            # (i) integer letters equal the arc's itinerary; (ii) word legal, E_w >= E_min
            for x in xs:
                p, word = x, []
                for _ in range(m):
                    p, v = syr(p); word.append(v)
                if tuple(word) != w: mech_bad.append(('letters', j, L, x, tuple(word), w))
            if '11' in ''.join(map(str, w)) or sum(w) < emin(L): mech_bad.append(('word', j, L, w))
            E = sum(w)
            # (iii) all realizers in the arc share a residue class mod 2^E (Lemma T)
            if len({x % 2**E for x in xs}) > 1: mech_bad.append(('residue', j, L, (a, b), xs))
            # (iv) per-arc count <= floor(len/2^E) + 1
            if len(xs) > (b - a) / 2**E + 1: mech_bad.append(('arccount', j, L, (a, b), len(xs)))
            total_bound += (b - a) / 2**E + 1
        assert counted == len(realizers)
        # (v) the assembled bound is below the stated law
        if not (len(realizers) <= total_bound <= F(2**j, 2**emin(L)) + L):
            mech_bad.append(('assembly', j, L, len(realizers), total_bound))
        if realizers: worst = max(worst, F(len(realizers)) / (F(2**j, 2**emin(L)) + L))
print(f"(c) mechanism arc-by-arc (letters, no-11, residue pinning, per-arc count, assembly), j=2..{J}:",
      "OK" if not mech_bad else mech_bad[:5])
print("    tightest N_j(L)/(2^(j-Emin)+L):", float(worst))

# 2. third route to p_j(m): itineraries of sampled points (denominator 64) and all odd integers
samp_bad = []; sharp_hits = 0; cells = 0
for j in range(2, 13):
    lo, hi = 2**j, 2**(j+1)
    pts = [F(n, 64) for n in range(64 * lo, 64 * hi)]
    for m in range(1, 15):
        its = {itinerary(j, x, m) for x in pts}
        if len(its) > m + 1: samp_bad.append((j, m, len(its)))
        cells += 1; sharp_hits += (len(its) == m + 1)
print("(b) sampled itineraries (denominator 64), j=2..12, m<=14: count <= m+1:",
      "OK" if not samp_bad else samp_bad[:5], f"; sample attains m+1 at {sharp_hits}/{cells} (j,m)")

# 3. (d) and (e), (f) constants, exact
print("(d) L*(j) <= (2/3)(j+1)+2 for j<=20000:", all(3 * lstar(j) <= 2 * (j + 1) + 6 for j in range(2, 20001)))
def tail(L0): return F(12, 7) / 8**(L0 // 2) if L0 % 2 == 0 else F(5, 7) / 8**((L0 - 1) // 2)
def dp(L0): return L0 * F(1, 2**emin(L0)) + tail(L0)
print("(e) tail recurrence tail(L0) = 2^-Emin(L0+1) + tail(L0+1), L0=2..80:",
      all(tail(L0) == F(1, 2**emin(L0 + 1)) + tail(L0 + 1) for L0 in range(2, 81)))
print("(e) displays:", dp(5) == F(5, 56), dp(10) == F(73, 57344), dp(15) == F(55, 7340032), dp(20) == F(143, 1879048192),
      dp(10) < F(13, 10**4), dp(15) < F(8, 10**6), dp(20) < F(8, 10**8))
mass_bad = []
for j in range(2, J + 1):
    ds = [dwell(j, x) for x in range(2**j + 1, 2**(j+1), 2)]; ls = lstar(j)
    for L0 in range(2, ls):
        mass = F(sum(d for d in ds if L0 <= d < ls), 2**j)
        Q = L0**2 + sum(range(L0 + 1, ls))
        if mass > dp(L0) + F(Q, 2**j): mass_bad.append((j, L0))
print(f"(e) mass bound, every 2<=L0<L*(j), j<=J={J}:", "OK" if not mass_bad else mass_bad[:5])
partial = sum(F(lstar(j), (j + 1)**3) for j in range(2, 301))
print("(f) 13/12 certificate:", partial + F(1, 301) <= F(13, 12), float(partial + F(1, 301)))
# comparison: exact re-derivation of the seven points over j,L <= 120
def W(m):
    t = [1, 2, 3, 4]
    for k in range(4, m + 1): t.append(t[k-2] + t[k-3])
    return t[m]
wins = sorted((j, L) for j in range(2, 121) for L in range(2, 121)
              if W(L - 1) * max(1, 2 * F(2**j, 2**emin(L))) < F(2**j, 2**emin(L)) + L)
beats = all(F(2**j, 2**emin(L)) + L < W(L - 1) * max(1, 2 * F(2**j, 2**emin(L)))
            for j in range(2, 121) for L in range(6, 121))
print("(c) comparison: old wins exactly at", wins, "; new < old for all L>=6 (j,L<=120):", beats)
