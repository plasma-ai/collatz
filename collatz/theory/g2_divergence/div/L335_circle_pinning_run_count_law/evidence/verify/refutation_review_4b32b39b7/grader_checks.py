"""Grader's own spot-checks for L335 (independent of author and reviewer code).

1. Finding 1: the (f) closing sentence.  Analytic lower bound L*(j) >= (2/3)(j+1)+1
   and numeric divergence of sum_j L*(j)/j^{1+eps} for eps in {1/2, 1};
   convergence-shape check for j^{2+eps}.
2. Law (c) by a direct integer census, j = 2..13, all L >= 2, using the raw T map
   (not the Syracuse shortcut), plus the (b)->(c) pinning step: realizers of a
   common length-(L-1) in-block letter word are congruent mod 2^{E_w} with
   E_w >= E_min(L).
3. (e) tail closed forms by direct summation and the four display values.
4. Finding 2: W(L-1) >= L+1 for L >= 6 and the two-case reduction, checked on a grid.
"""
from fractions import Fraction as F
from math import floor
import sys
sys.stdout.reconfigure(line_buffering=True)

def emin(L):
    m = L - 1
    return m + m // 2

_LS = {}
def lstar(j):
    # L*(j) is nondecreasing in j; start the search near the analytic value.
    L = max(2, (2 * (j + 1)) // 3 - 2)
    while emin(L) < j + 1:
        L += 1
    return L

def W(m):
    t = [1, 2, 3, 4]
    while len(t) <= m:
        t.append(t[-2] + t[-3])
    return t[m]

bad = []
def chk(name, ok, info=""):
    print(("ok   " if ok else "FAIL ") + name + ("  " + info if info else ""))
    if not ok:
        bad.append(name)

# --- 1. Finding 1 ---------------------------------------------------------
chk("L*(j) >= (2/3)(j+1)+1 for j <= 5000", all(3 * lstar(j) >= 2 * (j + 1) + 3 for j in range(2, 5001)))
chk("L*(j) <= (2/3)(j+1)+3 for j <= 5000", all(3 * lstar(j) <= 2 * (j + 1) + 9 for j in range(2, 5001)))
# divergence witnesses: partial sums must keep growing; compare partial sums at N and 4N
def psum(expo, N):
    s = 0.0
    for j in range(2, N + 1):
        s += lstar(j) / j ** expo
    return s
for expo in (1.5, 2.0):
    a, b_ = psum(expo, 20000), psum(expo, 80000)
    chk(f"sum_j L*(j)/j^{expo}: partial sums grow (S(2e4)={a:.3f}, S(8e4)={b_:.3f})", b_ > a + 0.5)
a, b_ = psum(2.5, 20000), psum(2.5, 80000)
chk(f"sum_j L*(j)/j^2.5 stabilises (S(2e4)={a:.5f}, S(8e4)={b_:.5f})", b_ - a < 1e-2)
# The statement's own criterion at D_j = 2^j/j^{1+eps}: sum L*(j) D_j 2^{-j} = sum L*(j)/j^{1+eps}
# analytic: terms >= (2/3)(j+1)/j^{1+eps} >= (2/3) j^{-eps}, divergent for eps <= 1.  Recorded above.

# --- 2. Law (c) by direct integer census -----------------------------------
def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

def dwell_and_word(j, x):
    """Odd x in B_j: count odd points of the T-orbit in B_j before first exit,
    and the in-block letter word (v-values of the internal steps)."""
    lo, hi = 2 ** j, 2 ** (j + 1)
    count, word = 1, []
    y = x
    steps = 0
    while True:
        # one Syracuse step by raw T iteration, counting halvings
        y = T(y)
        v = 1
        while y % 2 == 0:
            y = T(y)
            v += 1
        steps += 1
        if steps > 10 ** 6:
            raise RuntimeError("cap hit")
        if lo <= y < hi:
            count += 1
            word.append(v)
        else:
            return count, tuple(word)

law_ok, pin_ok, hover_ok = True, True, True
tight = (None, 0.0)
for j in range(2, 14):
    lo, hi = 2 ** j, 2 ** (j + 1)
    data = {x: dwell_and_word(j, x) for x in range(lo + 1, hi, 2)}
    dwells = [d for d, _ in data.values()]
    maxd = max(dwells)
    for L in range(2, maxd + 2):
        n = sum(1 for d in dwells if d >= L)
        bound = F(2 ** j, 2 ** emin(L)) + L
        if n > bound:
            law_ok = False
            print("   law violation", j, L, n, bound)
        if n and n / bound > tight[1]:
            tight = ((j, L, n, bound), n / bound)
        # pinning: realizers of a common prefix word of length L-1 in one class mod 2^{E_w}
        groups = {}
        for x, (d, w) in data.items():
            if d >= L:
                pre = w[:L - 1]
                groups.setdefault(pre, []).append(x)
        for pre, xs in groups.items():
            E = sum(pre)
            if E < emin(L):
                pin_ok = False
                print("   E_w < E_min", j, L, pre)
            if any((x - xs[0]) % 2 ** E for x in xs):
                pin_ok = False
                print("   class split", j, L, pre, xs[:4])
            if 1 in pre and any(pre[i] == 1 and pre[i + 1] == 1 for i in range(len(pre) - 1)):
                pin_ok = False
                print("   word contains 11", j, pre)
    star = lstar(j)
    H = sum(1 for d in dwells if d >= star)
    hover_ok &= H <= star
    # gamma boundary exception for even j
    if j % 2 == 0:
        g = (2 ** (j + 2) - 1) // 3
        assert g % 2 == 1 and data[g][0] == 1, ("gamma dwell", j, data[g])
chk("law (c) #{dwell_j >= L} <= 2^{j-E_min(L)} + L, direct census j = 2..13, all L", law_ok, f"tightest ratio {tight[1]:.3f} at {tight[0]}")
chk("(b)->(c) pinning: common word => one class mod 2^{E_w}, E_w >= E_min(L), no 11; j <= 13", pin_ok)
chk("(d) H_j <= L*(j) on census j <= 13; gamma_j has dwell 1 at even j", hover_ok)

# --- 3. (e) tails and display values ---------------------------------------
def tail_direct(L0, upto=600):
    return sum(F(1, 2 ** emin(L)) for L in range(L0 + 1, upto))
def tail_closed(L0):
    return F(12, 7) / 8 ** (L0 // 2) if L0 % 2 == 0 else F(5, 7) / 8 ** ((L0 - 1) // 2)
tails_ok = True
for L0 in range(2, 40):
    d, c = tail_direct(L0), tail_closed(L0)
    # remainder beyond 600 is below 2^{-E_min(600)} * 2; check c - d tiny and positive
    tails_ok &= 0 <= c - d < F(4, 2 ** emin(600))
chk("(e) tail(L_0) closed forms vs direct sums, L_0 = 2..39", tails_ok)
def dp(L0):
    return F(L0, 2 ** emin(L0)) + tail_closed(L0)
chk("(e) delta'(5) = 5/56", dp(5) == F(5, 56))
chk("(e) delta'(10) = 73/57344 < 13/10^4", dp(10) == F(73, 57344) and dp(10) < F(13, 10 ** 4))
chk("(e) delta'(15) = 55/7340032 < 8/10^6", dp(15) == F(55, 7340032) and dp(15) < F(8, 10 ** 6))
chk("(e) delta'(20) = 143/1879048192 < 8/10^8", dp(20) == F(143, 1879048192) and dp(20) < F(8, 10 ** 8))

# --- 4. Finding 2: comparison sentence -------------------------------------
chk("W(L-1) >= L+1 for 6 <= L <= 500", all(W(L - 1) >= L + 1 for L in range(6, 501)))
exc = set()
cmp_ok = True
for j in range(2, 201):
    for L in range(2, 81):
        t = F(2 ** j, 2 ** emin(L))
        old = W(L - 1) * max(1, 2 * t)
        new = t + L
        if L >= 6 and not new < old:
            cmp_ok = False
        if old < new:
            exc.add((j, L))
chk("(c) new < old for all L >= 6, grid j <= 200, L <= 80", cmp_ok)
chk("(c) old < new exactly at the seven named points on that grid", exc == {(2,3),(2,4),(2,5),(3,4),(3,5),(4,5),(5,5)}, str(sorted(exc)))
# uniform-in-j argument: for L >= 6 both cases reduce to W(L-1) - L - 1/2 > 0
chk("(c) reduction W(L-1) - L - 1/2 > 0 for 6 <= L <= 500", all(W(L - 1) - L - F(1, 2) > 0 for L in range(6, 501)))

# --- 5. Display 1 ----------------------------------------------------------
s = sum(F(lstar(j), (j + 1) ** 3) for j in range(2, 301)) + F(1, 301)
chk("(f) Display 1: partial(2..300) + 1/301 <= 13/12", s <= F(13, 12), f"= {float(s):.4f}")

print()
print("GRADER CHECKS:", "ALL PASS" if not bad else f"FAILURES: {bad}")
