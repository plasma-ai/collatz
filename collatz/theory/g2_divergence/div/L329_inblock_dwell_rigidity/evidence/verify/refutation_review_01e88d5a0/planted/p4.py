#!/usr/bin/env python3
"""Evidence for L329 (in-block dwell rigidity).

What this checks
----------------
1. Letter dichotomy (a), exhaustive on full blocks j = 2..8
   (--quick) / 2..12 (full): for every odd x in B_j, the v=1 image
   (3x+1)/2 lies in B_j iff x <= b_j (else in B_{j+1}); the v=2
   condition 3x+1 >= 2^{j+2} holds iff x > b_j (and the image then
   lies in B_j, else in B_{j-1}); every v>=3 image is below 2^j.
2. Complement identity: ceil((2^{j+2}-1)/3) = b_j + 1 for
   j = 2..60 (both parities).
3. Exclusions (b), exhaustive on full blocks: after an in-block
   v=1 step the image exceeds b_j (no 11); 27x + 37 < 2^{j+6} for
   every odd x in B_j (no 222).
4. Word count W: brute enumeration vs three-state DP for m <= 12;
   the table W(0..7) = 1,2,3,4,5,7,9,12; the recurrence
   W(m) = W(m-2) + W(m-3) for m = 4..24; the bound W(m) <= 2 (4/3)^m
   as the integer inequality 3^m W(m) <= 2 4^m for m <= 40.
5. Lemma T: the parity-vector map on Z/2^N is a bijection,
   N <= 8 (--quick) / 11 (full), by direct enumeration.
6. Run-count law (c) on the four reference orbits (27, 26623,
   82411, 2^20 - 1): every internal word avoids 11 and 222; the
   v-sum E = m + #2s sits in [E_min(L), m + ceil(2m/3)]; same-word
   same-block entries agree mod 2^{E_min}; and
   R_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)}) for every j and L >= 2
   realized.
7. Exact-rational suppression certificates (d): q^2 = 2/9 < 1/4;
   q/(1-q) < 1 via 8 < 9; delta(10) < 8/100 as 140800 < 8 3^9 100
   /100 form (integer cross-multiplication); delta(15) < 1/400 by
   the squared integer comparison; delta(20) < 1/10000.
8. Hover certificates (e): 2^79 < 3^50 (exact integers); and
   W(L*(j)-1)^25 < 6^25 2^{7(j+1)} for j = 2..40 (the displayed cap
   H_j < 6 2^{(7/25)(j+1)}, raised to the 25th power).
9. L*(j) census: L*(j) = min{L : E_min(L) >= j+1} computed two ways;
   L*(12..16) = 10, 11, 11, 12, 13.
10. Dwell census FENCE DATUM (f): every odd x < 2^13 (--quick) /
    2^17 (full) as entry of its own block; per-block max dwell stays
    strictly below L*(j) (0 hover points in range), and at full
    depth the recorded values max dwell = 8, 8, 9, 10, 11 for
    j = 12..16 reproduce exactly. A fence, never evidence of a cap.

Exact integer/Fraction arithmetic in every verdict path; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.2 s (full; the cost is the 2^17
census and the exhaustive j = 12 block sweeps).
"""

import sys
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser, syr_step

REFERENCE_SEEDS = [27, 26623, 82411, 2**20 - 1]

arguments = evidence_parser(
    "Verify L329: letter dichotomy, subword exclusions, Lemma T, the "
    "run-count law on reference orbits, suppression and hover "
    "certificates, and the dwell census fence."
).parse_args()
checker = Checker()

j_blocks = 8 if arguments.quick else 12
census_bound = 2**13 if arguments.quick else 2**17
lemma_t_max = 8 if arguments.quick else 11


def b_of(j):
    return (2 ** (j + 2) - 2) // 3


# --- 1. letter dichotomy, exhaustive ------------------------------
dichotomy_ok = True
for j in range(2, j_blocks + 1):
    b_j = b_of(j)
    for x in range(2**j + 1, 2 ** (j + 1), 2):
        y1 = (3 * x + 1) // 2
        in_block_1 = 2**j <= y1 < 2 ** (j + 1)
        dichotomy_ok &= in_block_1 == (x <= b_j)
        if not in_block_1:
            dichotomy_ok &= 2 ** (j + 1) <= y1 < 2 ** (j + 2)
        cond_2 = 3 * x + 1 >= 2 ** (j + 2)
        dichotomy_ok &= cond_2 == (x > b_j)
        y2 = Fraction(3 * x + 1, 4)
        if cond_2:
            dichotomy_ok &= 2**j <= y2 < 2 ** (j + 1)
        else:
            dichotomy_ok &= 2 ** (j - 1) <= y2 < 2**j
        dichotomy_ok &= 3 * x + 1 < 2 ** (j + 3)  # v>=3 exits down
