#!/usr/bin/env python3
"""Evidence for L348 (run-count law, kernel form).

What this checks
----------------
1. Letter dichotomy + step zones (part (a)), exhaustively: every
   window [P, 2P) for P = 4..P_A, every odd x with in-window
   successor: letter v in {1,2}; v = 1 iff x < c with
   c = floor((4P-2)/3) + 1; letter-1 images 2y >= 3P+1, letter-2
   images 2y <= 3P-1 (exact integers).
2. Word machinery (parts (b)-(c)), exhaustively per window and word
   length (P = 4..P_B, m = 1..M_B): Lemma T pinning (same word =>
   congruent mod 2^E), balance 3^m < 2^{E+1}, per-word cover count
   <= floor(2P/3^m) + 1, realizer sets are intervals (no
   interleaving along the odd points), at most one left-special
   word per length, complexity p_W(m) <= m+1.
3. Run-count law + exactly-linear cap (part (d)), brute force on
   every window P = 4..P_C and every L up to max dwell + 1:
   #{dwell >= L} <= L(floor(2P/3^{L-1}) + 1), and <= L outright
   once 3^{L-1} > 2P. Non-dyadic windows included throughout.
4. Dyadic threshold table j = 2..64 (exact power comparisons):
   L3(j) = min{L : 3^{L-1} > 2^{j+1}} equals the unique-rep
   threshold L**(j) = min{L : 3^{L-1} >= 2^{j+1}} at every j
   (equality of the defining powers never occurs); L3 asymptotics
   ~0.6309 j at spot values; suppression ratio 3 exact.
5. Supersession scope on the (j, L) grid, j = 2..40: for every
   L >= L3(j) the cap L(floor(2^{j+1}/3^{L-1}) + 1) = L is <= the
   block forms 2^{j-E_min(L)} + L (L335(c)) and
   2^{j-E_dyn(L)} + L (L338(b)); and for every j >= 6 some
   L < L3(j) has the L335(c) form strictly smaller -- both sides
   of the minimum-citation rule are real.
6. The recorded deepest kernel-certified block-dwell witness,
   re-verified exactly: x = 2440770347808796126099198842061697
   3068155 lies in [2^134, 2^135) and has exactly 51 consecutive
   odd Syracuse points there (sharp stop at 51).

Exact integer arithmetic in every verdict path; no floats outside
display-only asymptotics in check 4 (compared against exact
integer thresholds). Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.15 s (--quick: P_A = 300, P_B = 120/M_B = 10,
P_C = 400), ~0.7 s (full: P_A = 1000, P_B = 250/M_B = 12,
P_C = 2000; the cost is check 3's brute force).
"""

import sys

from tools import Checker, evidence_parser, syr_step

QUICK = evidence_parser("L348 evidence").parse_args().quick

checker = Checker()

P_A = 300 if QUICK else 1000
P_B = 120 if QUICK else 250
M_B = 10 if QUICK else 12
P_C = 400 if QUICK else 2000


# ---------------------------------------------------------------- helpers
def letter(x):
    y, v = syr_step(x)
    return v, y


def odd_points(P):
    return range(P if P % 2 else P + 1, 2 * P, 2)


def word_of(x, P, m):
    """Letters of the first m in-window steps of x, else None."""
    w, y = [], x
    for _ in range(m):
        v, nxt = letter(y)
        if not (P <= nxt < 2 * P):
            return None
        w.append(v)
        y = nxt
    return tuple(w)


def dwell(x, P):
    d, y = 0, x
    while P <= y < 2 * P:
        d += 1
        y = syr_step(y)[0]
    return d


# ------------------------------------------- 1. dichotomy + step zones
dich_ok = zone_ok = True
for P in range(4, P_A + 1):
    c = (4 * P - 2) // 3 + 1
    for x in odd_points(P):
        v, y = letter(x)
        if not (P <= y < 2 * P):
            continue
        dich_ok &= v in (1, 2) and (v == 1) == (x < c)
        zone_ok &= (2 * y >= 3 * P + 1) if v == 1 else (2 * y <= 3 * P - 1)
checker.check(f"(a) letter dichotomy at c, P = 4..{P_A}", dich_ok)
checker.check(f"(a) step zones 2y >= 3P+1 / 2y <= 3P-1, P = 4..{P_A}", zone_ok)

