#!/usr/bin/env python3
"""Independent leg 1 for L335 (a) and (b): circle lemma and itinerary complexity.

Subject: wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index.md
(statement field), _proof.md and evidence/main.py in the same folder, as
frozen at 2026-11-11T00:28:46Z. Examined 2026-11-11 (UTC) by a fresh-context
refutation-charge reviewer. Self-contained: standard library only; imports
nothing from the subject.

Route (structurally different from the subject's forward cylinder refinement):
the m-step coding partition is built from the BACKWARD cut chain
gamma, f^{-1}(gamma), f^{-2}(gamma), ... computed by solving both affine
branches exactly, and the seam's own preimage chain is computed separately and
compared with it. For every arc of the complement of S_M the leg

  * propagates the open arc forward as an exact rational interval and checks
    that each forward image avoids gamma and the seam (so the letter is
    constant on the open arc, with no sampling);
  * checks that the cut point's own itinerary equals the open arc's itinerary
    (the right-continuity claim of (b));
  * checks that cyclically adjacent arcs carry different itineraries (the cut
    set is exactly S_M);

and then counts p_j(m) as the number of distinct length-m prefixes of the arc
itineraries (every point's M-itinerary is its arc's, and f is total, so the
realized m-itineraries are exactly these prefixes).

Checks (exit 1 on any failure):
  A. (a)(i)-(iv) exact identities for j = 2..J_A, including the circle lift
     (continuity at gamma, one forward jump of exactly 1/4 at the seam) and
     the integer facts for gamma_j at even j.
  B. |S_m| <= m + 1 and p_j(m) <= m + 1 for j = 2..J_B, m <= M.
  C. The statement's sharpness datum: p_j(m) = m + 1 for 3 <= j <= 16,
     m <= 20, and at m = L*(j) - 1 for j = 2..16; p_2(m) = 3 for 2 <= m <= M;
     the j = 2 chain point 19/3 lies in [25/4, 13/2) and has no preimage.
  D. Hand-derived instance j = 3, m = 3: cut set {8, 233/27, 31/3, 121/9}
     with itineraries 121, 122, 212, 221.

Outside the stated range the leg records (does not check) where equality
p_j(m) = m + 1 first fails, as a datum on the sharpness hedge.

Run:  python3 leg1_circle_complexity.py            (J_A = 200, J_B = 40, M = 60)
      python3 leg1_circle_complexity.py --quick    (J_A = 60,  J_B = 20, M = 30)
Runtime: about 1.5 s full, about 0.3 s quick.
"""

import sys
from fractions import Fraction as Q

QUICK = "--quick" in sys.argv[1:]
J_A = 60 if QUICK else 200
J_B = 20 if QUICK else 40
M = 30 if QUICK else 60

failures = []

print("L335 independent leg 1 (%s); subject: "
      "wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/"
      "{_index.md (statement field), _proof.md, evidence/main.py} "
      "as frozen at 2026-11-11T00:28:46Z; examined 2026-11-11 (UTC)" % ("quick" if QUICK else "full"))