checker.check(
    f"letter dichotomy at b_j, exhaustive full blocks j = 2..{j_blocks}",
    dichotomy_ok,
)

# --- 2. complement identity ---------------------------------------
complement_ok = all(
    -(-(2 ** (j + 2) - 1) // 3) == b_of(j) + 1 for j in range(2, 61)
)
checker.check(
    "complement: ceil((2^{j+2}-1)/3) = b_j + 1, j = 2..60", complement_ok
)

# --- 3. exclusions, exhaustive ------------------------------------
exclusion_ok = True
for j in range(2, j_blocks + 1):
    b_j = b_of(j)
    for x in range(2**j + 1, 2 ** (j + 1), 2):
        y1 = (3 * x + 1) // 2
        if 2**j <= y1 < 2 ** (j + 1):
            exclusion_ok &= y1 > b_j  # no 11
        exclusion_ok &= 27 * x + 37 < 2 ** (j + 6)  # no 222
checker.check(
    f"no-11 and no-222 exclusions, exhaustive j = 2..{j_blocks}",
    exclusion_ok,
)


# --- 4. word count W ----------------------------------------------
def w_brute(m):
    return sum(
        1
        for w in product((1, 2), repeat=m)
        if "11" not in "".join(map(str, w))
        and "222" not in "".join(map(str, w))
    )


def w_table(limit):
    ends_1, ends_2, ends_22 = 1, 1, 0  # m = 1
    table = [1, 2]
    for _ in range(2, limit + 1):
        ends_1, ends_2, ends_22 = ends_2 + ends_22, ends_1, ends_2
        table.append(ends_1 + ends_2 + ends_22)
    return table


W = w_table(120)
checker.check(
    "W: DP vs brute enumeration, m <= 12",
    all(W[m] == w_brute(m) for m in range(13)),
)
checker.check("W(0..7) = 1,2,3,4,5,7,9,12", W[:8] == [1, 2, 3, 4, 5, 7, 9, 12])
checker.check(
    "W(m) = W(m-2) + W(m-3), m = 4..24",
    all(W[m] == W[m - 2] + W[m - 3] for m in range(4, 25)),
)
checker.check(
    "W(m) <= 2 (4/3)^m as 3^m W(m) <= 2 4^m, m <= 40",
    all(3**m * W[m] <= 2 * 4**m for m in range(41)),
)


# --- 5. Lemma T bijectivity ---------------------------------------
def t_step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


lemma_t_ok = True
for n_len in range(1, lemma_t_max + 1):
    vectors = set()
    for x in range(2**n_len):
        y, bits = x, []
        for _ in range(n_len):
            bits.append(y % 2)
            y = t_step(y)
        vectors.add(tuple(bits))
    lemma_t_ok &= len(vectors) == 2**n_len
checker.check(
    f"Lemma T: parity map bijective on Z/2^N, N <= {lemma_t_max}",
    lemma_t_ok,
)


# --- 6. run-count law on reference orbits -------------------------
def e_min(dwell):
    m = dwell - 1
    return m + m // 2 + 1


def l_star(j):
    dwell = 2
    while e_min(dwell) < j + 1:
        dwell += 1
    return dwell


def runs_of(seed):
    """(j, entry, dwell, word) per maximal same-block run of odds."""
    points = [seed]
    while points[-1] != 1:
        nxt, _ = syr_step(points[-1])
        points.append(nxt)
    out = []
    idx = 0
    while idx < len(points):
        j = points[idx].bit_length() - 1
        entry, dwell, word = points[idx], 1, []
        while (
            idx + 1 < len(points)
            and points[idx + 1].bit_length() - 1 == j
        ):
            v = (3 * points[idx] + 1) // points[idx + 1]
            word.append(v.bit_length() - 1)
            dwell += 1
            idx += 1
        out.append((j, entry, dwell, tuple(word)))
        idx += 1
    return out


law_ok = words_ok = pin_ok = True
for seed in REFERENCE_SEEDS:
    all_runs = runs_of(seed)
    values = set()
    for j, entry, dwell, word in all_runs:
        text = "".join(map(str, word))
        words_ok &= "11" not in text and "222" not in text
        m = dwell - 1
        twos = sum(1 for v in word if v == 2)
        e_sum = sum(word)
        words_ok &= e_sum == m + twos
        words_ok &= e_min(dwell) <= e_sum <= m + -(-2 * m // 3)
        values.add(entry)
    # same-word same-block entries agree mod 2^{E_min}
    by_class = {}
    for j, entry, dwell, word in all_runs:
        by_class.setdefault((j, word), []).append(entry)
    for (j, word), entries in by_class.items():
        modulus = 2 ** e_min(len(word) + 1)
        pin_ok &= len({e % modulus for e in entries}) == 1
    # R_j(L) law for every realized (j, L)
    for j in {r[0] for r in all_runs}:
        dwells = sorted((r[2] for r in all_runs if r[0] == j), reverse=True)
        for level in range(2, dwells[0] + 1):
            r_j_level = sum(1 for d in dwells if d >= level)
            cap = W[level - 1] * max(1, 2 ** (j + 1 - e_min(level)))
            law_ok &= r_j_level <= cap
checker.check("reference orbits: words avoid 11/222, E bracket", words_ok)
checker.check("reference orbits: same-word entries pinned mod 2^E_min", pin_ok)
checker.check("reference orbits: R_j(L) <= W(L-1) max(1, 2^{j+1-E_min})", law_ok)

# --- 7. suppression certificates ----------------------------------
q_squared = Fraction(4, 3) ** 2 * Fraction(1, 8)
checker.check("q^2 = 2/9 < 1/4", q_squared == Fraction(2, 9) < Fraction(1, 4))
checker.check("q/(1-q) < 1 via 8 < 9", 8 < 9 and q_squared < Fraction(1, 4))
# delta(10) = 2^{5/2} * 11 * (sqrt2/3)^9 = 11 * 2^7 / 3^9 exactly
checker.check("delta(10) = 1408/3^9 < 8/100", 1408 * 100 < 8 * 3**9)
# delta(15)^2 = (16 * 2^{5/2} * (sqrt2/3)^{14})^2 = 2048^2 * 32 / 3^28
checker.check(
    "delta(15) < 1/400 (squared integer form)",
    2048**2 * 32 * 400**2 < 3**28,
)
# delta(20) = 21 * 2^{12} / 3^{19} exactly
checker.check("delta(20) = 86016/3^19 < 1/10000", 86016 * 10000 < 3**19)

# --- 8. hover certificates ----------------------------------------
checker.check("2^79 < 3^50", 2**79 < 3**50)
checker.check(
    "H_j cap: W(L*(j)-1)^25 < 6^25 2^{7(j+1)}, j = 2..40",
    all(
        W[l_star(j) - 1] ** 25 < 6**25 * 2 ** (7 * (j + 1))
        for j in range(2, 41)
    ),
)

# --- 9. L*(j) census ----------------------------------------------
checker.check(
    "L*(j) two-way agreement, j = 2..40",
    all(
        l_star(j)
        == min(d for d in range(1, 3 * j + 9) if e_min(d) >= j + 1)
        for j in range(2, 41)
    ),
)
checker.check(
    "L*(12..16) = 10, 11, 11, 12, 13",
    [l_star(j) for j in range(12, 17)] == [10, 11, 11, 12, 13],
)

# --- 10. dwell census fence ---------------------------------------
max_dwell = {}
for x in range(3, census_bound, 2):
    j = x.bit_length() - 1
    dwell, y = 1, x
    while True:
        y, _ = syr_step(y)
        if y.bit_length() - 1 != j or y == 1:
            break
        dwell += 1
    max_dwell[j] = max(max_dwell.get(j, 0), dwell)
top_j = census_bound.bit_length() - 2
checker.check(
    f"census fence: max dwell < L*(j) for 2 <= j <= {top_j} (0 hovers)",
    all(max_dwell[j] < l_star(j) for j in range(2, top_j + 1)),
)
if not arguments.quick:
    checker.check(
        "census fence: max dwell(12..16) = 8, 8, 9, 10, 11",
        [max_dwell[j] for j in range(12, 17)] == [8, 8, 9, 10, 11],
    )

sys.exit(checker.finish())
