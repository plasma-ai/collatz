"""Reviewer leg for L335 (c)-(f): own implementation, exact arithmetic.

(c) exhaustive dwell census over full blocks j = 2..J (J from argv, default 20):
    N_j(L) <= 2^{j-E_min(L)} + L for every L; report the tightest ratio.
(d) H_j <= L*(j); exact L*(j) vs (2/3)(j+1)+3 and the sharper +2, j <= 10^5.
(e) tails (closed form vs brute-force partial sums), display values,
    census-mass bound for EVERY 2 <= L_0 < L*(j) on the censused blocks.
(c) comparison grid for j = 2..400, L = 2..400 (all j: algebraic proof
    re-derived separately); W(m) by brute-force enumeration for m <= 16.
(f) 13/12 certificate; trivial cap terms; j^{2+eps} criterion.
Orbit corollary on several convergent (distinct-values) orbits.
"""
from fractions import Fraction as F
import sys, itertools
J = int(sys.argv[1]) if len(sys.argv) > 1 else 20

def emin(L): m = L-1; return m + m//2
_LS = [None, None]
_L = 2
for _j in range(2, 200002):
    while emin(_L) < _j + 1: _L += 1
    _LS.append(_L)
def lstar(j): return _LS[j]
def v2(n):
    c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c

# W(m) brute force and by recurrence
def W_brute(m):
    if m == 0: return 1
    n = 0
    for w in itertools.product('12', repeat=m):
        s = ''.join(w)
        if '11' not in s and '222' not in s: n += 1
    return n
def W_rec(m):
    t = [1, 2, 3, 4]
    for k in range(4, m+1): t.append(t[k-2] + t[k-3])
    return t[m]
print("W brute == recurrence, m<=16:", all(W_brute(m) == W_rec(m) for m in range(17)), [W_rec(m) for m in range(9)])
print("W(m+1)-W(m) == W(m-4) for m=5..60:", all(W_rec(m+1)-W_rec(m) == W_rec(m-4) for m in range(5, 61)))
print("W(L-1) >= L+1 for L=6..200:", all(W_rec(L-1) >= L+1 for L in range(6, 201)))

# ---------- census ----------
def dwell(j, x):
    lo, hi = 2**j, 2**(j+1); c = 0
    while lo <= x < hi:
        c += 1
        y = 3*x + 1
        x = y >> v2(y)
    return c

census = {}
law_bad = []; hover_bad = []; tight = (F(0), None); hovers = {}
for j in range(2, J+1):
    ds = [dwell(j, x) for x in range(2**j + 1, 2**(j+1), 2)]
    census[j] = ds
    top = max(ds)
    for L in range(2, top + 2):
        N = sum(1 for d in ds if d >= L)
        bound = F(2**j, 2**emin(L)) + L
        if N > bound: law_bad.append((j, L, N, bound))
        if N and F(N)/bound > tight[0]: tight = (F(N)/bound, (j, L, N, bound))
    ls = lstar(j)
    H = sum(1 for d in ds if d >= ls)
    hovers[j] = (H, ls, top)
    if H > ls: hover_bad.append((j, H, ls))
print(f"(c) law N_j(L) <= 2^(j-Emin)+L, exhaustive j=2..{J}:", "OK" if not law_bad else law_bad[:5])
print("    tightest N/bound:", float(tight[0]), tight[1])
print(f"(d) H_j <= L*(j), j=2..{J}:", "OK" if not hover_bad else hover_bad)
print("    (H_j, L*(j), max dwell) per j:", hovers)

# ---------- (d) L* exact vs display ----------
ls_bad = [j for j in range(2, 100001) if not (3*lstar(j) <= 2*(j+1) + 9)]
ls_bad2 = [j for j in range(2, 100001) if not (3*lstar(j) <= 2*(j+1) + 6)]
print("(d) L*(j) <= (2/3)(j+1)+3 for j<=1e5:", "OK" if not ls_bad else ls_bad[:5], "; sharper +2:", "OK" if not ls_bad2 else ls_bad2[:5])
print("    L*(j) for j=2..20:", [lstar(j) for j in range(2, 21)])
print("    max of L*(j) - (2/3)(j+1) over j<=1e5:", max(F(lstar(j)) - F(2*(j+1), 3) for j in range(2, 100001)))

