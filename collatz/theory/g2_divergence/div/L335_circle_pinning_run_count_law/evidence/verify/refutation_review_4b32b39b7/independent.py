#!/usr/bin/env python3
"""Reviewer's independent checks for L335 (fresh-context review).

Pure standard library, exact Fractions everywhere. No import of the
repository package. Routes chosen to differ structurally from the
author's evidence:

  * p_j(m) is computed by FORWARD refinement of the two-cell partition
    (cell(a) intersected with f^{-1}(cell of the shorter word)), as a set
    of half-open intervals; the author's evidence uses the BACKWARD cut
    chain of gamma_j and midpoint sampling.
  * dwell_j(x) uses a step cap and reports any in-block cycle.
  * the comparison of the two laws is checked on a much larger grid and
    the general inequality W(L-1) >= L+1 (L >= 6) is checked by the
    recurrence.
  * tails are compared against long exact partial sums with a geometric
    remainder bound.
"""

from fractions import Fraction as Fr
import sys

def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c

def syr(x):
    y = 3 * x + 1
    v = v2(y)
    return y >> v, v

def emin(L):
    m = L - 1
    return m + m // 2

def lstar(j):
    L = 2
    while emin(L) < j + 1:
        L += 1
    return L

def W(m):
    tab = [1, 2, 3, 4]
    while len(tab) <= m:
        tab.append(tab[-2] + tab[-3])
    return tab[m]

def gamma(j):
    return Fr(2 ** (j + 2) - 1, 3)

def b(j):
    return (2 ** (j + 2) - 2) // 3

fails = []
def check(name, ok, detail=""):
    print(("  [ok] " if ok else "  [FAIL] ") + name + (("  -- " + detail) if (detail and not ok) else ""))
    if not ok:
        fails.append(name)

# ------------------------------------------------------------------
# (a) circle lemma, symbolic-by-instance for j = 2..64
# ------------------------------------------------------------------
ok = True
for j in range(2, 65):
    g = gamma(j)
    lo, hi = Fr(2 ** j), Fr(2 ** (j + 1))
    ok &= 3 * g + 1 == 2 ** (j + 2)
    ok &= (3 * g + 1) / 2 == hi and (3 * g + 1) / 4 == lo
    # images
    low_img = (Fr(3 * lo + 1, 2), hi)          # [ , )
    high_img = (lo, Fr(3 * hi + 1, 4))         # [ , )
    ok &= lo < low_img[0] < hi and lo <= high_img[0] and high_img[1] < hi
    ok &= high_img[1] < low_img[0]             # disjoint, gap [high_img[1], low_img[0])
    ok &= high_img[1] == 3 * 2 ** (j - 1) + Fr(1, 4)
    ok &= low_img[0] == 3 * 2 ** (j - 1) + Fr(1, 2)
    # unique seam preimage: low-branch candidate for value 2^j is below the block
    ok &= Fr(2 ** (j + 1) - 1, 3) < lo
    # low-branch candidate for value 2^{j+1} is gamma itself (excluded from the low domain)
    ok &= Fr(2 ** (j + 2) - 1, 3) == g
    # dichotomy interface
    bj = b(j)
    ok &= bj < g <= bj + 1
    ok &= (g == bj + 1) == (j % 2 == 0)
    ok &= (g.denominator == 1) == (j % 2 == 0)
    if j % 2 == 0:
        gi = int(g)
        ok &= gi % 2 == 1
        nxt, v = syr(gi)
        ok &= v == j + 2 and nxt == 1
    else:
        ok &= g == bj + Fr(1, 3)
check("(a) circle lemma identities, j = 2..64", ok)

# ------------------------------------------------------------------
# (b) p_j(m) by forward refinement; compare with m+1 and the datum
# ------------------------------------------------------------------
def intersect(iv1, iv2):
    a = max(iv1[0], iv2[0])
    c = min(iv1[1], iv2[1])
    return (a, c) if a < c else None

