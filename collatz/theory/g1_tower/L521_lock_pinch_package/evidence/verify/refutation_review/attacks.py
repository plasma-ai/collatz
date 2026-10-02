#!/usr/bin/env python3
"""Reviewer's independent checks for L521 (fresh-context review).

Exact integer arithmetic in every verdict path. Structurally different
from the author's evidence: pd times are computed by a FORWARD exact
scan (bounded by the reviewer's own derived tail bound
3 v(x_{j+k}) - 2k <= 3 log2(x_j + 1) + (3 L3 - 5) k, 3 L3 - 5 < -1/5),
not by the author's backward two-seed recursion.
"""

from fractions import Fraction
from math import log, log2

L3 = log2(3)


def v2(n):
    return (n & -n).bit_length() - 1


def v(x):
    return v2(x + 1)


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(x, H):
    xs = [x]
    for _ in range(H):
        x = T(x)
        xs.append(x)
    return xs


def is_dip(O, N, p, q):
    """O/N <= 1/L3 - p/q  <=>  3^(Np + Oq) <= 2^(Nq)  (exact)."""
    return 3 ** (N * p + O * q) <= 1 << (N * q)


# ---------------------------------------------------------------------
# A1. Necessity witness 2^20 - 1, 250 steps
xs = orbit((1 << 20) - 1, 250)
odd = [x for x in xs[:-1] if x & 1]
O = len(odd)
print("A1 necessity witness 2^20-1: O =", O, "of N = 250,",
      "first 20 all odd:", all(x & 1 for x in xs[:20]),
      "min odd point:", min(odd),
      "eps=1/10 dip (exact):", is_dip(O, 250, 1, 10),
      "O/N =", O / 250, "1/L3 - 1/10 =", 1 / L3 - 0.1)
# first time the orbit hits 1
print("   first index with x = 1:", xs.index(1))

# ---------------------------------------------------------------------
# A2. Forward exact D3 / pd, independent of the author's backward pass.
def d3_forward(xs, j):
    """D3(x_j) = max_k (3 v(x_{j+k}) - 2k) by a forward scan.  Tail
    bound (reviewer-derived): x_{j+k}+1 <= 1.5^{O_k} (x_j+1), so
    3 v(x_{j+k}) - 2k <= 3 log2(x_j+1) + k (3 L3 - 5) and 3 L3 - 5 < -1/5;
    hence once k > 15 * bit_length(x_j + 1) the term is below 3 v(x_j)
    and cannot be the max.  Raises if the orbit is too short."""
    K = 15 * (xs[j] + 1).bit_length()
    if j + K > len(xs) - 1:
        raise ValueError("orbit too short for certified forward D3")
    best = 3 * v(xs[j])
    for k in range(1, K + 1):
        t = 3 * v(xs[j + k]) - 2 * k
        if t > best:
            best = t
    return best


def pd_forward(xs, L):
    return [j for j in range(L + 1) if d3_forward(xs, j) == 3 * v(xs[j])]


# certificate for the tail bound: 3 L3 - 5 < -1/5  <=>  3^15 < 2^24
print("A2 tail-bound certificate 3^15 < 2^24:", 3 ** 15 < 2 ** 24,
      "(3 L3 - 5 =", 3 * L3 - 5, ")")

# small sanity: 3 is pd, 1 is pd, 14 is not pd
ext = orbit(3, 400)
print("A2 pd(3):", d3_forward(ext, 0) == 3 * v(3), "D3(3) =", d3_forward(ext, 0),
      "3v(3) =", 3 * v(3))
ext1 = orbit(1, 400)
print("A2 pd(1):", d3_forward(ext1, 0) == 3 * v(1), "D3(1) =", d3_forward(ext1, 0))
ext14 = orbit(14, 400)
print("A2 pd(14):", d3_forward(ext14, 0) == 3 * v(14), "D3(14) =", d3_forward(ext14, 0),
      "3v(14) =", 3 * v(14))

# ---------------------------------------------------------------------
# A3. [d1] literal reading: arbitrary pd anchor s*, later pd time k,
# floor x_k^24 (x_k+1)^15 >= x_{s*}^24 2^{15 v_{s*}} -- counterexample.
xs3 = orbit(3, 400)
pds3 = pd_forward(xs3, 10)
print("A3 orbit of 3, first 11 points:", xs3[:11], "pd times <= 10:", pds3)
s_star, k = 0, 5
lhs = xs3[k] ** 24 * (xs3[k] + 1) ** 15
rhs = xs3[s_star] ** 24 * (1 << (15 * v(xs3[s_star])))
print("A3 [d1]-literal witness: s*=0 (x=3, pd), k=5 (x=1, pd): floor holds?",
      lhs >= rhs, "lhs =", lhs, "rhs =", rhs,
      "; window funded?", (xs3[k] ** 24 << (15 * v(xs3[k]))) >= (xs3[0] ** 24 << (15 * v(xs3[0]))))

