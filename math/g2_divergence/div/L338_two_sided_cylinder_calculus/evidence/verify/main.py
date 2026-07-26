#!/usr/bin/env python3
"""V13 original attack on L338.

Threats:
 A. Theorem F in the proof-slip region: the filed chain drops an Ms
    factor at the even-step split (s >= 1, a >= 1). If the THEOREM
    were false exactly there, the slip would be fatal, not cosmetic.
    Attack: adversarial x = 2^a d - 1 (long odd prefixes, then even
    steps), all-odd giants 2^a - 1, and random 60-bit odds; s <= 5,
    n <= 60; exact bit-length bracketing with big-int fallback.
 B. Lemma R at MECHANISM level: the evidence checks max dwell per
    block; I re-run the proof's own construction -- longest arc I of
    the m-step itinerary partition, check spacing 2^{E+1} < 8 3^m
    <= |I|, then find an odd integer INSIDE I with dwell >= m+1.
 C. Uniqueness boundary: at L = L**(j), group dwell >= L entries by
    exact word -- every group must be a singleton (claim); also
    exhibit that below L** repetition DOES occur somewhere (context
    datum, shows the threshold is not vacuously placed).
Exit 0 iff no witness against the claim.
"""
import random
import sys
from fractions import Fraction

random.seed(13338)
fails = []


def M(s):
    return (8 ** (s + 1) - 5 ** (s + 1)) // 3


def odd_count_traj(x, n):
    k = 0
    for _ in range(n):
        if x % 2 == 1:
            k += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return k


def thm_f_holds(x, n, s):
    k = odd_count_traj(x, n)
    if n > k + s:
        return True  # hypothesis not triggered
    lhs_exp = 5**s * k
    xp1 = x + 1
    ms = M(s)
    # bracket: 2^{lhs_exp} <= (x+1)^{ms}; (x+1) >= 2^{bl-1}
    bl = xp1.bit_length()
    if lhs_exp <= ms * (bl - 1):
        return True
    if xp1 == 1 << (bl - 1):
        return lhs_exp <= ms * (bl - 1)
    # exact fallback (bounded sizes only)
    if ms * bl <= 2_000_000:
        return (1 << lhs_exp) <= xp1**ms
    return None  # too big; skip


# --- A -------------------------------------------------------------
cases = []
for a in range(1, 25):
    for d in (1, 3, 5, 21):
        cases.append((1 << a) * d - 1)
cases += [random.getrandbits(60) | 1 for _ in range(300)]
checked = 0
for x in cases:
    for s in range(0, 6):
        for n in range(0, 61):
            r = thm_f_holds(x, n, s)
            if r is False:
                fails.append(("Theorem F breach", x, n, s))
            elif r is True:
                checked += 1

# corollary at s=1 on the same set: 2^{5(n-1)} <= (x+1)^13 when
# at most one even among first n
for x in cases:
    y, evens = x, 0
    for n in range(1, 61):
        if n > 1:
            pass
        # recompute evens among first n points
    # direct: walk once
for x in cases[:120]:
    t, evens = x, 0
    for n in range(1, 61):
        if t % 2 == 0:
            evens += 1
        t = t // 2 if t % 2 == 0 else (3 * t + 1) // 2
        if evens <= 1:
            xp1 = x + 1
            if 13 * (xp1.bit_length()) <= 2_000_000:
                if (1 << (5 * (n - 1))) > xp1**13:
                    fails.append(("corollary breach", x, n))

# --- B: Lemma R mechanism -------------------------------------------
def gamma(j):
    return Fraction(2 ** (j + 2) - 1, 3)


def f_map(x, j):
    return (3 * x + 1) / 2 if x < gamma(j) else (3 * x + 1) / 4


def preimage(y, j):
    g = gamma(j)
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    x = (2 * y - 1) / 3
    if lo <= x < g:
        return x
    x = (4 * y - 1) / 3
    if g <= x < hi:
        return x
    return None


def dwell_j(x, j):
    lo, hi = 2**j, 2 ** (j + 1)
    d = 0
    while lo <= x < hi:
        d += 1
        y = 3 * x + 1
        x = y >> ((y & -y).bit_length() - 1)
    return d


