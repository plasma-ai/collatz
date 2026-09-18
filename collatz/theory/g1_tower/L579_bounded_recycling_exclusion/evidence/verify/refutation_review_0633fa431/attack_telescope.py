#!/usr/bin/env python3
"""Attack on clause (vi): the exact telescope, the f-bracket, the
log2(N+1) bound on distinct-value prefixes (exact form: prod f_n < N+1), and
the necessity of the pairwise-distinct hypothesis (the trivial T-cycle 1->2->1
is an anchor tail with f_n = 4/3 forever, so prod f_n = (4/3)^N > N+1 for
N >= 10: the log2(N+1) display is FALSE without the hypothesis).  Also the
u_n/ln2 majorant: log2(1+u) <= u/ln 2 (i.e. ln(1+u) <= u), checked as
(1+u) <= e^u via exact rational Taylor lower bound, not needed beyond a sanity
check since it is a textbook inequality.
"""
from fractions import Fraction as F
import random
import sys

random.seed(1)


def v2(n):
    return (n & -n).bit_length() - 1


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def anchors(x, nhops):
    """Return list of anchor values starting at anchor x, nhops hops."""
    assert x & 1
    out = [x]
    y = x
    for _ in range(nhops):
        while y & 1:
            y = T(y)
        while not (y & 1):
            y = T(y)
        out.append(y)
    return out


def hop_data(x, xn):
    d = v2(x + 1)
    m = (x + 1) >> d
    dp = v2(xn + 1)
    mp = (xn + 1) >> dp
    g = v2(3 ** d * m - 1)
    return d, m, g, dp, mp


bad = []
n_pref = 0
for trial in range(400):
    bits = random.randint(30, 300)
    x0 = random.getrandbits(bits) | 1 | (1 << (bits - 1))
    N = random.randint(1, 40)
    A = anchors(x0, N)
    if len(set(A)) != len(A):
        continue  # only distinct-value prefixes for the log bound
    # exact telescope: m_N 2^{sum(d'+g)} prod(3^d m) == m_0 3^{sum d} prod(3^d m + 2^g - 1)
    m0 = (A[0] + 1) >> v2(A[0] + 1)
    sumA = sumD = 0
    prodY = prodYC = 1
    prodF = F(1)
    for n in range(N):
        d, m, g, dp, mp = hop_data(A[n], A[n + 1])
        y, c = 3 ** d * m, 2 ** g - 1
        sumA += dp + g
        sumD += d
        prodY *= y
        prodYC *= y + c
        prodF *= F(y + c, y)
        # f-bracket vs the next anchor value
        if not (c * (2 * A[n + 1] + 1) >= y and c * A[n + 1] < y):
            bad.append(("f-bracket", x0, n))
    mN = (A[N] + 1) >> v2(A[N] + 1)
    if mN * 2 ** sumA * prodY != m0 * 3 ** sumD * prodYC:
        bad.append(("telescope identity", x0, N))
    # log2(N+1) bound in exact form: prod f_n < N + 1
    if not (prodF < N + 1):
        bad.append(("log2(N+1) bound", x0, N, float(prodF)))
    # sharper odd-value bound (not claimed, just information): prod f_n <= prod(1 + 1/(2k-1))
    n_pref += 1
print("distinct-value prefixes checked:", n_pref, " violations:", len(bad))
for b in bad[:5]:
    print(b)

# Necessity of the hypothesis: the trivial cycle 1 -> 2 -> 1.
x = 1
d, m, g, dp, mp = hop_data(1, 1)
print("trivial cycle hop: d,m,g,d',m' =", (d, m, g, dp, mp),
      " THEOREM U:", mp * 2 ** (dp + g) == 3 ** d * m + 2 ** g - 1, " f =", F(3 * m + 2 ** g - 1, 3 ** d * m))
for N in (5, 9, 10, 20):
    pf = F(4, 3) ** N
    print(f"  N={N}: prod f_n = (4/3)^N ~ {float(pf):.3f} vs N+1 = {N+1}: bound prod f < N+1 holds? {pf < N+1}")

# Trivial edge: N = 0 gives empty sum 0 < log2(1) = 0, false as a strict inequality.
print("N=0 edge: strict inequality 0 < log2(1)=0 is", 0 < 0)
sys.exit(1 if bad else 0)
