#!/usr/bin/env python3
"""Grader's independent spot-check of L21 (frozen on 2026-09-18).

Pure Python, no imports from the repository. Iterates the actual map T.
"""
import sys
from functools import lru_cache
from fractions import Fraction

ok = True
def check(name, cond):
    global ok
    print(f"  [{'ok' if cond else 'FAIL'}] {name}")
    ok = ok and cond

def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def word_and_affine(n, j):
    """Parity word of the first j steps and (a, rho) with T^j(n) = (3^a n + rho)/2^j."""
    w = []
    a = 0
    rho = 0
    v = n
    for i in range(j):
        bit = v % 2
        w.append(bit)
        if bit:
            a += 1
            rho = 3 * rho + 2 ** i
        v = T(v)
    return tuple(w), a, rho, v

# ---- Step 1: brute-force N3(k) by iterating T on one representative per class, k <= 16
def brute_N3(k):
    cnt = 0
    for s in range(2 ** k):
        n = s + 2 ** k  # a positive member of class s mod 2^k
        _, _, _, _ = (None,)*4
        v = n; a = 0; alive = True
        for j in range(1, k + 1):
            if v % 2: a += 1
            v = T(v)
            if not (3 ** a > 2 ** j):
                alive = False; break
        cnt += alive
    return cnt

# ---- Step 1: backward-recursion count for k <= 40 (memo on remaining length and ones so far)
@lru_cache(maxsize=None)
def survivors(j, a, k):
    """Number of completions of a surviving length-j word with a ones to a surviving length-k word."""
    if j == k:
        return 1
    total = 0
    for bit in (0, 1):
        a2 = a + bit
        if 3 ** a2 > 2 ** (j + 1):
            total += survivors(j + 1, a2, k)
    return total

N3 = {k: survivors(0, 0, k) for k in range(1, 41)}
print("N3(1..20):", [N3[k] for k in range(1, 21)])
for k in range(1, 15):
    check(f"brute-force N3({k}) over 2^{k} classes by iterating T equals recursion", brute_N3(k) == N3[k])