# --------------------------------- 2. pinning, cover, intervals, p(m)
pin_ok = bal_ok = cov_ok = conv_ok = spec_ok = cplx_ok = True
for P in range(4, P_B + 1):
    for m in range(1, M_B + 1):
        words = {}
        for x in odd_points(P):
            w = word_of(x, P, m)
            if w is not None:
                words.setdefault(w, []).append(x)
        if not words:
            break
        cplx_ok &= len(words) <= m + 1
        for w, xs in words.items():
            E = sum(w)
            bal_ok &= 3**m < 2 ** (E + 1)
            pin_ok &= all((xs[0] - x2) % 2**E == 0 for x2 in xs)
            cov_ok &= len(xs) <= (2 * P) // 3**m + 1
        # interval convexity: along the odd points, each word's
        # realizers are contiguous among all realizers
        seen, cur = set(), None
        for x, w in sorted((x, w) for w, xs in words.items() for x in xs):
            if w != cur:
                conv_ok &= w not in seen
                if cur is not None:
                    seen.add(cur)
                cur = w
        # left-special uniqueness via (m+1)-word suffix multiplicity
        suffixes = {}
        for x in odd_points(P):
            w1 = word_of(x, P, m + 1)
            if w1 is not None:
                suffixes.setdefault(w1[1:], set()).add(w1[0])
        spec_ok &= sum(1 for s in suffixes.values() if len(s) >= 2) <= 1
checker.check(f"(b) Lemma T pinning mod 2^E, P = 4..{P_B}, m <= {M_B}", pin_ok)
checker.check("(b) balance 3^m < 2^{E+1} on in-window words", bal_ok)
checker.check("(b) per-word cover <= floor(2P/3^m) + 1", cov_ok)
checker.check("(c) realizer sets are integer intervals", conv_ok)
checker.check("(c) at most one left-special word per length", spec_ok)
checker.check("(c) complexity p_W(m) <= m + 1", cplx_ok)

# ---------------------------------------- 3. run-count law + linear cap
law_ok = lin_ok = True
for P in range(4, P_C + 1):
    dws = [dwell(x, P) for x in odd_points(P)]
    for L in range(1, max(dws) + 2):
        n_l = sum(1 for d in dws if d >= L)
        law_ok &= n_l <= L * ((2 * P) // 3 ** (L - 1) + 1)
        if 3 ** (L - 1) > 2 * P:
            lin_ok &= n_l <= L
checker.check(
    f"(d) run-count law on every window P = 4..{P_C}, all L", law_ok
)
checker.check("(d) exactly-linear cap <= L beyond 3^{L-1} > 2P", lin_ok)


# ------------------------------------------- 4. dyadic threshold table
def l3(j):
    L = 1
    while 3 ** (L - 1) <= 2 ** (j + 1):
        L += 1
    return L


def l_star_star(j):
    L = 1
    while 3 ** (L - 1) < 2 ** (j + 1):
        L += 1
    return L


thr_ok = all(l3(j) == l_star_star(j) for j in range(2, 65))
checker.check("L3(j) = L**(j) for j = 2..64 (equality of powers vacuous)", thr_ok)
checker.check(
    "L3 spot values ~0.6309 j (L3(20) = 15, L3(40) = 27, L3(64) = 43)",
    l3(20) == 15 and l3(40) == 27 and l3(64) == 43,
)
checker.check(
    "suppression ratio 3: term at L+1 is term at L divided by 3 (exact)",
    all(
        (2 * P) // 3**L == ((2 * P) // 3 ** (L - 1)) // 3
        for P in (16, 100, 2**20)
        for L in range(1, 12)
    ),
)


# ------------------------------------------------- 5. supersession scope
def e_min(L):
    return (L - 1) + (L - 1) // 2


def e_dyn(L):
    lo, hi = 0, 4 * L
    while lo < hi:  # floor((L-1) log2 3) by exact power comparison
        mid = (lo + hi + 1) // 2
        if 2**mid <= 3 ** (L - 1):
            lo = mid
        else:
            hi = mid - 1
    return max(e_min(L), lo)


sup_ok = below_ok = True
for j in range(2, 41):
    Lt = l3(j)
    for L in range(Lt, Lt + 6):
        cap = L * (2 ** (j + 1) // 3 ** (L - 1) + 1)
        sup_ok &= cap == L
        sup_ok &= cap <= 2 ** max(j - e_min(L), 0) + L
        sup_ok &= cap <= 2 ** max(j - e_dyn(L), 0) + L
    if j >= 6:
        below_ok &= any(
            2 ** (j - e_min(L)) + L < L * (2 ** (j + 1) // 3 ** (L - 1) + 1)
            for L in range(2, Lt)
            if j >= e_min(L)
        )
checker.check("beyond L3(j): cap = L and <= both block forms, j = 2..40", sup_ok)
checker.check("below L3(j): L335(c) form strictly smaller somewhere, j >= 6", below_ok)

# ----------------------------------------------------- 6. b134 witness
X_B134 = 24407703478087961260991988420616973068155
P134 = 2**134
w_ok = P134 <= X_B134 < 2 * P134
d = dwell(X_B134, P134)
checker.check(
    "b134 witness: x ~ 2.44e40 in [2^134, 2^135), dwell exactly 51, sharp stop",
    w_ok and d == 51,
)

sys.exit(checker.finish())
