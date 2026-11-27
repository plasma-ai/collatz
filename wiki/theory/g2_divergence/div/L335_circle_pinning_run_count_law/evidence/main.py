#!/usr/bin/env python3
"""Evidence for L335 (circle pinning + the subadditive run-count law).

What this checks
----------------
1. Circle lemma (a), exact rationals, j = 2..16 (--quick) / 2..48
   (full): branch image endpoints, disjointness with gap exactly
   [3 2^{j-1}+1/4, 3 2^{j-1}+1/2) of length 1/4, seam identities
   (3 gamma+1)/2 = 2^{j+1} and (3 gamma+1)/4 = 2^j, unique seam
   preimage ((2^{j+1}-1)/3 < 2^j), b_j < gamma_j <= b_j + 1 with
   equality iff j even; for even j: gamma_j odd integer,
   v_2(3 gamma_j + 1) = j + 2, T-successor odd point = 1.
2. Itinerary complexity (b) by forward cylinder refinement, exact
   rationals, j = 2..8, m <= 8 (--quick) / j = 2..16, m <= 20
   (full): a cylinder (the points of B_j sharing their first m
   region letters) is refined by the two letter cells, so the
   nonempty cylinders count p_j(m) itself, with no cut chain and no
   sampling; a refinement past the cylinder cap fails the run. On
   that range: p_j(m) <= m + 1 (it fails on any map whose coding
   partition has more than m + 1 cells); equality p_j(m) = m + 1 at
   every scanned (j, m) with j >= 3 and at m = L*(j) - 1, so full
   mode recomputes the claim's whole sharpness range (j = 3..16 at
   every m <= 20, and m = L*(j) - 1 for j = 2..16); every realized
   word avoids 11 and 222 with letter sum >= E_min(m+1); the j = 2
   exception (chain dies at level 1: 19/3 in [25/4, 13/2);
   p_2(m) = 3 for m >= 2).
3. Integer interface (a)(iv): on scanned blocks, every odd x with
   dwell_j(x) >= m + 1 has its first m intrinsic letters equal to
   the f-itinerary of x as a circle point (j <= 8, m <= 6).
4. The law (c) against exhaustive dwell censuses: full blocks
   j = 2..9 (--quick) / 2..12 (full), every L:
   #{odd x in B_j : dwell_j(x) >= L} <= 2^{j-E_min(L)} + L (exact
   Fractions); hover linearization (d): H_j <= L*(j), and the
   census fence 0 hovers in range (a datum, never a cap).
5. Law-comparison grid, exact integers, j = 2..60, L = 2..40: the
   new law beats W(L-1) max(1, 2^{j+1-E_min}) for every L >= 6;
   the old law wins exactly at the seven points
   (2,3),(2,4),(2,5),(3,4),(3,5),(4,5),(5,5).
6. Orbit legs: reference orbits 27, 26623, 82411, 2^20 - 1: every
   j-run's dwell equals dwell_j(entry), and R_j(L) <= the minimum
   of the two laws at every realized (j, L).
7. Suppression sharpening (e): the tail closed forms satisfy the
   exact recurrence tail(L_0) = 2^{-E_min(L_0+1)} + tail(L_0+1)
   for L_0 = 2..60 with the geometric envelope; the display values
   delta'(5) = 5/56, delta'(10) = 73/57344 < 13/10^4,
   delta'(15) = 55/7340032 < 8/10^6,
   delta'(20) = 143/1879048192 < 8/10^8; the squared comparison
   delta'(L_0)^2 < 32 (L_0+1)^2 (2/9)^{L_0-1} (= delta_it2^2) on
   L_0 = 5..20; and the census-mass bound
   <= delta'(L_0) + Q_j(L_0) 2^{-j} on scanned blocks, L_0 = 2..5.
8. Hover-kill certificates (f): L*(j) <= (2/3)(j+1) + 3 for
   j = 2..2000; the 13/12 certificate = exact partial sum
   j = 2..300 of L*(j)/(j+1)^3 plus the telescoping tail bracket
   1/301 (with (2/3)/n^2 + 3/n^3 <= 1/n^2 iff n >= 9); the
   beta = 9/10 display via 2^{-1/10} < 934/1000 (integer
   certificate 934^10 2 > 10^30) and the exact closed-form sum of
   (j+5) (934/1000)^j; the widening chain 18/25 < 9/10 < 1.

Exact integer/Fraction arithmetic in every verdict path; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~0.3 s (full; the cost is the j = 12
block census and the 300-term exact partial sum).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, syr_step

REFERENCE_SEEDS = [27, 26623, 82411, 2**20 - 1]

arguments = evidence_parser(
    "Verify L335: the circle lemma, Sturmian-linear itinerary "
    "complexity, the subadditive run-count law against exhaustive "
    "censuses and reference orbits, the law-comparison grid, and "
    "exact certificates for the suppression and hover-kill displays."
).parse_args()
checker = Checker()

circle_j_max = 16 if arguments.quick else 48
arc_j_max = 8 if arguments.quick else 16
arc_m_max = 8 if arguments.quick else 20
census_j_max = 9 if arguments.quick else 12


def b_of(j):
    return (2 ** (j + 2) - 2) // 3


def gamma_of(j):
    return Fraction(2 ** (j + 2) - 1, 3)


def e_min(length):
    m = length - 1
    return m + m // 2


def l_star(j):
    length = 2
    while e_min(length) < j + 1:
        length += 1
    return length


def w_count(m):
    # words over {1,2}, no 11, no 222 (Padovan-type recurrence, L329)
    if m == 0:
        return 1
    table = {0: 1, 1: 2, 2: 3, 3: 4}
    for k in range(4, m + 1):
        table[k] = table[k - 2] + table[k - 3]
    return table[m]


def f_apply(j, x):
    # the region-forced continuation map on B_j (exact rationals)
    if x < gamma_of(j):
        return Fraction(3 * x + 1, 2)
    return Fraction(3 * x + 1, 4)


def f_letter(j, x):
    return 1 if x < gamma_of(j) else 2


def f_preimage(j, y):
    # at most one preimage by injectivity; None if y is in the gap
    low, high = Fraction(2**j), Fraction(2 ** (j + 1))
    x1 = Fraction(2 * y - 1, 3)
    if low <= x1 < gamma_of(j):
        return x1
    x2 = Fraction(4 * y - 1, 3)
    if gamma_of(j) <= x2 < high:
        return x2
    return None


def dwell_of(j, x):
    # odd points (x included) the T-orbit of x produces in B_j
    # before first leaving it
    low, high = 2**j, 2 ** (j + 1)
    count = 0
    while low <= x < high:
        count += 1
        x, _ = syr_step(x)
    return count


# --- 1. circle lemma, exact ---------------------------------------
circle_ok = True
for j in range(2, circle_j_max + 1):
    gamma = gamma_of(j)
    low, high = Fraction(2**j), Fraction(2 ** (j + 1))
    # seam identities
    circle_ok &= (3 * gamma + 1) / 2 == high
    circle_ok &= (3 * gamma + 1) / 4 == low
    # branch image endpoints and containment in B_j
    low_img = (Fraction(3 * low + 1, 2), high)
    high_img = (low, Fraction(3 * high + 1, 4))
    circle_ok &= low < low_img[0] and high_img[1] < high
    # disjointness: gap exactly [3 2^{j-1}+1/4, 3 2^{j-1}+1/2)
    gap_left, gap_right = high_img[1], low_img[0]
    circle_ok &= gap_left == 3 * 2 ** (j - 1) + Fraction(1, 4)
    circle_ok &= gap_right == 3 * 2 ** (j - 1) + Fraction(1, 2)
    circle_ok &= gap_right - gap_left == Fraction(1, 4)
    # unique seam preimage: low-branch candidate falls below 2^j
    circle_ok &= Fraction(2 ** (j + 1) - 1, 3) < low
    circle_ok &= f_preimage(j, low) == gamma
    # dichotomy interface
    b_j = b_of(j)
    circle_ok &= b_j < gamma <= b_j + 1
    circle_ok &= (gamma == b_j + 1) == (j % 2 == 0)
    if j % 2 == 0:
        g = int(gamma)
        circle_ok &= gamma == g and g % 2 == 1
        value = 3 * g + 1
        circle_ok &= value == 2 ** (j + 2)  # v_2 = j+2, successor 1
        circle_ok &= syr_step(g) == (1, j + 2)
        circle_ok &= dwell_of(j, g) == 1
checker.check(
    f"circle lemma (a): seam/image/gap/preimage identities, j = 2..{circle_j_max}",
    circle_ok,
)


# --- 2. itinerary census by forward cylinder refinement -----------
LETTER_BRANCHES = {
    1: (Fraction(3, 2), Fraction(1, 2)),
    2: (Fraction(3, 4), Fraction(1, 4)),
}


def cylinder_census(j, m_max, cap=4096):
    """Return {m: set of realized length-m itineraries}, m <= m_max.

    A cylinder is the half-open interval of points of B_j sharing
    their first m region letters, carried with the affine map f^m on
    it. Refining forward by the two letter cells counts every realized
    itinerary exactly, with no cut chain and no sampling; a refinement
    past the cylinder cap fails the run.
    """
    low, high = Fraction(2**j), Fraction(2 ** (j + 1))
    cells = {1: (low, gamma_of(j)), 2: (gamma_of(j), high)}
    level = [((), low, high, Fraction(1), Fraction(0))]
    census = {}
    for m in range(1, m_max + 1):
        refined = []
        for word, left, right, slope, offset in level:
            image = (slope * left + offset, slope * right + offset)
            for letter, (cell_left, cell_right) in cells.items():
                cut_left = max(image[0], cell_left)
                cut_right = min(image[1], cell_right)
                if cut_left >= cut_right:
                    continue
                branch_slope, branch_offset = LETTER_BRANCHES[letter]
                refined.append((
                    word + (letter,),
                    (cut_left - offset) / slope,
                    (cut_right - offset) / slope,
                    branch_slope * slope,
                    branch_slope * offset + branch_offset,
                ))
        if len(refined) > cap:
            raise RuntimeError(f"cylinder cap exceeded at j = {j}, m = {m}")
        level = refined
        census[m] = {word for word, _, _, _, _ in level}
    return census


def word_legal(word):
    text = "".join(str(letter) for letter in word)
    return "11" not in text and "222" not in text


arc_ok = True
sharp_ok = True
legal_ok = True
for j in range(2, arc_j_max + 1):
    census = cylinder_census(j, arc_m_max)
    sharp_ok &= l_star(j) - 1 <= arc_m_max
    for m, words in census.items():
        arc_ok &= len(words) <= m + 1
        if j >= 3 or m == l_star(j) - 1:
            sharp_ok &= len(words) == m + 1
        legal_ok &= all(word_legal(word) for word in words)
        legal_ok &= all(sum(word) >= e_min(m + 1) for word in words)
checker.check(
    f"complexity (b): p_j(m) <= m+1 by forward cylinder refinement, "
    f"j = 2..{arc_j_max}, m <= {arc_m_max}",
    arc_ok,
)
checker.check(
    "sharpness datum: p_j(m) = m+1 at every scanned (j, m) with j >= 3 "
    f"and at m = L*(j)-1 for j = 2..{arc_j_max}",
    sharp_ok,
)
checker.check(
    "realized words avoid 11/222 and have letter sum >= E_min", legal_ok
)

# the j = 2 exception: the level-1 chain point 19/3 lands in the
# image gap [25/4, 13/2), so it has no preimage and the chain dies
level_one = f_preimage(2, gamma_of(2))
exception_ok = level_one == Fraction(19, 3)
exception_ok &= Fraction(25, 4) <= Fraction(19, 3) < Fraction(13, 2)
exception_ok &= f_preimage(2, Fraction(19, 3)) is None
census_two = cylinder_census(2, arc_m_max)
for m in range(2, arc_m_max + 1):
    exception_ok &= len(census_two[m]) == 3
checker.check(
    "j = 2 exception: cut chain dies at level 1 (19/3 in the gap), "
    "p_2(m) = 3 for m >= 2",
    exception_ok,
)

# --- 3. integer interface (a)(iv) ---------------------------------
interface_ok = True
for j in range(2, min(arc_j_max, 8) + 1):
    for x in range(2**j + 1, 2 ** (j + 1), 2):
        dwell = dwell_of(j, x)
        m = min(dwell - 1, 6)
        if m < 1:
            continue
        intrinsic = []
        point = x
        for _ in range(m):
            point, valuation = syr_step(point)
            intrinsic.append(valuation)
        circle_point = Fraction(x)
        itinerary = []
        for _ in range(m):
            itinerary.append(f_letter(j, circle_point))
            circle_point = f_apply(j, circle_point)
        interface_ok &= intrinsic == itinerary
checker.check(
    "integer interface (a)(iv): intrinsic letters = f-itinerary "
    "while the run continues, exhaustive j <= 8, m <= 6",
    interface_ok,
)

# --- 4. the law against exhaustive censuses -----------------------
law_ok = True
hover_ok = True
fence_ok = True
for j in range(2, census_j_max + 1):
    dwells = [
        dwell_of(j, x) for x in range(2**j + 1, 2 ** (j + 1), 2)
    ]
    top = max(dwells)
    for length in range(2, top + 2):
        count = sum(1 for d in dwells if d >= length)
        law_ok &= count <= Fraction(2**j, 2 ** e_min(length)) + length
    star = l_star(j)
    hover_count = sum(1 for d in dwells if d >= star)
    hover_ok &= hover_count <= star
    fence_ok &= hover_count == 0
checker.check(
    f"law (c) vs exhaustive dwell census, full blocks j = 2..{census_j_max}",
    law_ok,
)
checker.check("hover linearization (d): H_j <= L*(j) on census", hover_ok)
checker.check(
    "census fence: 0 hovers in scanned range (a datum, never a cap)",
    fence_ok,
)

# --- 5. law-comparison grid ---------------------------------------
seven_points = {(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5), (5, 5)}
old_wins = set()
beats_ok = True
for j in range(2, 61):
    for length in range(2, 41):
        new_law = Fraction(2**j, 2 ** e_min(length)) + length
        old_law = w_count(length - 1) * max(
            1, Fraction(2 ** (j + 1), 2 ** e_min(length))
        )
        if old_law < new_law:
            old_wins.add((j, length))
        if length >= 6:
            beats_ok &= new_law < old_law
checker.check(
    "comparison grid j = 2..60, L = 2..40: new law strictly smaller "
    "for every L >= 6",
    beats_ok,
)
checker.check(
    "old law wins exactly at the seven named small points",
    old_wins == seven_points,
)

# --- 6. orbit legs ------------------------------------------------
orbit_ok = True
for seed in REFERENCE_SEEDS:
    runs = []  # (j, entry, dwell) of each block run of the orbit
    x = seed
    while x != 1:
        j = x.bit_length() - 1
        if j >= 2:
            entry, dwell = x, 0
            while x != 1 and x.bit_length() - 1 == j:
                dwell += 1
                x, _ = syr_step(x)
            runs.append((j, entry, dwell))
        else:
            x, _ = syr_step(x)
    per_block = {}
    for j, entry, dwell in runs:
        orbit_ok &= dwell == dwell_of(j, entry)
        per_block.setdefault(j, []).append(dwell)
    for j, dwell_list in per_block.items():
        for length in range(2, max(dwell_list) + 1):
            realized = sum(1 for d in dwell_list if d >= length)
            new_law = Fraction(2**j, 2 ** e_min(length)) + length
            old_law = w_count(length - 1) * max(
                1, Fraction(2 ** (j + 1), 2 ** e_min(length))
            )
            orbit_ok &= realized <= min(new_law, old_law)
checker.check(
    "orbit legs: run dwell = dwell_j(entry) and R_j(L) <= min of the "
    "two laws on orbits 27, 26623, 82411, 2^20 - 1",
    orbit_ok,
)


# --- 7. suppression sharpening (e) --------------------------------
def tail_closed(l_0):
    if l_0 % 2 == 0:
        return Fraction(12, 7) / 8 ** (l_0 // 2)
    return Fraction(5, 7) / 8 ** ((l_0 - 1) // 2)


def delta_prime(l_0):
    return l_0 * Fraction(1, 2 ** e_min(l_0)) + tail_closed(l_0)


recurrence_ok = all(
    tail_closed(l_0)
    == Fraction(1, 2 ** e_min(l_0 + 1)) + tail_closed(l_0 + 1)
    for l_0 in range(2, 61)
)
checker.check(
    "tail closed forms satisfy the exact recurrence "
    "tail(L_0) = 2^{-E_min(L_0+1)} + tail(L_0+1), L_0 = 2..60",
    recurrence_ok,
)
displays_ok = (
    delta_prime(5) == Fraction(5, 56)
    and delta_prime(10) == Fraction(73, 57344)
    and delta_prime(10) < Fraction(13, 10**4)
    and delta_prime(15) == Fraction(55, 7340032)
    and delta_prime(15) < Fraction(8, 10**6)
    and delta_prime(20) == Fraction(143, 1879048192)
    and delta_prime(20) < Fraction(8, 10**8)
)
checker.check("delta' display values and inequalities, exact", displays_ok)
squared_ok = all(
    delta_prime(l_0) ** 2
    < 32 * (l_0 + 1) ** 2 * Fraction(2, 9) ** (l_0 - 1)
    for l_0 in range(5, 21)
)
checker.check(
    "delta'(L_0)^2 < delta_it2(L_0)^2 (exact squared comparison), "
    "L_0 = 5..20",
    squared_ok,
)

mass_ok = True
for j in range(2, census_j_max + 1):
    dwells = [
        dwell_of(j, x) for x in range(2**j + 1, 2 ** (j + 1), 2)
    ]
    star = l_star(j)
    for l_0 in range(2, min(6, star)):
        mass = Fraction(
            sum(d for d in dwells if l_0 <= d < star), 2**j
        )
        q_term = l_0**2 + sum(range(l_0 + 1, star))
        mass_ok &= mass <= delta_prime(l_0) + Fraction(q_term, 2**j)
checker.check(
    "census-mass bound (e) on scanned blocks, L_0 = 2..5", mass_ok
)

# --- 8. hover-kill certificates (f) -------------------------------
star_bound_ok = all(
    3 * l_star(j) <= 2 * (j + 1) + 9 for j in range(2, 2001)
)
checker.check(
    "L*(j) <= (2/3)(j+1) + 3 as 3 L* <= 2(j+1) + 9, j = 2..2000",
    star_bound_ok,
)
partial = sum(
    (Fraction(l_star(j), (j + 1) ** 3) for j in range(2, 301)),
    Fraction(0),
)
# tail lemma: (2/3)/n^2 + 3/n^3 <= 1/n^2 iff 3/n <= 1/3 iff n >= 9;
# sum_{n > 301} 1/n^2 < sum_{n > 301} 1/(n(n-1)) = 1/301 (telescoping)
tail_lemma_ok = all(
    (Fraction(2, 3) / n**2 + Fraction(3) / n**3 <= Fraction(1) / n**2)
    == (n >= 9)
    for n in range(2, 302)
)
checker.check(
    "13/12 certificate: exact partial sum j = 2..300 plus 1/301 tail",
    tail_lemma_ok and partial + Fraction(1, 301) <= Fraction(13, 12),
)
# beta = 9/10 display: 2^{-1/10} < 934/1000 since 2 934^10 > 10^30;
# then sum_j (j+5) r^j (r = 934/1000) has an exact closed form that
# dominates every partial sum -- the display's series is finite
r = Fraction(934, 1000)
geometric_ok = 2 * 934**10 > 10**30
closed_sum = 5 / (1 - r) + r / (1 - r) ** 2  # sum_{j>=0} (j+5) r^j
partial_sum = sum(
    ((j + 5) * r**j for j in range(0, 201)), Fraction(0)
)
linear_ok = all(l_star(j) <= j + 5 for j in range(2, 2001))
checker.check(
    "beta = 9/10 display: 2^{-1/10} < 934/1000 (integer certificate), "
    "L*(j) <= j+5, partial sums below the exact closed form",
    geometric_ok and linear_ok and partial_sum < closed_sum,
)
checker.check(
    "widening chain: 18/25 < 9/10 < 1 (exact rationals)",
    Fraction(18, 25) < Fraction(9, 10) < 1,
)

sys.exit(checker.finish())