check("N3(20) = 27328", N3[20] == 27328)
check("N3(40) = 6402835000", N3[40] == 6402835000)
check("N3(k) >= 1 for all 1 <= k <= 40", all(N3[k] >= 1 for k in range(1, 41)))
check("all-ones class survives every level k <= 40 (3^j > 2^j)", all(3 ** j > 2 ** j for j in range(1, 41)))
check("truncation N3(20)/2^20 -> 0.02606201", 27328 * 10 ** 8 // 2 ** 20 == 2606201)
check("truncation N3(40)/2^40 -> 0.00582334", 6402835000 * 10 ** 8 // 2 ** 40 == 582334)
print("  exact 27328/2^20 =", Fraction(27328, 2 ** 20), "=", 27328 / 2 ** 20)

# ---- Step 2: dip law over states, j <= 300
eq_cases = []
bad1 = []
bad0 = []
levels = set()
for j in range(1, 301):
    dipping_as = []
    for a in range(0, j):
        parent_ok = (j == 1 and a == 0) or (j >= 2 and 3 ** a > 2 ** (j - 1))
        if not parent_ok:
            continue
        if not (3 ** (a + 1) > 2 ** j):
            bad1.append((j, a))
        if 3 ** a < 2 ** j:  # append-0 dips
            dipping_as.append(a)
            if not (2 ** (j - 1) <= 3 ** a < 2 ** j):
                bad0.append((j, a))
            if 2 ** (j - 1) == 3 ** a:
                eq_cases.append((a, j))
            levels.add(j)
    if len(dipping_as) > 1:
        bad0.append(("multi", j, dipping_as))
check("append-1 from a surviving parent never dips, j <= 300", not bad1)
check("append-0 dips only inside the octave, at most one a per level, j <= 300", not bad0)
check("equality 2^(j-1) = 3^a only at (a, j) = (0, 1)", eq_cases == [(0, 1)])
beatty = {(3 ** a).bit_length() for a in range(0, 200)}
check("first-dip levels j <= 300 == {bit_length(3^a)} restricted", levels == {b for b in beatty if b <= 300})
listed = [1, 2, 4, 5, 7, 8, 10, 12, 13, 15, 16, 18, 20, 21, 23, 24, 26, 27, 29]
check("listed Beatty prefix matches bit_length(3^a), a = 0..18", [(3 ** a).bit_length() for a in range(19)] == listed)
# realization witness for all a <= 1500
def witness_ok(a):
    j = (3 ** a).bit_length()
    if j - 1 < a: return False
    w = [1] * a + [0] * (j - 1 - a)
    ones = 0
    for i, bit in enumerate(w, start=1):
        ones += bit
        if not (3 ** ones > 2 ** i): return False
    return 3 ** ones < 2 ** j  # appending 0 at level j dips
check("witness 1^a 0^(j-1-a) then 0 first-dips at bit_length(3^a) for all a <= 1500", all(witness_ok(a) for a in range(1501)))

# ---- Step 3: thresholds on every first-dip class to J = 12, by iterating T
J = 12
classes = {}  # (j, s) -> (a, rho)
never = 0
for s in range(2 ** J):
    n = s + 2 ** J
    v = n; a = 0; rho = 0; dipped = None
    for j in range(1, J + 1):
        bit = v % 2
        if bit:
            a += 1; rho = 3 * rho + 2 ** (j - 1)
        v = T(v)
        if 3 ** a < 2 ** j:
            dipped = j; break
    if dipped is None:
        never += 1
    else:
        key = (dipped, s % 2 ** dipped)
        if key in classes:
            assert classes[key] == (a, rho)
        else:
            classes[key] = (a, rho)
check(f"never-dipped residues mod 2^{J} = N3({J})", never == N3[J])
check(f"partition 2^J = N3(J) + sum FD(j) 2^(J-j)", never + sum(2 ** (J - j) for (j, _) in classes) == 2 ** J)
thr_ok = True
tight = []
for (j, s), (a, rho) in classes.items():
    d = 2 ** j - 3 ** a
    if d <= 0: thr_ok = False; break
    N = rho // d + 1
    # members of the class around the threshold and a few more
    members = sorted({m for m in range(s, s + 2 ** j * 12, 2 ** j) if m >= 1}
                     | {s + 2 ** j * ((N - s) // 2 ** j + t) for t in range(-3, 4)})
    for n in members:
        if n < 1: continue
        w, a_n, rho_n, v = word_and_affine(n, j)
        if (a_n, rho_n) != (a, rho): thr_ok = False; print("affine mismatch", j, s, n); break
        # affine identity against actual orbit value
        if (3 ** a * n + rho) % 2 ** j or (3 ** a * n + rho) // 2 ** j != v: thr_ok = False; print("identity fail", n); break
        if (v < n) != (n >= N): thr_ok = False; print("threshold fail", j, s, n, N, v); break
        if v == n: tight.append((j, s, n))
        # no earlier descent
        u = n
        for i in range(1, j):
            u = T(u)
            if u <= n: thr_ok = False; print("early descent", n, i); break
check(f"threshold form on all {len(classes)} first-dip classes to j = {J}: T^j(n) < n iff n >= floor(rho/d)+1, no earlier descent, affine identity exact", thr_ok)
check("the only tight member (T^j(n) = n) among tested members is n = 1 in class 1 mod 4", tight == [(2, 1, 1)])
w, a1, rho1, v = word_and_affine(1, 2)
check("n = 1: word (1,0), a = 1, rho = 1, d = 1, T^2(1) = 1, n d = rho", w == (1, 0) and a1 == 1 and rho1 == 1 and 4 - 3 == 1 and v == 1 and 1 * 1 == rho1)
orb = [1]
for _ in range(10): orb.append(T(orb[-1]))
check("orbit of 1 is 1,2,1,2,... never below 1 (sigma(1) undefined); chi(1) = 2", orb[:4] == [1, 2, 1, 2] and 3 > 2 and 3 < 4)

# ---- consequence sentence of (i): every member of a never-dipped class has T^j(n) > n for j <= k (k = 12)
cons_ok = True
for s in range(2 ** J):
    for n in (s + 2 ** J, s + 3 * 2 ** J):
        v = n; a = 0; alive = True
        for j in range(1, J + 1):
            if v % 2: a += 1
            v = T(v)
            if not (3 ** a > 2 ** j): alive = False; break
            if alive and v <= n: cons_ok = False
check("consequence: members of never-dipped classes mod 2^12 satisfy T^j(n) > n for all j <= 12", cons_ok)

# ---- Finding 1 boundary
check("literal j = 0 boundary: 3^0 > 2^0 is False (so the reading must be 1 <= j <= k)", not (3 ** 0 > 2 ** 0))

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