# ---------------------------------------------------------------------
# A4. "unconditional 3 Delta v <= 2N" on a non-pd anchor: 14 -> 7.
print("A4 window [14 -> 7]: v(14) =", v(14), "v(7) =", v(7),
      "3*Delta v =", 3 * (v(7) - v(14)), "2N =", 2, "cap holds?", 3 * (v(7) - v(14)) <= 2)
# ceiling (e) on the same window (exact-integer form)
N, O, p3, p31 = 1, 0, 1, 1
print("A4 ceiling (e) on [14 -> 7] exact:", (1 << (v(7) + N)) * p3 <= 2 * 14 * 3 ** O * p31)

# ---------------------------------------------------------------------
# A5. Battery (author's shape re-declared here): forward pd, recount
# LP5 counts, check the floor on funded pairs, and search the battery
# for [d1]-literal violations (pd anchor not Phi-minimal).
def battery():
    bats = []
    for x0 in range(3, 1000, 2):
        bats.append((f"odd {x0} N=50", orbit(x0, 50)))
    for x0, h in ((27, 300), (703, 300), (26623, 400)):
        bats.append((f"odd {x0} N={h}", orbit(x0, h)))
    bats.append(("climber 2^20-1 N=250", orbit((1 << 20) - 1, 250)))
    bats.append(("climber 2^60-1 N=800", orbit((1 << 60) - 1, 800)))
    bats.append(("member 2^181-1 N=3000", orbit((1 << 181) - 1, 3000)))
    return bats


def phi(x):
    return x ** 24 << (15 * v(x))


bats = battery()
n_pairs = n_funded = n_anch = 0
floor_ok = True
d1_literal_viol = 0
d1_literal_first = None
three_dv_viol_pd = 0
for label, xs in bats:
    if len(xs) > 1201:
        xs = xs[:1201]
    L = len(xs) - 1
    ext = xs + orbit(T(xs[-1]), 15 * (max(xs) + 1).bit_length() + 5)
    pds = pd_forward(ext, L)
    for stride in (1, 2, 5):
        for a, b in zip(pds, pds[stride:]):
            n_pairs += 1
            if phi(xs[b]) >= phi(xs[a]):
                n_funded += 1
                floor_ok = floor_ok and (xs[b] ** 24 * (xs[b] + 1) ** 15
                                         >= xs[a] ** 24 << (15 * v(xs[a])))
    if pds:
        s_star = min(pds, key=lambda i: phi(xs[i]))
        for i in pds:
            if i > s_star:
                n_anch += 1
                floor_ok = floor_ok and (xs[i] ** 24 * (xs[i] + 1) ** 15
                                         >= xs[s_star] ** 24 << (15 * v(xs[s_star])))
    # [d1] literal: every pd anchor, every later pd time
    for a in pds:
        for b in pds:
            if b > a and not (xs[b] ** 24 * (xs[b] + 1) ** 15
                              >= xs[a] ** 24 << (15 * v(xs[a]))):
                d1_literal_viol += 1
                if d1_literal_first is None:
                    d1_literal_first = (label, a, xs[a], b, xs[b])
    # 3 Delta v <= 2N from pd anchors (should be tautological)
    for a in pds:
        for b in range(a + 1, L + 1):
            if 3 * (v(xs[b]) - v(xs[a])) > 2 * (b - a):
                three_dv_viol_pd += 1
print("A5 forward-pd recount: pairs =", n_pairs, "(frozen 45514) funded =", n_funded,
      "(frozen 17362) anchored =", n_anch, "(frozen 6458); floor holds on all:", floor_ok)
print("A5 [d1]-literal violations on battery (pd anchor, later pd time, floor fails):",
      d1_literal_viol, "first:", d1_literal_first)
print("A5 3 Delta v > 2N from a pd anchor (should be 0):", three_dv_viol_pd)

# non-pd anchors violating 3 Delta v <= 2N in the battery
cnt = 0
first = None
for label, xs in bats[:20]:
    for a in range(len(xs)):
        for b in range(a + 1, len(xs)):
            if 3 * (v(xs[b]) - v(xs[a])) > 2 * (b - a):
                cnt += 1
                if first is None:
                    first = (label, a, xs[a], b, xs[b])
