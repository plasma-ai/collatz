#!/usr/bin/env python3
"""Leg A of refutation review 3 of L335: itinerary complexity (b) by
forward cylinder refinement, exact rationals.

Route. The author's evidence builds the backward cut chain
f^{-k}(gamma_j) and samples one midpoint per arc. This leg never
forms a preimage chain and never samples: it refines the coding
partition forward. A cylinder I_w (the set of real x in B_j whose
first |w| region letters are w) is carried as a half-open interval
[a, b) together with the affine map F_w = f^{|w|} on it. Extending w
by letter c intersects F_w(I_w) = [F_w(a), F_w(b)) with the letter
cell of c and pulls the result back through F_w. Every real point of
B_j lies in exactly one cylinder, so the number of nonempty
cylinders of length m IS p_j(m), with no sampling assumption.

Checks (exit 0 iff all pass):
  A0 circle lemma (a)(i)-(iv), exact, j = 2..400: branch images
     [(3 2^j+1)/2, 2^{j+1}) and [2^j, (3 2^{j+1}+1)/4) inside B_j, the
     gap [3 2^{j-1}+1/4, 3 2^{j-1}+1/2) of length 1/4, the seam
     identities at gamma_j, the low-branch seam preimage below 2^j,
     b_j < gamma_j <= b_j + 1 with equality iff j even, and for even j
     gamma_j odd with 3 gamma_j + 1 = 2^{j+2};
  A1 p_j(m) <= m + 1 for j = 2..40, m = 1..40 (claim (b));
  A2 equality p_j(m) = m + 1 for every 3 <= j <= 16, m <= 20, and at
     m = L*(j) - 1 for every j = 2..16 (the sharpness datum);
  A3 p_2(m) = 3 for m = 2..60 and the level-1 chain point 19/3 lies in
     the image gap [25/4, 13/2) (the j = 2 exception);
  A4 every cylinder left endpoint lies in the cut set S_m of (b),
     computed here from the definition f^{-k}(gamma) by solving the
     two branch equations (the partition really is cut by S_m).
Each check can fail: A1 fails on any map whose coding partition has
more than m + 1 cells, A2 on any (j, m) with a missing itinerary.

Rerun: python3 leg_a_cylinders.py   (pure standard library, under 1 s)
"""

import sys
from fractions import Fraction


def e_min(length):
    m = length - 1
    return m + m // 2


def l_star(j):
    length = 2
    while e_min(length) < j + 1:
        length += 1
    return length


def cylinders(j, m_max, cap=10_000):
    """Yield (m, list of (word, a, b, slope, offset)) for m = 1..m_max."""
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    gamma = Fraction(2 ** (j + 2) - 1, 3)
    cells = {1: (lo, gamma), 2: (gamma, hi)}
    branch = {1: (Fraction(3, 2), Fraction(1, 2)), 2: (Fraction(3, 4), Fraction(1, 4))}
    # level 0: one cylinder, the whole block, F = identity
    level = [((), lo, hi, Fraction(1), Fraction(0))]
    for m in range(1, m_max + 1):
        nxt = []
        for word, a, b, s, t in level:
            ya, yb = s * a + t, s * b + t  # F_w(I_w) = [ya, yb)
            for letter, (c0, c1) in cells.items():
                p, q = max(ya, c0), min(yb, c1)
                if p >= q:
                    continue
                na, nb = (p - t) / s, (q - t) / s  # pull back
                bs, bt = branch[letter]
                nxt.append((word + (letter,), na, nb, bs * s, bs * t + bt))
        if len(nxt) > cap:
            raise RuntimeError(f"cylinder cap exceeded at j={j}, m={m}")
        level = nxt
        yield m, level


def preimage(j, y):
    """The f-preimage of y in B_j by the branch equations, or None."""
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    gamma = Fraction(2 ** (j + 2) - 1, 3)
    found = []
    x = (2 * y - 1) / 3  # low branch (3x+1)/2 = y
    if lo <= x < gamma:
        found.append(x)
    x = (4 * y - 1) / 3  # high branch (3x+1)/4 = y
    if gamma <= x < hi:
        found.append(x)
    if len(found) > 1:
        raise RuntimeError("two preimages: injectivity fails")
    return found[0] if found else None


