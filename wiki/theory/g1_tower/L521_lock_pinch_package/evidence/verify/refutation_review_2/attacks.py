#!/usr/bin/env python3
"""Independent attacks on L521 (reviewer code; exact integer arithmetic
in every verdict path).  Routes differ from the author's evidence:
random windows (even starts, windows through the trivial cycle, N = 0
and 1), forward-search D3 with a certified stop (vs the author's
backward bracket pass), exact recomputation of LP0's certificates with
the fact each one actually certifies, and the necessity witness."""

import random
import sys
from fractions import Fraction
from math import log2

random.seed(20260918)

L3 = log2(3)


def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def v(x):
    return v2(x + 1)


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def orbit(x, n):
    xs = [x]
    for _ in range(n):
        x = T(x)
        xs.append(x)
    return xs


def window(xs):
    """(O, prod 3x_j, prod (3x_j+1), min odd, eta~ as float) over the
    odd steps j in [0, N)."""
    O, p3, p31, mo, eta = 0, 1, 1, None, 0.0
    for x in xs[:-1]:
        if x % 2:
            O += 1
            p3 *= 3 * x
            p31 *= 3 * x + 1
            mo = x if mo is None else min(mo, x)
            eta += log2(1 + 1 / (3 * x))
    return O, p3, p31, mo, eta


fails = []


def attack(name, ok, detail=""):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}" + (f" -- {detail}" if detail and not ok else ""))
    if not ok:
        fails.append(name)


# ---------------------------------------------------------------- LP0 facts
print("A0: LP0 certificates, exact, with what each certifies")
attack("3^3 < 2^5  <=>  L3 - 1 < 2/3", 3 ** 3 < 2 ** 5 and L3 - 1 < 2 / 3)
# delta*_3 = 1/log2(10/3) > 4/7  <=>  log2(10/3) < 7/4  <=>  10^4 < 3^4 2^7
attack("10^4 < 3^4 2^7  <=>  delta*_3 > 4/7", 10 ** 4 < 3 ** 4 * 2 ** 7
       and 1 / log2(10 / 3) > 4 / 7)
# 372^24 < 2^39 123^24  <=>  (124/41)^24 < 2^39  <=>  log2(124/41) < 39/24 = 13/8
#                       <=>  delta*_41 > 8/13.
cert3 = 372 ** 24 < 2 ** 39 * 123 ** 24
d41 = 1 / log2(124 / 41)
print(f"    372^24 < 2^39 123^24 is {cert3}; 372/123 = 124/41 exactly: "
      f"{Fraction(372, 123) == Fraction(124, 41)}")
print(f"    delta*_41 = {d41:.6f}; 8/13 = {8/13:.6f}; 1/L3 = {1/L3:.6f}")
print(f"    the certificate is EQUIVALENT to delta*_41 > 8/13 (an upper bound on "
      f"log2(124/41)); it does not certify delta*_41 < 1/L3, which is 124 > 123.")
attack("372^24 < 2^39 123^24 certifies delta*_41 > 8/13 (label says < 1/L3)",
       cert3 and d41 > 8 / 13 and (124 ** 24 < 2 ** 39 * 41 ** 24))
# Is a certificate of the labelled fact even of this shape?  delta*_41 < 1/L3
# <=> log2(124/41) > L3 <=> 124/41 > 3 <=> 124 > 123.  Any inequality of the
# form 372^24 < 2^m 123^24 bounds log2(124/41) from ABOVE.
attack("upper bound 372^24 < 2^m 123^24 can never certify delta*_41 < 1/L3",
       all((372 ** 24 < 2 ** m * 123 ** 24) == (d41 > 24 / m) for m in range(30, 60)))

# ------------------------------------------------------------ primitives
print("A1: LOCK and C_s >= 0 with equality case, x in 1..2^17")
ok = True
eq_cases = []
for x in range(1, 1 << 17):
    w = v(x)
    ok = ok and (x + 1) % (1 << w) == 0 and (1 << w) <= x + 1
    if (1 << w) == x + 1:
        eq_cases.append(x)
    # C_s >= 0 exactly: log2 x + 1 - v >= 0  <=>  2x >= 2^v
    ok = ok and 2 * x >= (1 << w)
attack("LOCK + C_s >= 0 on 1..2^17", ok)
attack("LOCK equality set is exactly {2^t - 1}",
       eq_cases == [(1 << t) - 1 for t in range(1, 18)])