def preimage_intervals(j, iv):
    """f^{-1}([a,b)) as a list of half-open intervals inside B_j."""
    a, c = iv
    g = gamma(j)
    lo, hi = Fr(2 ** j), Fr(2 ** (j + 1))
    out = []
    r = intersect((Fr(2 * a - 1, 3), Fr(2 * c - 1, 3)), (lo, g))
    if r:
        out.append(r)
    r = intersect((Fr(4 * a - 1, 3), Fr(4 * c - 1, 3)), (g, hi))
    if r:
        out.append(r)
    return out

def complexity_table(j, m_max):
    g = gamma(j)
    lo, hi = Fr(2 ** j), Fr(2 ** (j + 1))
    cells = {(1,): [(lo, g)], (2,): [(g, hi)]}
    table = {1: len(cells)}
    letter_cell = {1: (lo, g), 2: (g, hi)}
    total_len = {}
    for m in range(2, m_max + 1):
        new = {}
        for w, ivs in cells.items():
            pre = []
            for iv in ivs:
                pre.extend(preimage_intervals(j, iv))
            for a in (1, 2):
                got = []
                for p in pre:
                    r = intersect(p, letter_cell[a])
                    if r:
                        got.append(r)
                if got:
                    new[(a,) + w] = got
        cells = new
        table[m] = len(cells)
        # sanity: cells partition the block exactly (total length 2^j, disjoint)
        L = sum((c - a for ivs in cells.values() for (a, c) in ivs), Fr(0))
        total_len[m] = L
    return table, total_len, cells

ok_bound = True
ok_partition = True
datum_ok = True
datum_fail = []
j2_ok = True
for j in range(2, 17):
    table, total_len, _ = complexity_table(j, 20)
    for m in range(1, 21):
        ok_bound &= table[m] <= m + 1
    for m in range(2, 21):
        ok_partition &= total_len[m] == 2 ** j
    Ls = lstar(j)
    if table[Ls - 1] != Ls:
        datum_ok = False
        datum_fail.append((j, Ls - 1, table[Ls - 1]))
    if j >= 3:
        for m in range(1, 21):
            if table[m] != m + 1:
                datum_ok = False
                datum_fail.append((j, m, table[m]))
    if j == 2:
        j2_ok &= table[1] == 2 and all(table[m] == 3 for m in range(2, 21))
check("(b) p_j(m) <= m+1 by forward refinement, j = 2..16, m <= 20", ok_bound)
check("(b) refined cells partition B_j exactly (total length 2^j)", ok_partition)
check("(b) SHARPNESS datum: p_j(L*-1) = L* for j = 2..16 and p_j(m) = m+1 for 3<=j<=16, m<=20",
      datum_ok, str(datum_fail))
check("(b) j = 2 exception: p_2(1) = 2, p_2(m) = 3 for 2 <= m <= 20", j2_ok)

# also: all realized words avoid 11 and 222 and have letter sum >= E_min(m+1)
ok_words = True
for j in range(2, 13):
    _, _, cells = complexity_table(j, 12)
    for w in cells:
        s = "".join(map(str, w))
        ok_words &= "11" not in s and "222" not in s
        ok_words &= sum(w) >= emin(len(w) + 1)
check("(b) realized length-12 words avoid 11/222, letter sum >= E_min", ok_words)

# wider sweep out of curiosity: does the chain ever die for j >= 3 within m <= 60?
extra = []
for j in range(3, 31):
    table, _, _ = complexity_table(j, 60)
    bad = [m for m in range(1, 61) if table[m] != m + 1]
    if bad:
        extra.append((j, bad[:3]))
print("     (info) j = 3..30, m <= 60: (j, first m with p_j(m) != m+1):", extra if extra else "none")

# ------------------------------------------------------------------
# (a)(iv) + (c) + (d) + (e): exhaustive census, own dwell function
# ------------------------------------------------------------------
CAP = 10 ** 6
def dwell(j, x):
    lo, hi = 2 ** j, 2 ** (j + 1)
    n = 0
    while lo <= x < hi:
        n += 1
        if n > CAP:
            return None  # in-block cycle suspected
        x, _ = syr(x)
    return n

