#!/usr/bin/env python3
"""Independent reviewer legs for L329 (fresh-context review, frozen 2026-09-18).

Standard library only; exact integer / Fraction arithmetic in every verdict.
Structurally distinct from the author's evidence:
  A. block-exhaustive pinning: every odd x in B_j (not orbit runs), words
     followed by explicit T-steps with parity bookkeeping (no syr_step),
     class congruence mod 2^{E(w)} for every prefix, class counts in the
     sharp units 2^{j-E}, word count vs W, max dwell vs L*(j).
  B. Lemma T by inverse construction: rebuild x mod 2^N from every parity
     vector via the inverse recursion and check the forward map returns it.
  C. Constants to large ranges as exact integers: complement identity,
     no-222 inequality, W recurrence and bound, hover chain, delta values.
  D. Orbit-level (c) and (d) on every odd seed below a bound (runs cut by
     T-step iteration), including the (d) mass bound for every L_0.
  E. Real-interval fence (f): the proof's split at b_j versus the real
     threshold c_j = (2^{j+2}-1)/3; exhibit the failing step and run the
     corrected greedy induction to long words, verifying realizers exactly.
Exit 0 iff every leg passes.
"""

import sys
from fractions import Fraction
from itertools import product

fails = []


def check(name, ok, detail=""):
    tag = "ok" if ok else "FAIL"
    print(f"  [{tag}] {name}" + (f" -- {detail}" if detail and not ok else ""))
    if not ok:
        fails.append(name)
    return ok


def b_of(j):
    return (2 ** (j + 2) - 2) // 3


def e_min(L):
    m = L - 1
    return m + m // 2


def l_star(j):
    L = 1
    while e_min(L) < j + 1:
        L += 1
    return L


# W by brute force (m <= 16) and by a *different* DP: count by last two letters
def w_brute(m):
    n = 0
    for w in product("12", repeat=m):
        s = "".join(w)
        if "11" not in s and "222" not in s:
            n += 1
    return n


def w_pairs(limit):
    # state = last two letters as a string; W(0)=1, W(1)=2 handled directly
    table = [1, 2]
    states = {"12": 1, "21": 1, "22": 1}  # length-2 words (11 excluded)
    table.append(sum(states.values()))
    for _ in range(3, limit + 1):
        nxt = {}
        for st, cnt in states.items():
            for c in "12":
                s3 = st + c
                if "11" in s3 or "222" in s3:
                    continue
                nxt[s3[1:]] = nxt.get(s3[1:], 0) + cnt
        states = nxt
        table.append(sum(states.values()))
    return table


W = w_pairs(3000)

# ---------------------------------------------------------------- Leg A
print("Leg A: block-exhaustive pinning and word structure")


def inblock_word(x, j):
    """Letters of the in-block Syracuse trajectory from odd x in B_j, via T."""
    lo, hi = 2**j, 2 ** (j + 1)
    word = []
    y = x
    while True:
        # one Syracuse step by explicit T-steps: odd step then halvings
        z = (3 * y + 1) // 2
        v = 1
        while z % 2 == 0:
            z //= 2
            v += 1
        if not (lo <= z < hi):
            return word
        word.append(v)
        y = z