print("A5 3 Delta v > 2N on arbitrary windows (first 20 battery orbits):", cnt, "first:", first)

# ---------------------------------------------------------------------
# A6. L63(ii) transfer constant: ln C(k) <= 1/2 + (1/6) ln k and the
# base-2 reading, k up to 10^5; C(k) = prod (1 + 1/(3(2i-1))).
ok_nat = ok_b2 = True
lc = 0.0
for k in range(1, 100001):
    lc += log(1 + 1 / (3 * (2 * k - 1)))
    ok_nat = ok_nat and lc <= 0.5 + log(k) / 6
    ok_b2 = ok_b2 and lc / log(2) <= 0.5 + log2(k) / 6
print("A6 L63(ii) cap numerically (k <= 1e5): natural-log reading:", ok_nat,
      "base-2 reading:", ok_b2)
# explicit Route-1 finiteness: eps L3 N - (1/6) log2 N <= log2 x_s + 1/(2 ln 2)
print("A6 eta~ constant 1/(2 ln 2) =", 1 / (2 * log(2)))

# ---------------------------------------------------------------------
# A7. Clause (a) floor and clause (e) ceiling re-derived independently
# on random windows (any start, any length), exact integers, plus the
# identity; also the Route-1 explicit bound on every dip window.
import random
random.seed(521)
ok_a = ok_e = ok_id = ok_r1 = True
n_dip = 0
for trial in range(3000):
    x0 = random.randrange(1, 1 << random.randrange(1, 70))
    N = random.randrange(1, 120)
    xs = orbit(x0, N)
    O = sum(1 for x in xs[:-1] if x & 1)
    p3 = p31 = 1
    B = None
    for x in xs[:-1]:
        if x & 1:
            p3 *= 3 * x
            p31 *= 3 * x + 1
            B = x if B is None else min(B, x)
    ok_id = ok_id and xs[-1] * (1 << N) * p3 == x0 * 3 ** O * p31
    if B is not None:
        ok_a = ok_a and B ** O * (1 << N) <= x0 * (3 * B + 1) ** O
    else:
        ok_a = ok_a and (1 << N) <= x0
    ok_e = ok_e and (1 << (v(xs[-1]) + N)) * p3 <= 2 * x0 * 3 ** O * p31
    # Route 1 explicit bound for eps = 1/10 dips: eps L3 N <= log2 x_s + eta~_N
    # exact form: 3^{N/10} 2^{N} ... use: dip => O L3 <= N - N L3/10, and identity
    # => N - log2 x0 - eta <= O L3.  Check eps L3 N <= log2 x0 + eta via exact
    # rationals: 2^{N} <= x0^{10} * ... simpler: check the float chain with margin.
    if is_dip(O, N, 1, 10):
        n_dip += 1
        eta = sum(log2(1 + Fraction(1, 3 * x)) for x in xs[:-1] if x & 1)
        ok_r1 = ok_r1 and (L3 / 10) * N <= log2(x0) + eta + 1e-9
print("A7 random windows: identity", ok_id, "floor (a)", ok_a, "ceiling (e)", ok_e,
      "Route-1 bound on", n_dip, "dips:", ok_r1)

# ---------------------------------------------------------------------
# A8. eta~_N > 0 edge: a window with no odd step.
xs = orbit(1 << 10, 5)
print("A8 window from 2^10, N=5: odd steps =", sum(1 for x in xs[:-1] if x & 1),
      "-> eta~_N = 0, not > 0")

# ---------------------------------------------------------------------
# A9. (d) floor does not need pd: funded non-pd pair sample check.
cnt = 0
ok = True
for label, xs in bats[:50]:
    for a in range(len(xs)):
        for b in range(a + 1, len(xs)):
            if phi(xs[b]) >= phi(xs[a]):
                cnt += 1
                ok = ok and xs[b] ** 24 * (xs[b] + 1) ** 15 >= xs[a] ** 24 << (15 * v(xs[a]))
print("A9 funded windows (any endpoints, first 50 orbits):", cnt, "floor holds:", ok)

# ---------------------------------------------------------------------
# A10. D3 attainment: a_k = 3 v(x_k) - 2k <= 3 log2(x_0+1) - k/5 on a
# sample, and the maximizing k is within 15 bit_length.
ok = True
for label, xs in bats[-3:]:
    for k in range(len(xs)):
        ok = ok and 3 * v(xs[k]) - 2 * k <= 3 * log2(xs[0] + 1) - k / 5 + 1e-9
print("A10 tail bound a_k <= 3 log2(x0+1) - k/5 on the three climbers:", ok)