def cut_set(j, m):
    lo = Fraction(2**j)
    cuts = {lo}
    point = Fraction(2 ** (j + 2) - 1, 3)
    for _ in range(m):
        if point is None:
            break
        cuts.add(point)
        point = preimage(j, point)
    return cuts


ok = {name: True for name in ("A0", "A1", "A2", "A3", "A4")}
for j in range(2, 401):
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    gamma = Fraction(2 ** (j + 2) - 1, 3)
    b_j = (2 ** (j + 2) - 2) // 3
    low_img = ((3 * lo + 1) / 2, (3 * gamma + 1) / 2)
    high_img = ((3 * gamma + 1) / 4, (3 * hi + 1) / 4)
    ok["A0"] &= low_img[1] == hi and high_img[0] == lo
    ok["A0"] &= lo < low_img[0] and high_img[1] < hi and lo < gamma < hi
    ok["A0"] &= high_img[1] == 3 * Fraction(2 ** (j - 1)) + Fraction(1, 4)
    ok["A0"] &= low_img[0] == 3 * Fraction(2 ** (j - 1)) + Fraction(1, 2)
    ok["A0"] &= (2 * lo - 1) / 3 < lo and (4 * hi - 1) / 3 >= hi
    ok["A0"] &= b_j < gamma <= b_j + 1 and ((gamma == b_j + 1) == (j % 2 == 0))
    if j % 2 == 0:
        g = int(gamma)
        ok["A0"] &= g == gamma and g % 2 == 1 and 3 * g + 1 == 2 ** (j + 2)
p_table = {}
for j in range(2, 41):
    for m, level in cylinders(j, 40):
        p = len(level)
        p_table[(j, m)] = p
        ok["A1"] &= p <= m + 1
        if j <= 30 and m <= 30:
            cuts = cut_set(j, m)
            ok["A4"] &= all(a in cuts for _, a, _, _, _ in level)
        # cylinders partition B_j exactly
        spans = sorted((a, b) for _, a, b, _, _ in level)
        ok["A1"] &= spans[0][0] == 2**j and spans[-1][1] == 2 ** (j + 1)
        ok["A1"] &= all(spans[i][1] == spans[i + 1][0] for i in range(len(spans) - 1))

for j in range(3, 17):
    for m in range(1, 21):
        ok["A2"] &= p_table[(j, m)] == m + 1
for j in range(2, 17):
    m = l_star(j) - 1
    ok["A2"] &= p_table[(j, m)] == m + 1

for m, level in cylinders(2, 60):
    if m >= 2:
        ok["A3"] &= len(level) == 3
ok["A3"] &= preimage(2, Fraction(5)) == Fraction(19, 3)
ok["A3"] &= Fraction(25, 4) <= Fraction(19, 3) < Fraction(13, 2)
ok["A3"] &= preimage(2, Fraction(19, 3)) is None

# first (j, m) beyond the claimed sharpness range where equality fails
breaks = sorted((j, m) for (j, m), p in p_table.items() if j >= 3 and p != m + 1)
print("A0 circle lemma identities, j = 2..400:", ok["A0"])
print("A1 p_j(m) <= m+1, j = 2..40, m = 1..40, cylinders partition B_j:", ok["A1"])
print("A2 equality on 3<=j<=16, m<=20 and at m = L*(j)-1, j = 2..16:", ok["A2"])
print("A3 j = 2 exception, p_2(m) = 3 for m = 2..60:", ok["A3"])
print("A4 cylinder endpoints lie in S_m (j, m <= 30):", ok["A4"])
print("info: (j, m) with j >= 3 and p_j(m) < m+1 in j <= 40, m <= 40:",
      len(breaks), "first few", breaks[:6])
print("info: L*(j) - 1 for j = 2..16:", [l_star(j) - 1 for j in range(2, 17)])
all_ok = all(ok.values())
print("LEG A:", "PASS" if all_ok else "FAIL")
sys.exit(0 if all_ok else 1)