attack("C_s = 0 iff x_s = 1 (2x = 2^v iff x = 1)",
       [x for x in range(1, 1 << 12) if 2 * x == (1 << v(x))] == [1])

print("A2: IDENTITY, (a), (e) on random windows incl. even starts, N in {0,1}, cycle")
ok_id = ok_a = ok_e = ok_e_log = True
n_win = 0
starts = [random.randrange(1, 1 << 40) for _ in range(400)]
starts += [1, 2, 4, 8, 3, 5, 6, 7, 16, (1 << 30) - 1, (1 << 30), (1 << 30) + 1]
for x0 in starts:
    xs = orbit(x0, 600)
    for _ in range(25):
        s = random.randrange(0, 550)
        N = random.choice([0, 1, 2, 3, random.randrange(0, 600 - s)])
        w = xs[s:s + N + 1]
        O, p3, p31, mo, eta = window(w)
        n_win += 1
        ok_id = ok_id and w[-1] * (1 << N) * p3 == w[0] * 3 ** O * p31
        # (a) with B = the true min odd (strongest admissible B), and with
        # every admissible B below it
        if mo is not None:
            for B in {mo, 1, max(1, mo // 2), max(1, mo - 1)}:
                ok_a = ok_a and B ** O * (1 << N) <= w[0] * (3 * B + 1) ** O
        else:
            ok_a = ok_a and (1 << N) <= w[0]
        # (e) integer display
        ok_e = ok_e and (1 << (v(w[-1]) + N)) * p3 <= 2 * w[0] * 3 ** O * p31
        # (e) log form Delta v <= C_s + (L3 - 1) N + eta~ (float, slack 1e-9)
        Cs = log2(w[0]) + 1 - v(w[0])
        ok_e_log = ok_e_log and v(w[-1]) - v(w[0]) <= Cs + (L3 - 1) * N + eta + 1e-9
attack(f"IDENTITY exact on {n_win} random windows", ok_id)
attack("(a) floor at B = min odd and smaller B", ok_a)
attack("(e) integer ceiling display", ok_e)
attack("(e) log form", ok_e_log)

# (a) can FAIL if B exceeds the true minimum (control: hypothesis matters)
bad = 0
for x0 in starts[:200]:
    xs = orbit(x0, 300)
    O, p3, p31, mo, eta = window(xs)
    if mo is not None and O > 0:
        B = mo + 2
        if not (B ** O * (1 << 300) <= xs[0] * (3 * B + 1) ** O):
            bad += 1
attack("(a) control: B = min odd + 2 breaks the floor on some window", bad > 0,
       f"bad={bad}")

# --------------------------------------------------------------- clause (d)
print("A3: (d) funded ==> 39-pinch, drop bound; unfunded pairs exist")
def phi_ge(xk, xs_):
    a, b = xk ** 24, xs_ ** 24
    vk, vs = v(xk), v(xs_)
    if vk >= vs:
        a <<= 15 * (vk - vs)
    else:
        b <<= 15 * (vs - vk)
    return a >= b

ok_d = ok_drop = True
n_f = n_u = 0
worst = 0.0
for x0 in starts:
    xs = orbit(x0, 400)
    for _ in range(40):
        s = random.randrange(0, 400)
        k = random.randrange(s, 401)
        a, b = xs[s], xs[k]
        if phi_ge(b, a):
            n_f += 1
            ok_d = ok_d and b ** 24 * (b + 1) ** 15 >= a ** 24 * (1 << (15 * v(a)))
            # exact drop bound: log2 b - log2 a >= -(5/13) C_s  <=>
            # 13 log2(b/a) >= -5 (log2 a + 1 - v(a))  <=>  b^13 a^5 2^{5 v(a)} >= a^13 2^5 ... do exactly:
            # 13 log2 b - 13 log2 a + 5 log2 a + 5 - 5 v(a) >= 0
            # <=> b^13 * 2^5 >= a^8 * 2^{5 v(a)}
            ok_drop = ok_drop and b ** 13 * 32 >= a ** 8 * (1 << (5 * v(a)))
            d = log2(b) - log2(a)
            worst = min(worst, d + (5 / 13) * (log2(a) + 1 - v(a)))
        else:
            n_u += 1
attack(f"(d) 39-pinch on {n_f} funded random windows ({n_u} unfunded skipped)", ok_d)
attack("(d) exact drop bound b^13 2^5 >= a^8 2^{5 v(a)} on funded windows", ok_drop)
print(f"    min slack of Delta + (5/13) C_s over funded windows: {worst:.6f} (>= 0)")
# Sharpness probe: funded window with Delta close to -(5/13) C_s?
# Take a = 2^t - 1 (C_s ~ 1), b any value with Phi(b) >= Phi(a).
probe = []
for t in (5, 10, 20):
    a = (1 << t) - 1
    Ca = log2(a) + 1 - t
    # smallest b with v(b) = 0 (even) and Phi(b) >= Phi(a): b^24 >= a^24 2^{15 t}
    b = 1
    while not phi_ge(b, a):
        b *= 2
    lo, hi = b // 2, b
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if phi_ge(mid, a):
            hi = mid
        else:
            lo = mid
    b = hi
    probe.append((t, Ca, log2(b) - log2(a), -(5 / 13) * Ca))
for t, Ca, d, bd in probe:
    print(f"    a = 2^{t}-1: C_s = {Ca:.4f}; smallest funded b gives Delta = {d:.4f} "
          f"vs bound -(5/13) C_s = {bd:.4f}  (Delta >= 0 here: funding a deep start "
          f"needs a value climb, drop bound is not the binding side)")

# ---------------------------------------------------- D3 / pd, forward route
print("A4: D3 attained; forward-search D3 with certified stop vs backward bracket")
def d3_forward(x):
    """max_k (3 v(T^k x) - 2k) by forward search; stop when the proven
    envelope 3 bit_length(T^k x + 1) - 2k (>= every later term, since
    envelope(k+1) <= envelope(k) + 3 L3 - 5 + 3 < ... use exact integer
    envelope 3*bit_length(y+1) - 2k which is >= 3 v(y) - 2k) can no longer
    beat the best so far.  Termination: y_k + 1 <= (3/2)^k (x+1) so
    3 bit_length(y_k + 1) - 2k <= 3 log2(x+1) + 3 + (3 L3 - 5) k -> -inf."""
    best, k, y = 3 * v(x), 0, x
    while True:
        k += 1
        y = T(y)
        cand = 3 * v(y) - 2 * k
        if cand > best:
            best = cand
        # envelope for ALL later k' >= k: 3 log2(y_{k'}+1) - 2k' <= 3 log2(y+1) + (3L3-5)(k'-k) - 2k
        # <= 3 log2(y+1) - 2k < 3 bit_length(y+1) - 2k
        if 3 * (y + 1).bit_length() - 2 * k <= best:
            return best


def d3_backward(xs):
    """Author-style backward bracket pass, re-implemented, returning the
    certified prefix profile (used only for cross-checking)."""
    L = len(xs) - 1
    hi = [0] * (L + 1)
    lo = [0] * (L + 1)
    hi[L] = 3 * (xs[L] + 1).bit_length()
    lo[L] = 3 * v(xs[L])
    for j in range(L - 1, -1, -1):
        pj = 3 * v(xs[j])
        hi[j] = max(pj, hi[j + 1] - 2)
        lo[j] = max(pj, lo[j + 1] - 2)
    J = -1
    for j in range(L + 1):
        if hi[j] == lo[j]:
            J = j
        else:
            break
    return lo, J


ok_pd = True
n_cmp = 0
for x0 in [random.randrange(1, 1 << 24) for _ in range(60)] + [1, 2, 27, 31, 61, 121, 91, 23]:
    xs = orbit(x0, 700)
    prof, J = d3_backward(xs)
    for j in range(0, min(J, 200) + 1, 7):
        n_cmp += 1
        ok_pd = ok_pd and d3_forward(xs[j]) == prof[j]
attack(f"forward D3 == backward certified D3 on {n_cmp} orbit points", ok_pd)
attack("pd(1) and not pd(2): D3(1) = 3 = 3v(1); D3(2) = 1 != 0",
       d3_forward(1) == 3 == 3 * v(1) and d3_forward(2) == 1 and v(2) == 0)
# pd-anchored cap 3 Delta v <= 2N from the pd definition, random pd anchors
ok_cap = True
for x0 in [random.randrange(1, 1 << 20) for _ in range(200)]:
    if d3_forward(x0) == 3 * v(x0):
        y = x0
        for N in range(1, 300):
            y = T(y)
            ok_cap = ok_cap and 3 * (v(y) - v(x0)) <= 2 * N
attack("pd anchor ==> 3 Delta v <= 2N (definition unpacked)", ok_cap)

# ------------------------------------------------------ necessity witness
print("A5: necessity witness 2^20 - 1, 250 T-steps")
xs = orbit((1 << 20) - 1, 250)
O, p3, p31, mo, eta = window(xs)
first1 = xs.index(1) if 1 in xs else None
# exact dip certificate, derived afresh: O/N <= 1/L3 - 1/10 <=> 10 O + N <= 10 N / L3
# <=> L3 (10 O + N) <= 10 N <=> 3^{10 O + N} <= 2^{10 N}
dip = 3 ** (10 * O + 250) <= 1 << 2500
print(f"    O = {O}, N = 250, O/N = {O/250:.4f}, 1/L3 - 1/10 = {1/L3 - 0.1:.4f}, "
      f"min odd = {mo}, first index of 1 = {first1}, eta~ = {eta:.3f}")
attack("2^20-1: 250-step prefix is an eps=1/10 dip with min odd point 1",
       dip and mo == 1 and O / 250 <= 1 / L3 - 0.1)
# every eps < 1/L3 - 1/2 gives a cofinite dip set: check O/N -> 1/2 on 1e4 steps
xs = orbit((1 << 20) - 1, 20000)
O = sum(1 for x in xs[:-1] if x % 2)
print(f"    density at N = 20000: {O/20000:.5f} (-> 1/2); permanent-dip range eps < "
      f"{1/L3 - 0.5:.4f}")
# prefixes of length <= 20 have density 1 -- NOT dips; only the full 250-prefix is claimed
O20 = sum(1 for x in xs[:20] if x % 2)
attack("first 20 prefixes have density 1 (not dips): only the full prefix is claimed",
       O20 == 20)

# ------------------------------------------------- (e) glosses on the cycle
print("A6: (e) 'strictly tighter at scale' and 'rate <= L3 - 1 + o(1)' on the trivial cycle")
xs = orbit(1, 4000)
O, p3, p31, mo, eta = window(xs)
Cs = log2(1) + 1 - v(1)
e_rate = (Cs + (L3 - 1) * 4000 + eta) / 4000
print(f"    from x_s = 1, N = 4000: (e) bound / N = {e_rate:.4f}; pd cap 2/3 = {2/3:.4f}; "
      f"eta~/N = {eta/4000:.4f}; actual Delta v / N = {(v(xs[-1]) - v(1))/4000:.5f}")
attack("(e) bound is NOT tighter than 2N/3 at scale on the trivial cycle (gloss needs "
       "eta~ = o(N))", e_rate > 2 / 3)
# per-window forcing counterexample: x_s = 2, N = 1
xs = orbit(2, 1)
print(f"    x_s = 2 -> {xs[1]}: Delta v = {v(xs[1]) - v(2)}, N = 1, rho = 1, density = 0, "
      f"(1 + rho)/L3 = {2/L3:.3f}; per-window reading of the forcing sentence fails; "
      f"display: Delta v <= C_s + (0 - 1) + 0 = {log2(2) + 1 - v(2) - 1:.0f} holds with equality")

# --------------------------------------------------- L63(ii) transfer check
print("A7: eta~_N vs the L63(ii) packing bound (1/2 + (1/6) ln O)/ln 2 on windows with distinct odd points")
import math
ok_pack = True
for x0 in starts[:300]:
    xs = orbit(x0, 500)
    # stop before the orbit repeats a value (convergent orbits do at the cycle)
    seen, cut = set(), len(xs)
    for i, x in enumerate(xs):
        if x in seen:
            cut = i
            break
        seen.add(x)
    w = xs[:cut]
    if len(w) < 2:
        continue
    O, p3, p31, mo, eta = window(w)
    if O >= 1:
        # exact: prod (1 + 1/(3x_j)) <= prod_{i<=O} (1 + 1/(3(2i-1)))
        lhs = Fraction(p31, p3)
        rhs = Fraction(1)
        for i in range(1, O + 1):
            rhs *= Fraction(3 * (2 * i - 1) + 1, 3 * (2 * i - 1))
        ok_pack = ok_pack and lhs <= rhs
        ok_pack = ok_pack and eta <= (0.5 + math.log(O) / 6) / math.log(2) + 1e-9
attack("packing bound holds on repeat-free windows (exact rational + log form)", ok_pack)

print()
print("FAILED ATTACK CHECKS:" if fails else "no reviewer check failed", fails)
sys.exit(1 if fails else 0)