def check(name, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        failures.append(name)


def gamma(j):
    return Q(2 ** (j + 2) - 1, 3)


def letter(j, y):
    # region letter; cells closed on the left: [2^j, gamma) -> 1, [gamma, 2^{j+1}) -> 2
    return 1 if y < gamma(j) else 2


def f(j, y):
    return (3 * y + 1) / (2 if y < gamma(j) else 4)


def preimages(j, y):
    """All x in B_j with f(x) = y, by solving each branch separately."""
    lo, hi, g = Q(2 ** j), Q(2 ** (j + 1)), gamma(j)
    out = []
    x1 = (2 * y - 1) / 3
    if lo <= x1 < g:
        out.append(x1)
    x2 = (4 * y - 1) / 3
    if g <= x2 < hi:
        out.append(x2)
    return out


def chain(j, start, length):
    """start, f^{-1}(start), ...: at most `length` points; stops if the chain dies."""
    pts = [start]
    while len(pts) < length:
        pre = preimages(j, pts[-1])
        if len(pre) > 1:
            raise RuntimeError(f"two preimages at j={j}: injectivity broken")
        if not pre:
            break
        pts.append(pre[0])
    return pts


def itinerary(j, x, m):
    word = []
    for _ in range(m):
        word.append(letter(j, x))
        x = f(j, x)
    return tuple(word)


def l_star(j):
    length = 1
    while (length - 1) + (length - 1) // 2 < j + 1:
        length += 1
    return length


# ---------------------------------------------------------------- A
a_ok = True
for j in range(2, J_A + 1):
    lo, hi, g = Q(2 ** j), Q(2 ** (j + 1)), gamma(j)
    # (i) images of the two half-open branches
    low_img = ((3 * lo + 1) / 2, (3 * g + 1) / 2)
    high_img = ((3 * g + 1) / 4, (3 * hi + 1) / 4)
    a_ok &= low_img == (Q(3 * 2 ** j + 1, 2), hi)
    a_ok &= high_img == (lo, Q(3 * 2 ** (j + 1) + 1, 4))
    a_ok &= lo <= low_img[0] and low_img[1] <= hi
    a_ok &= lo <= high_img[0] and high_img[1] <= hi
    # (ii) disjoint, gap [3 2^{j-1} + 1/4, 3 2^{j-1} + 1/2) of length 1/4
    a_ok &= high_img[1] < low_img[0]
    a_ok &= high_img[1] == 3 * 2 ** (j - 1) + Q(1, 4)
    a_ok &= low_img[0] == 3 * 2 ** (j - 1) + Q(1, 2)
    # (iii) circle lift F on [2^j, 2^{j+1}], F(x + 2^j) = F(x) + 2^j
    def lift(x):
        return (3 * x + 1) / 2 if x < g else (3 * x + 1) / 4 + 2 ** j
    eps = Q(1, 10 ** 6)
    left_at_g = (3 * g + 1) / 2          # limit from the left at gamma
    a_ok &= left_at_g == lift(g)         # continuous at gamma on the circle
    left_at_seam = (3 * hi + 1) / 4 + 2 ** j
    right_at_seam = lift(lo) + 2 ** j    # F(2^{j+1}) = F(2^j) + 2^j
    a_ok &= right_at_seam - left_at_seam == Q(1, 4)   # one forward jump
    a_ok &= lift(g - eps) < lift(g) < lift(g + eps)    # increasing through gamma
    # unique preimage of the seam point
    a_ok &= preimages(j, lo) == [g]
    # (iv) b_j < gamma <= b_j + 1, equality iff j even
    b = (2 ** (j + 2) - 2) // 3
    a_ok &= b < g <= b + 1
    a_ok &= (g == b + 1) == (j % 2 == 0)
    a_ok &= (g.denominator == 1) == (j % 2 == 0)
    # integer interface: for every integer x in a window around the cut,
    # x <= b_j iff x < gamma
    for x in range(b - 3, b + 5):
        a_ok &= (x <= b) == (x < g)
    if j % 2 == 0:
        G = g.numerator
        a_ok &= G % 2 == 1
        y = 3 * G + 1
        v = 0
        while y % 2 == 0:
            y //= 2
            v += 1
        a_ok &= v == j + 2 and y == 1
check(f"A. circle lemma (a)(i)-(iv) exact, j = 2..{J_A}", a_ok)

# ---------------------------------------------------------------- B, C
bound_ok = True
cut_ok = True
const_ok = True
right_ok = True
seam_ok = True
p_table = {}
s_size = {}
for j in range(2, J_B + 1):
    lo, hi, g = Q(2 ** j), Q(2 ** (j + 1)), gamma(j)
    gchain = chain(j, g, M)                  # c_0 .. c_{K-1}, K <= M
    schain = chain(j, lo, M + 1)             # seam, f^{-1}(seam), ...
    # the seam chain collapses into the gamma chain after one step
    seam_ok &= schain[1:] == gchain[: len(schain) - 1]
    for m in range(1, M + 1):
        pts = {lo} | set(gchain[:m])
        s_size[(j, m)] = len(pts)
        bound_ok &= len(pts) <= m + 1
    cuts = sorted({lo} | set(gchain[:M]))
    arcs = []
    for i, c in enumerate(cuts):
        right_end = cuts[i + 1] if i + 1 < len(cuts) else hi
        arcs.append((c, right_end))
    words = []
    for c, d in arcs:
        # constancy on the open arc (c, d): forward exact interval images
        a, e = c, d
        word = []
        for _ in range(M):
            if a < g < e:
                const_ok = False
                break
            if not (lo <= a and e <= hi):
                const_ok = False
                break
            lt = 1 if e <= g else 2
            word.append(lt)
            a, e = (3 * a + 1) / (2 if lt == 1 else 4), (3 * e + 1) / (2 if lt == 1 else 4)
        word = tuple(word)
        mid = (c + d) / 2
        right_ok &= itinerary(j, mid, M) == word
        right_ok &= itinerary(j, c, M) == word
        words.append(word)
    for i in range(len(words)):
        cut_ok &= words[i] != words[i - 1]
    for m in range(1, M + 1):
        p_table[(j, m)] = len({w[:m] for w in words})
        bound_ok &= p_table[(j, m)] <= m + 1
check(f"B1. seam chain = gamma chain shifted by one, j = 2..{J_B}", seam_ok)
check(f"B2. |S_m| <= m+1 and p_j(m) <= m+1, j = 2..{J_B}, m <= {M}", bound_ok)
check("B3. letter constant on every open arc (exact forward intervals)", const_ok)
check("B4. cut point itinerary = its right arc's itinerary", right_ok)
check("B5. adjacent arcs differ (the cut set is exactly S_M)", cut_ok)

sharp_ok = True
for j in range(3, min(16, J_B) + 1):
    for m in range(1, min(20, M) + 1):
        sharp_ok &= p_table[(j, m)] == m + 1
for j in range(2, min(16, J_B) + 1):
    sharp_ok &= p_table[(j, l_star(j) - 1)] == l_star(j) - 1 + 1
check("C1. sharpness datum: p_j(m) = m+1 on 3<=j<=16, m<=20 and at m = L*(j)-1, j = 2..16",
      sharp_ok)
two_ok = all(p_table[(2, m)] == 3 for m in range(2, M + 1)) and p_table[(2, 1)] == 2
two_ok &= preimages(2, gamma(2)) == [Q(19, 3)]
two_ok &= Q(25, 4) <= Q(19, 3) < Q(13, 2)
two_ok &= preimages(2, Q(19, 3)) == []
check(f"C2. j = 2: chain dies at 19/3 in [25/4, 13/2); p_2(m) = 3 for 2 <= m <= {M}", two_ok)

# ---------------------------------------------------------------- D
j = 3
d_cuts = sorted({Q(8)} | set(chain(3, gamma(3), 3)))
d_ok = d_cuts == [Q(8), Q(233, 27), Q(31, 3), Q(121, 9)]
d_ok &= [itinerary(3, c, 3) for c in d_cuts] == [(1, 2, 1), (1, 2, 2), (2, 1, 2), (2, 2, 1)]
check("D. hand-derived j = 3, m = 3 cut set and itineraries", d_ok)

# ---------------------------------------------------------------- datum
print("  datum: first m with p_j(m) < m+1 (none = equality through m = %d):" % M)
row = []
for j in range(2, J_B + 1):
    first = next((m for m in range(1, M + 1) if p_table[(j, m)] < m + 1), None)
    row.append(f"j={j}:{first if first else 'none'}")
for k in range(0, len(row), 8):
    print("    " + "  ".join(row[k:k + 8]))

print("FAILURES: " + ", ".join(failures) if failures else "ALL CHECKS PASS")
sys.exit(1 if failures else 0)