J_MAX = 15
census = {}
cycle_flag = False
iface_ok = True
letters_ok = True
residue_ok = True
for j in range(2, J_MAX + 1):
    lo, hi = 2 ** j, 2 ** (j + 1)
    g = gamma(j)
    d = {}
    words = {}
    for x in range(lo + 1, hi, 2):
        n = dwell(j, x)
        if n is None:
            cycle_flag = True
            continue
        d[x] = n
        # (a)(iv): while the run continues, v = region letter and step = f
        y = x
        w = []
        for _ in range(n - 1):
            nxt, v = syr(y)
            region = 1 if y < g else 2
            iface_ok &= v == region
            step_f = Fr(3 * y + 1, 2) if y < g else Fr(3 * y + 1, 4)
            iface_ok &= step_f == nxt
            w.append(v)
            y = nxt
        words[x] = tuple(w)
        letters_ok &= "11" not in "".join(map(str, w))
    census[j] = d
    # gamma (even j) has dwell 1; b_j and b_j + 1 behave per the dichotomy
    if j % 2 == 0:
        iface_ok &= d[int(g)] == 1
    bj = b(j)
    for x in (bj, bj + 1):
        if x % 2 == 1 and lo <= x < hi:
            nxt, v = syr(x)
            if x <= bj:
                iface_ok &= (v == 1) == (lo <= nxt < hi)   # v=1 step stays iff x <= b_j
            else:
                iface_ok &= (v == 2) == (lo <= nxt < hi) or x == g
    # Lemma T usage: for each L, realizers of the same length-(L-1) word lie in one class mod 2^{E_w}
    top = max(d.values())
    for L in range(2, top + 1):
        groups = {}
        for x, n in d.items():
            if n >= L:
                w = words[x][:L - 1]
                groups.setdefault(w, []).append(x)
        for w, xs in groups.items():
            E = sum(w)
            residue_ok &= len({x % (2 ** E) for x in xs}) == 1
            residue_ok &= E >= emin(L)
check("no in-block cycle among odd x in B_j, j <= %d (dwell finite)" % J_MAX, not cycle_flag)
check("(a)(iv) integer interface: v = region letter and step = f while the run continues; dwell(gamma)=1; b_j, b_j+1 edge; j <= %d" % J_MAX, iface_ok)
check("internal words have no 11 (all odd x, j <= %d)" % J_MAX, letters_ok)
check("(c) realizers of a common word lie in one class mod 2^{E_w}, E_w >= E_min(L), j <= %d" % J_MAX, residue_ok)

law_ok = True
worst = (Fr(0), None)
H = {}
hover_ok = True
for j in range(2, J_MAX + 1):
    d = census[j]
    top = max(d.values())
    for L in range(2, top + 2):
        cnt = sum(1 for n in d.values() if n >= L)
        bound = Fr(2 ** j, 2 ** emin(L)) + L
        law_ok &= cnt <= bound
        if bound > 0 and Fr(cnt) / bound > worst[0]:
            worst = (Fr(cnt) / bound, (j, L, cnt, bound))
    Ls = lstar(j)
    H[j] = sum(1 for n in d.values() if n >= Ls)
    hover_ok &= H[j] <= Ls
check("(c) law vs exhaustive census, j = 2..%d, all L" % J_MAX, law_ok)
print("     (info) tightest count/bound ratio:", float(worst[0]), worst[1])
print("     (info) H_j (hover candidates) by block:", H)
print("     (info) max dwell by block:", {j: max(census[j].values()) for j in census})
check("(d) H_j <= L*(j) on census", hover_ok)