A_ok = True
A_detail = []
JMAX_A = 20
for j in range(2, JMAX_A + 1):
    lo, hi = 2**j, 2 ** (j + 1)
    bj = b_of(j)
    words = {}
    max_dwell = 1
    for x in range(lo + 1, hi, 2):
        w = inblock_word(x, j)
        words[x] = w
        max_dwell = max(max_dwell, len(w) + 1)
        # (a): letters forced by position; each letter in {1,2}
        y = x
        for v in w:
            if not ((v == 1 and y <= bj) or (v == 2 and y > bj)):
                A_ok = False
                A_detail.append(f"letter/position mismatch j={j} x={x}")
            y = (3 * y + 1) // 2**v
        s = "".join(map(str, w))
        if "11" in s or "222" in s:
            A_ok = False
            A_detail.append(f"forbidden subword j={j} x={x} w={s}")
        m = len(w)
        E = sum(w)
        if not (m + m // 2 <= E <= m + -(-2 * m // 3)):
            A_ok = False
            A_detail.append(f"E bracket j={j} x={x}")
    # pinning: for every prefix length m and prefix word, all x with that
    # prefix agree mod 2^{E(prefix)}; class size <= 2^{max(0,j-E)} (sharp)
    for m in range(1, max_dwell):
        classes = {}
        for x, w in words.items():
            if len(w) >= m:
                classes.setdefault(tuple(w[:m]), []).append(x)
        if len(classes) > W[m]:
            A_ok = False
            A_detail.append(f"more words than W: j={j} m={m}")
        for pre, xs in classes.items():
            E = sum(pre)
            if len({x % 2**E for x in xs}) != 1:
                A_ok = False
                A_detail.append(f"pin fail j={j} pre={pre}")
            if len(xs) > 2 ** max(0, j - E):
                A_ok = False
                A_detail.append(f"class too big j={j} pre={pre} n={len(xs)}")
            if len(xs) > max(1, 2 ** (j + 1 - E)):
                A_ok = False
                A_detail.append(f"claim count fail j={j} pre={pre}")
    if max_dwell >= l_star(j):
        A_detail.append(f"NOTE hover point exists j={j} max_dwell={max_dwell}")
check(f"A: all odd x in B_j, j=2..{JMAX_A}: forced letters, no 11/222, "
      "E bracket, prefix pinning mod 2^E, sharp class count, word count <= W",
      A_ok, "; ".join(A_detail[:5]))
for d in A_detail:
    if d.startswith("NOTE"):
        print("     ", d)
# report block max dwell vs L*(j) for the record
print("      max in-block dwell by j (all odd entries):",
      {j: max(len(inblock_word(x, j)) + 1 for x in range(2**j + 1, 2**(j+1), 2))
       for j in range(2, 17)})
print("      L*(j):", {j: l_star(j) for j in range(2, 17)})

# ---------------------------------------------------------------- Leg B
print("Leg B: Lemma T via inverse construction")


def t_forward_parities(x, N):
    bits = []
    for _ in range(N):
        bits.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return tuple(bits)


def inverse_lift(p):
    """Given parity vector p of length N, return the unique x mod 2^N."""
    # recursive: x mod 2^N determined by p[0] and T(x) mod 2^{N-1}
    N = len(p)
    if N == 0:
        return 0
    y = inverse_lift(p[1:])  # T(x) mod 2^{N-1}
    mod = 2**N
    if p[0] == 0:
        return (2 * y) % mod
    # odd: (3x+1)/2 = y mod 2^{N-1} -> 3x = 2y - 1 mod 2^N
    inv3 = pow(3, -1, mod)
    x = ((2 * y - 1) * inv3) % mod
    assert x % 2 == 1
    return x


B_ok = True
for N in range(1, 15):
    seen = set()
    for p in product((0, 1), repeat=N):
        x = inverse_lift(p)
        seen.add(x)
        if t_forward_parities(x, N) != p:
            B_ok = False
    B_ok &= len(seen) == 2**N
check("B: inverse construction hits every parity vector, N <= 14; forward "
      "map returns it; all 2^N lifts distinct", B_ok)

# ---------------------------------------------------------------- Leg C
print("Leg C: constants as exact integers, large ranges")
C1 = all(-(-(2 ** (j + 2) - 1) // 3) == b_of(j) + 1 for j in range(0, 3001))
check("C1: ceil((2^{j+2}-1)/3) = b_j + 1 for j = 0..3000 (both parities)", C1)
C1b = all(b_of(j) % 2 == 0 and 2**j <= b_of(j) < 2 ** (j + 1)
          for j in range(2, 3001))
check("C1b: b_j is even and lies in B_j for j = 2..3000", C1b)
C2 = all(27 * (2 ** (j + 1) - 1) + 37 < 2 ** (j + 6) for j in range(1, 3001))
check("C2: 27 x + 37 < 2^{j+6} at x = 2^{j+1}-1, j = 1..3000", C2)
C2b = not (27 * (2**1 - 1) + 37 < 2**6)  # j = 0 fails, as the proof says j>=1
check("C2b: the no-222 inequality fails at j = 0 (so 'j >= 1' is sharp)", C2b)
C3 = all(W[m] == w_brute(m) for m in range(0, 17))
check("C3: pair-state DP equals brute enumeration for m <= 16", C3)
check("C3b: W(0..7) = 1,2,3,4,5,7,9,12", W[:8] == [1, 2, 3, 4, 5, 7, 9, 12])
C4 = all(W[m] == W[m - 2] + W[m - 3] for m in range(4, 3001))
check("C4: W(m) = W(m-2) + W(m-3), m = 4..3000", C4)
check("C4b: recurrence fails at m = 3 (so 'm >= 4' is needed)",
      W[3] != W[1] + W[0])
C5 = all(3**m * W[m] <= 2 * 4**m for m in range(0, 3001))
check("C5: W(m) <= 2 (4/3)^m as 3^m W(m) <= 2 4^m, m = 0..3000", C5)
check("C5b: 7/3 < 64/27 as integers (7*27 < 3*64)", 7 * 27 < 3 * 64)
# (d) constants
q2 = Fraction(4, 3) ** 2 / 8
check("C6: q^2 = 2/9 and 2/9 < 1/4", q2 == Fraction(2, 9) and q2 < Fraction(1, 4))


def delta_sq(L0):
    # delta(L0)^2 = 2^5 (L0+1)^2 (2/9)^{L0-1}
    return Fraction(2**5 * (L0 + 1) ** 2) * Fraction(2, 9) ** (L0 - 1)


check("C7: delta(10)^2 < (8/100)^2, delta(15)^2 < (1/400)^2, "
      "delta(20)^2 < (1/10000)^2",
      delta_sq(10) < Fraction(8, 100) ** 2
      and delta_sq(15) < Fraction(1, 400) ** 2
      and delta_sq(20) < Fraction(1, 10000) ** 2)
check("C7b: delta(10) = 1408/3^9 and delta(20) = 86016/3^19 exactly",
      delta_sq(10) == Fraction(1408, 3**9) ** 2
      and delta_sq(20) == Fraction(86016, 3**19) ** 2)
# how tight: delta(9), delta(14), delta(19) do NOT satisfy the next bound
print("      delta(10)^2*(100/8)^2 =", float(delta_sq(10) * Fraction(100, 8) ** 2),
      " delta(15)^2*400^2 =", float(delta_sq(15) * 400**2),
      " delta(20)^2*10^8 =", float(delta_sq(20) * 10**8))
# (e) constants
check("C8: 2^79 < 3^50 and 2^80 > 3^50", 2**79 < 3**50 < 2**80)
check("C8b: (4/3)^50 < 2^21 as 4^50 < 2^21 3^50", 4**50 < 2**21 * 3**50)
C9 = True
for j in range(2, 3001):
    m = l_star(j) - 1
    C9 &= 3 * m <= 2 * (j + 1) + 6           # L*(j)-1 <= (2/3)(j+1) + 2
    C9 &= e_min(l_star(j)) >= j + 1 and e_min(l_star(j) - 1) < j + 1
    C9 &= W[m] ** 25 < 6**25 * 2 ** (7 * (j + 1))
check("C9: L*(j) minimal, L*(j)-1 <= (2/3)(j+1)+2, and "
      "W(L*(j)-1)^25 < 6^25 2^{7(j+1)}, j = 2..3000", C9)
check("C9b: L*(12..16) = 10,11,11,12,13",
      [l_star(j) for j in range(12, 17)] == [10, 11, 11, 12, 13])
# geometric (d) form directly against the (c) cap, all j, all L < L*(j):
# W(L-1) 2^{j+1-E_min(L)} <= 2^{j+5/2} q^{L-1}  <=>  squared integer form
C10 = True
for j in range(2, 400):
    for L in range(2, l_star(j)):
        m = L - 1
        lhs = W[m] * 2 ** (j + 1 - e_min(L))
        # rhs^2 = 2^{2j+5} (2/9)^{m}; compare lhs^2 * 9^m <= 2^{2j+5} 2^m
        C10 &= lhs**2 * 9**m <= 2 ** (2 * j + 5 + m)
check("C10: (c) cap <= 2^{j+5/2} q^{L-1} for all 2 <= L < L*(j), j < 400", C10)
check("C10b: q/(1-q) < 1  <=>  q < 1/2  <=>  q^2 < 1/4", q2 < Fraction(1, 4))

# ---------------------------------------------------------------- Leg D
print("Leg D: orbit-level (c) and (d) over every odd seed below a bound")


def runs_via_t(seed):
    """(j, entry, dwell, word) for maximal same-block runs, by T-iteration."""
    out = []
    x = seed
    cur_j = x.bit_length() - 1
    entry, dwell, word = x, 1, []
    values = {x}
    while x != 1:
        z = 3 * x + 1
        v = 0
        while z % 2 == 0:
            z //= 2
            v += 1
        x = z
        if x in values and x != 1:
            raise RuntimeError("repeated value")
        values.add(x)
        j = x.bit_length() - 1
        if j == cur_j:
            dwell += 1
            word.append(v)
        else:
            out.append((cur_j, entry, dwell, tuple(word)))
            cur_j, entry, dwell, word = j, x, 1, []
    out.append((cur_j, entry, dwell, tuple(word)))
    return out


D_ok = True
D_detail = []
SEED_BOUND = 2**13
seeds = list(range(3, SEED_BOUND, 2)) + [27, 26623, 82411, 2**20 - 1,
                                          2**30 + 1, 3**25 + 2, 7**20]
for seed in seeds:
    rs = runs_via_t(seed)
    byj = {}
    for j, entry, dwell, word in rs:
        if j < 2:
            continue
        byj.setdefault(j, []).append(dwell)
    for j, dwells in byj.items():
        Lst = l_star(j)
        top = max(dwells)
        for L in range(2, top + 1):
            R = sum(1 for d in dwells if d >= L)
            cap = W[L - 1] * max(1, 2 ** (j + 1 - e_min(L)))
            if R > cap:
                D_ok = False
                D_detail.append(f"(c) fail seed={seed} j={j} L={L} R={R} cap={cap}")
        # (d): for every L0 >= 2, 2^{-j} sum_{L0<=dwell<L*} dwell <= delta(L0)
        for L0 in range(2, top + 1):
            mass = sum(d for d in dwells if L0 <= d < Lst)
            # compare mass^2 <= 2^{2j} delta(L0)^2 exactly
            if Fraction(mass**2) > Fraction(2 ** (2 * j)) * delta_sq(L0):
                D_ok = False
                D_detail.append(f"(d) fail seed={seed} j={j} L0={L0}")
        # (e): hover count <= W(L*-1)
        H = sum(1 for d in dwells if d >= Lst)
        if H > W[Lst - 1]:
            D_ok = False
            D_detail.append(f"(e) fail seed={seed} j={j}")
        if H > 0:
            D_detail.append(f"NOTE hover run seed={seed} j={j} H={H}")
check(f"D: (c) run-count law, (d) mass bound for every L0, (e) H_j <= W "
      f"on all odd seeds < 2^13 plus large seeds", D_ok,
      "; ".join(d for d in D_detail if not d.startswith("NOTE"))[:300])
notes = [d for d in D_detail if d.startswith("NOTE")]
print(f"      hover-run notes: {len(notes)}", notes[:5])

# ---------------------------------------------------------------- Leg E
print("Leg E: the (f) real-interval induction at split b_j and at c_j")


def f1(x):
    return (3 * x + 1) / 2


def f2(x):
    return (3 * x + 1) / 4


def image_open(I, f):
    a, b = I
    return (f(a), f(b))  # affine increasing


E_defect_shown = False
for j in range(2, 13):
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    bj = Fraction(b_of(j))
    cj = Fraction(2 ** (j + 2) - 1, 3)
    # the proof's high region (b_j, 2^{j+1}): take I' = (b_j, min(c_j, hi))
    Ip = (bj, min(cj, hi))
    img = image_open(Ip, f2)
    # the proof asserts img subset (2^j, 2^{j+1}); it is not: img[1] <= 2^j
    if img[1] <= lo:
        E_defect_shown = True
    if j == 2:
        print(f"      j=2: b_2={bj}, c_2={cj}; low region (4, b_2] = (4,4] is empty;"
              f" I'=({Ip[0]},{Ip[1]}) in the proof's high region maps under"
              f" (3x+1)/4 to ({img[0]},{img[1]}), disjoint from (4,8)")
check("E1: for j = 2..12 the proof's high-region map sends the nondegenerate "
      "interval (b_j, c_j) below 2^j (the b_j split step is false)",
      E_defect_shown)
# exact gap: c_j - b_j = 1 (j even) or 1/3 (j odd)
E2 = all(Fraction(2 ** (j + 2) - 1, 3) - b_of(j) == (1 if j % 2 == 0 else Fraction(1, 3))
         for j in range(2, 200))
check("E2: c_j - b_j = 1 for even j and 1/3 for odd j (j = 2..199)", E2)


def greedy_words(j, M, split):
    """Greedy induction with the given real split; returns (word, interval)."""
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    I = (lo, hi)
    word = []
    for _ in range(M):
        a, b = I
        low = (a, min(b, split))
        high = (max(a, split), b)
        # prefer the low side when nondegenerate (any rule works for c_j)
        if low[0] < low[1]:
            Ip, f, v = low, f1, 1
        elif high[0] < high[1]:
            Ip, f, v = high, f2, 2
        else:
            return word, None
        img = image_open(Ip, f)
        if not (lo <= img[0] and img[1] <= hi):
            return word, None  # left the block: induction broke
        word.append(v)
        I = img
    return word, I


def realizes(x, word, j):
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    if not (lo < x < hi):
        return False
    for v in word:
        x = f1(x) if v == 1 else f2(x)
        if not (lo < x < hi):
            return False
    return True


E3 = True
E4 = True
for j in range(2, 13):
    cj = Fraction(2 ** (j + 2) - 1, 3)
    w, I = greedy_words(j, 300, cj)
    if I is None or len(w) != 300:
        E3 = False
        continue
    mid = (I[0] + I[1]) / 2
    # the final interval is the image; realizer of the word is its preimage.
    # Check realizability by picking a point in the START interval: pull back.
    # Simpler: rebuild the start interval by tracking preimages.
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    start = (lo, hi)
    cur = (lo, hi)
    # forward-track the start interval restricted at each step
    # (recompute the induction keeping the original-coordinates interval)
    A, B = lo, hi  # current interval in original coordinates via affine maps
    # keep the affine map g(x) = p x + r that sends start to current
    p, r = Fraction(1), Fraction(0)
    Astart, Bstart = lo, hi
    for v in w:
        cur_lo = p * Astart + r
        cur_hi = p * Bstart + r
        split = cj
        if v == 1:
            new_lo, new_hi = cur_lo, min(cur_hi, split)
        else:
            new_lo, new_hi = max(cur_lo, split), cur_hi
        # pull back to start coordinates
        Astart, Bstart = (new_lo - r) / p, (new_hi - r) / p
        # compose the letter map
        if v == 1:
            p, r = p * Fraction(3, 2), r * Fraction(3, 2) + Fraction(1, 2)
        else:
            p, r = p * Fraction(3, 4), r * Fraction(3, 4) + Fraction(1, 4)
    x0 = (Astart + Bstart) / 2
    E4 &= Astart < Bstart and realizes(x0, w, j)
    s = "".join(map(str, w))
    E4 &= "11" not in s and "222" not in s
check("E3: corrected split c_j: greedy induction runs 300 letters, j = 2..12",
      E3)
check("E4: a midpoint of the pulled-back start interval realizes the whole "
      "300-letter word exactly (Fractions), and the word avoids 11 and 222",
      E4)
# with split b_j: does the literal induction break for some j?
broke = {}
for j in range(2, 13):
    w, I = greedy_words(j, 300, Fraction(b_of(j)))
    broke[j] = (len(w), I is not None)
print("      literal b_j split, low-side-preferred greedy: letters reached, survived:",
      broke)
# every real phase has an infinite corrected-split word: check the one-step
# invariance [2^j, 2^{j+1}) -> [2^j, 2^{j+1}) at the endpoints exactly
E5 = True
for j in range(2, 200):
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    cj = Fraction(2 ** (j + 2) - 1, 3)
    E5 &= lo <= f1(lo) and f1(cj) == hi and f2(cj) == lo and f2(hi) < hi
check("E5: with split c_j, f1[2^j,c_j) and f2[c_j,2^{j+1}) both land in "
      "[2^j,2^{j+1}) (endpoint algebra, j = 2..199)", E5)

print()
print("ALL LEGS PASS" if not fails else f"LEG FAILURES: {fails}")
sys.exit(0 if not fails else 1)