for j in (10, 14, 18, 22):
    m = 0
    while 8 * (m + 2) * 3 ** (m + 1) <= 2**j:
        m += 1
    if 8 * (m + 1) * 3**m > 2**j:
        continue
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    chain, cur = [], gamma(j)
    for _ in range(m):
        chain.append(cur)
        cur = preimage(cur, j)
        if cur is None:
            break
    cuts = sorted(set([lo] + chain))
    best_len, best_lo, best_hi = -1, None, None
    for i, c in enumerate(cuts):
        nxt = cuts[i + 1] if i + 1 < len(cuts) else hi
        if nxt - c > best_len:
            best_len, best_lo, best_hi = nxt - c, c, nxt
    if best_len < 8 * 3**m:
        fails.append(("arc pigeonhole short", j, m, float(best_len)))
        continue
    # word + E of the arc
    x, word = (best_lo + best_hi) / 2, []
    for _ in range(m):
        word.append(1 if x < gamma(j) else 2)
        x = f_map(x, j)
    E = sum(word)
    if not 2 ** (E + 1) < 8 * 3**m:
        fails.append(("spacing bound breach", j, m, E))
    # find odd integer in (best_lo, best_hi) with dwell >= m+1
    start = int(best_lo) + 1
    found = False
    x0 = start if start % 2 == 1 else start + 1
    while Fraction(x0) < best_hi:
        if dwell_j(x0, j) >= m + 1:
            found = True
            break
        x0 += 2
    if not found:
        fails.append(("no realizer in arc", j, m))

# --- C: uniqueness at L** ------------------------------------------
for j in (12, 14):
    Lss = 1
    while 3 ** (Lss - 1) < 2 ** (j + 1):
        Lss += 1
    groups = {}
    rep_below = False
    groups_below = {}
    for x in range(2**j + 1, 2 ** (j + 1), 2):
        # letters of the in-block run from x
        pts, cur = [x], x
        while True:
            y = 3 * cur + 1
            v = (y & -y).bit_length() - 1
            nxt = y >> v
            if 2**j <= nxt < 2 ** (j + 1):
                pts.append(nxt)
                cur = nxt
            else:
                break
        d = len(pts)
        if d >= Lss:
            w = []
            cur2 = x
            for _ in range(Lss - 1):
                y = 3 * cur2 + 1
                v = (y & -y).bit_length() - 1
                w.append(v)
                cur2 = y >> v
            groups.setdefault(tuple(w), []).append(x)
        if d >= Lss - 1 and Lss >= 3:
            w = []
            cur2 = x
            for _ in range(Lss - 2):
                y = 3 * cur2 + 1
                v = (y & -y).bit_length() - 1
                w.append(v)
                cur2 = y >> v
            groups_below.setdefault(tuple(w), []).append(x)
    for w, xs in groups.items():
        if len(xs) > 1:
            fails.append(("uniqueness breach at L**", j, Lss, w, xs[:3]))
        # congruence check (Lemma T consumption)
        E = sum(w)
        if len(xs) > 1 and any((a - xs[0]) % 2**E for a in xs[1:]):
            fails.append(("congruence breach", j, w))
    if any(len(v) > 1 for v in groups_below.values()):
        rep_below = True
    print(f"j={j}: L**={Lss}, groups at L**: {len(groups)}, "
          f"repetition below L**: {rep_below}")


# --- D: Lemma T congruence on non-trivial same-word groups ---------
def word_of(x, steps):
    w = []
    for _ in range(steps):
        y = 3 * x + 1
        v = (y & -y).bit_length() - 1
        w.append(v)
        x = y >> v
    return tuple(w)


for j in (12, 14):
    for L in (4, 5, 6):
        groups2 = {}
        for x in range(2**j + 1, 2 ** (j + 1), 2):
            if dwell_j(x, j) >= L:
                groups2.setdefault(word_of(x, L - 1), []).append(x)
        for g in groups2.values():
            if len(g) > 1:
                E2 = sum(word_of(g[0], L - 1))
                for a in g[1:]:
                    if (a - g[0]) % 2**E2:
                        fails.append(("congruence breach", j, L, g[0], a))

# --- E: the j=46 first-exceedance census witness --------------------
xw, jw = 71106568281083, 46
Lw = 1
while 3 ** (Lw - 1) < 2 ** (jw + 1):
    Lw += 1
if not (2**46 <= xw < 2**47 and dwell_j(xw, jw) >= Lw):
    fails.append(("j=46 witness fails", dwell_j(xw, jw), Lw))

print(f"checked Theorem F instances: {checked}, fails={len(fails)}")
for f in fails[:8]:
    print("WITNESS:", f)
sys.exit(1 if fails else 0)