# (e) census-mass bound for every admissible L_0
mass_ok = True
for j in range(2, J_MAX + 1):
    d = census[j]
    Ls = lstar(j)
    for L0 in range(2, Ls):
        mass = Fr(sum(n for n in d.values() if L0 <= n < Ls), 2 ** j)
        Q = L0 ** 2 + sum(range(L0 + 1, Ls))
        tail = Fr(12, 7) / 8 ** (L0 // 2) if L0 % 2 == 0 else Fr(5, 7) / 8 ** ((L0 - 1) // 2)
        dp = L0 * Fr(1, 2 ** emin(L0)) + tail
        mass_ok &= mass <= dp + Fr(Q, 2 ** j)
        mass_ok &= Q <= L0 ** 2 + Fr(Ls ** 2, 2)
check("(e) census-mass bound on j <= %d for every 2 <= L_0 < L*(j); Q_j <= L_0^2 + L*^2/2" % J_MAX, mass_ok)

# ------------------------------------------------------------------
# (c) comparison: general inequality and large grid
# ------------------------------------------------------------------
ok = all(W(L - 1) >= L + 1 for L in range(6, 400))
# recurrence step: W(m+1) - W(m) = W(m-1) - W(m-3) >= 2 for m >= 5
ok &= all(W(m + 1) - W(m) == W(m - 1) - W(m - 3) for m in range(4, 300))
ok &= all(W(m - 1) - W(m - 3) >= 2 for m in range(5, 300))
check("(c) W(L-1) >= L+1 for 6 <= L < 400, and the difference recurrence", ok)
exceptions = set()
strict_ok = True
for j in range(2, 301):
    for L in range(2, 121):
        t = Fr(2 ** j, 2 ** emin(L))
        new = t + L
        old = W(L - 1) * max(1, 2 * t)
        if old < new:
            exceptions.add((j, L))
        if L >= 6:
            strict_ok &= new < old
check("(c) grid j = 2..300, L = 2..120: new < old for all L >= 6", strict_ok)
check("(c) old < new exactly at the seven named points on that grid",
      exceptions == {(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5), (5, 5)}, str(sorted(exceptions)))
# hover-regime claim about the seven points
check("(c) each exceptional point has E_min(L) >= j+1",
      all(emin(L) >= j + 1 for (j, L) in exceptions))
# analytic: for L >= 6 both cases reduce to W(L-1) > L + 1/2
ana_ok = True
for L in range(6, 200):
    Wm = W(L - 1)
    # t >= 1/2: old - new = t(2W-1) - L >= (2W-1)/2 - L = W - L - 1/2
    ana_ok &= Fr(Wm) - L - Fr(1, 2) > 0
check("(c) analytic reduction: W(L-1) - L - 1/2 > 0 for 6 <= L < 200", ana_ok)

# ------------------------------------------------------------------
# (d) L*(j) display, large j; exact L*(j) formula check
# ------------------------------------------------------------------
ok = True
for j in range(2, 20001):
    Ls = lstar(j) if j < 3000 else None
    if Ls is None:
        # closed form: L* = 1 + smallest m with m + floor(m/2) >= j+1
        m = 0
        while m + m // 2 < j + 1:
            m += 1
        Ls = m + 1
    ok &= 3 * Ls <= 2 * (j + 1) + 9
    ok &= 3 * Ls <= 2 * (j + 1) + 6        # the proof's tighter +2 form
    ok &= 3 * Ls >= 2 * (j + 1) + 3        # lower bound L* >= (2/3)(j+1) + 1
check("(d) (2/3)(j+1)+1 <= L*(j) <= (2/3)(j+1)+2 <= (2/3)(j+1)+3 for j <= 20000", ok)

# ------------------------------------------------------------------
# (e) tails and display values
# ------------------------------------------------------------------
def tail_closed(L0):
    return Fr(12, 7) / 8 ** (L0 // 2) if L0 % 2 == 0 else Fr(5, 7) / 8 ** ((L0 - 1) // 2)
ok = True
N = 400
for L0 in range(2, 60):
    partial = sum((Fr(1, 2 ** emin(L)) for L in range(L0 + 1, N + 1)), Fr(0))
    # remainder over L > N: E_min(L) >= (3(L-1)-1)/2, geometric bound
    rem_hi = sum((Fr(1, 2 ** emin(L)) for L in range(N + 1, N + 3)), Fr(0)) / (1 - Fr(1, 8)) * 2
    ok &= partial <= tail_closed(L0) <= partial + rem_hi
check("(e) tail(L_0) closed forms bracketed by exact partial sums, L_0 = 2..59", ok)
def dprime(L0):
    return L0 * Fr(1, 2 ** emin(L0)) + tail_closed(L0)
ok = (dprime(5) == Fr(5, 56) and dprime(10) == Fr(73, 57344) and dprime(15) == Fr(55, 7340032)
      and dprime(20) == Fr(143, 1879048192))
ok &= dprime(10) < Fr(13, 10 ** 4) and dprime(15) < Fr(8, 10 ** 6) and dprime(20) < Fr(8, 10 ** 8)
ok &= emin(5) == 6 and emin(10) == 13 and emin(15) == 21 and emin(20) == 28
check("(e) four display values exact and the three decimal comparisons", ok)
# per-two-step decay exactly 2^{-3} in E_min
check("(e) E_min(L+2) - E_min(L) = 3 for all L", all(emin(L + 2) - emin(L) == 3 for L in range(1, 500)))

# ------------------------------------------------------------------
# (f) certificates
# ------------------------------------------------------------------
partial = sum((Fr(lstar(j), (j + 1) ** 3) for j in range(2, 301)), Fr(0))
ok = all((Fr(2, 3) / n ** 2 + Fr(3) / n ** 3 <= Fr(1) / n ** 2) == (n >= 9) for n in range(2, 400))
ok &= partial + Fr(1, 301) <= Fr(13, 12)
check("(f) Display 1 certificate: partial(2..300) + 1/301 <= 13/12", ok)
print("     (info) partial sum j=2..300 =", float(partial), "; certified bound =", float(partial + Fr(1, 301)))
# true value estimate: partial to 20000 plus (2/3+3/n)/n^2 tail
big = sum((Fr(lstar(j) if j < 3000 else (1 + (lambda J: (lambda m: m)(next(m for m in range(0, 3 * J) if m + m // 2 >= J + 1)))(j)), (j + 1) ** 3) for j in range(2, 4001)), Fr(0))
print("     (info) partial sum j=2..4000 ~", float(big), " (true total between this and this + ~1/4000)")

# lower bound on L*: L* >= (2/3)(j+1) + 1; so a cap 2^j/j^{1+eps} gives sum >= (2/3) sum (j+1)/j^{1+eps}
# Show divergence numerically for eps = 1/2 and eps = 1 (harmonic-like), convergence-shaped for 2+eps.
import math
S_15 = sum(lstar(j) / j ** 1.5 for j in range(2, 3000))
S_15b = sum(lstar(j) / j ** 1.5 for j in range(2, 200000) if j < 3000) + sum(((2 * (j + 1) + 3) / 3) / j ** 1.5 for j in range(3000, 200000))
S_2 = sum(lstar(j) / j ** 2 for j in range(2, 3000)) + sum(((2 * (j + 1) + 3) / 3) / j ** 2 for j in range(3000, 200000))
print("     (info) sum_{j<3000} L*(j)/j^1.5 = %.3f ; extended to 2e5 (lower-bound L*): %.3f  (grows like sqrt(J))" % (S_15, S_15b))
print("     (info) sum_{j<2e5} L*(j)/j^2 >= %.3f (grows like (2/3) log J)" % S_2)
check("(f) cap 2^j/j^{1+eps} with eps=1/2: partial sums exceed 10 by j = 2e5 (criterion sum diverges)", S_15b > 10)
check("(f) cap 2^j/j^{2}: partial sums exceed 5 by j = 2e5 (criterion sum diverges at eps = 1 too)", S_2 > 5)

# Display 2 with beta = 9/10: exact closed-form dominance as in the evidence, and the lower-bound
r = Fr(934, 1000)
check("(f) 2^{-1/10} < 934/1000 (2 * 934^10 > 10^30)", 2 * 934 ** 10 > 10 ** 30)

print()
print("FAILURES:" if fails else "ALL REVIEWER CHECKS PASS", fails if fails else "")
sys.exit(1 if fails else 0)