# ---------- (e) ----------
def tail_closed(L0):
    return F(12, 7)/8**(L0//2) if L0 % 2 == 0 else F(5, 7)/8**((L0-1)//2)
def tail_brute(L0, terms=400):
    return sum(F(1, 2**emin(L)) for L in range(L0+1, L0+1+terms))
tb = []
for L0 in range(2, 41):
    exact = tail_closed(L0); approx = tail_brute(L0)
    # brute partial sum is below the closed form by a geometric remainder < 2^{-E_min(L0+401)} * 4
    if not (approx < exact <= approx + F(4, 2**emin(L0+401))): tb.append((L0, float(exact), float(approx)))
print("(e) tail closed forms bracket brute partial sums, L0=2..40:", "OK" if not tb else tb[:5])
def dprime(L0): return L0*F(1, 2**emin(L0)) + tail_closed(L0)
disp = [(dprime(5), F(5,56)), (dprime(10), F(73,57344)), (dprime(15), F(55,7340032)), (dprime(20), F(143,1879048192))]
print("(e) display values exact:", all(a == b for a, b in disp),
      "; decimal bounds:", dprime(10) < F(13, 10**4), dprime(15) < F(8, 10**6), dprime(20) < F(8, 10**8))
print("    E_min(5,10,15,20) =", [emin(L) for L in (5, 10, 15, 20)])
mass_bad = []; mass_tight = (F(0), None)
for j in range(2, J+1):
    ds = census[j]; ls = lstar(j)
    for L0 in range(2, ls):
        mass = F(sum(d for d in ds if L0 <= d < ls), 2**j)
        Q = L0**2 + sum(range(L0+1, ls))
        assert Q <= L0**2 + F(ls**2, 2)
        bound = dprime(L0) + F(Q, 2**j)
        if mass > bound: mass_bad.append((j, L0, mass, bound))
        if mass and mass/bound > mass_tight[0]: mass_tight = (mass/bound, (j, L0, float(mass), float(bound)))
print(f"(e) census-mass bound for every 2<=L0<L*(j), j=2..{J}:", "OK" if not mass_bad else mass_bad[:5], "; tightest ratio:", float(mass_tight[0]), mass_tight[1])
# summability of Q_j 2^-j: Q_j <= L0^2 + L*^2/2 = O(j^2)
print("(e) sum_{j=2}^{2000} (L*(j)^2/2) 2^-j converges (partial sum, float):", float(sum(F(lstar(j)**2, 2*2**j) for j in range(2, 2001))))

# ---------- comparison grid ----------
old_wins = set(); beats_bad = []
for j in range(2, 401):
    for L in range(2, 401):
        t = F(2**j, 2**emin(L)); new = t + L; old = W_rec(L-1)*max(1, 2*t)
        if old < new: old_wins.add((j, L))
        if old == new: beats_bad.append(('tie', j, L))
        if L >= 6 and not new < old: beats_bad.append((j, L))
print("(c) grid j,L <= 400: new < old for all L>=6, no ties:", "OK" if not beats_bad else beats_bad[:5])
print("    old wins exactly at:", sorted(old_wins), "; all in hover regime:", all(emin(L) >= j+1 for j, L in old_wins))

# ---------- (f) ----------
partial = sum(F(lstar(j), (j+1)**3) for j in range(2, 301))
print("(f) 13/12 certificate: partial(2..300) =", float(partial), "; + 1/301 =", float(partial + F(1,301)), "<= 13/12:", partial + F(1,301) <= F(13,12))
print("    term lemma (2/3)/n^2 + 3/n^3 <= 1/n^2 iff n>=9:", all(((F(2,3)/n**2 + F(3)/n**3 <= F(1)/n**2) == (n >= 9)) for n in range(2, 2000)))
print("    L*(j)/(j+1)^3 <= 1/(j+1)^2 for all 8 <= j <= 5000:", all(F(lstar(j), (j+1)**3) <= F(1, (j+1)**2) for j in range(8, 5001)))
# trivial cap terms L*(j) (2^j/3+3) 2^-j grow linearly
terms = [float(lstar(j)*(F(2**j,3)+3)/2**j) for j in (10, 100, 1000)]
print("    trivial-cap terms at j=10,100,1000:", terms)
# j^{2+eps} vs j^2: partial sums to 10^5 (float) for eps=0.1 and eps=0
import math
s_eps = sum(lstar(j)/j**2.1 for j in range(2, 200001)); s_0 = sum(lstar(j)/j**2 for j in range(2, 200001))
print("    sum L*(j)/j^2.1 to 2e5:", s_eps, "; sum L*(j)/j^2 to 2e5 (should diverge like (2/3) ln j):", s_0, "vs (2/3)ln(2e5)=", (2/3)*math.log(2e5))
# beta < 1: exact ratio test
print("    beta=0.99: terms L*(j) 2^{-0.01 j} at j=1e4, 1e5:", lstar(10**4)*2**(-100.0), lstar(10**5)*2**(-1000.0))

# ---------- orbit corollary on convergent orbits ----------
def runs_of(seed):
    x = seed; out = []
    while x != 1:
        j = x.bit_length() - 1
        if j >= 2:
            entry = x; d = 0
            while x != 1 and x.bit_length() - 1 == j:
                d += 1; y = 3*x+1; x = y >> v2(y)
            out.append((j, entry, d))
        else:
            y = 3*x+1; x = y >> v2(y)
    return out
orb_bad = []
for seed in (27, 703, 837799, 2**30 - 1, 2**40 + 1, 10**15 + 3):
    rs = runs_of(seed)
    per = {}
    for j, e, d in rs:
        if d != dwell(j, e): orb_bad.append((seed, j, e))
        per.setdefault(j, []).append(d)
    for j, dl in per.items():
        for L in range(2, max(dl)+1):
            R = sum(1 for d in dl if d >= L)
            if R > F(2**j, 2**emin(L)) + L: orb_bad.append((seed, j, L, R))
print("orbit corollary on 6 convergent orbits:", "OK" if not orb_bad else orb_bad[:5])
