#!/usr/bin/env python3
"""Exact checks for the defect-count dependence of the integral cycle bound.

A circuit (k, h) is the shortcut parity word 1^k 0^h of T(x) = (3x+1)/2
(x odd), x/2 (x even). An r-defect word is C_0 C^(s_0) ... C_(r-1)
C^(s_(r-1)) with background C and defects C_i != C. Its rational cycle
x = rho(w)/Delta, Delta = 2^A - 3^K, is handled through the integer
numerators X = x Delta and eta = (x+1) Delta. All arithmetic is exact:
integers, Fractions, and log2 enclosures from tools.log2_enclosure.

Checks:

1. Relaxed tower words, retained below as exact words. For each word:
   - K, A, n, and A the least integer with 2^A > 3^K; the background has
     3^k > 2^(k+h), so D < 0; K classified as a convergent denominator of
     log2 3, an intermediate one, or twice a convergent denominator;
   - control: the cycle realizes the word 2-adically and closes;
   - (E) y >= 2^k at every circuit entrance, background copies included;
   - (W) |D y_i - b0| >= T^(l_i) at every defect, l_i the preceding run;
   - the Wronskian recurrence
     N_i N^(s_i) j_(i+1) = T_i T^(l_i) j_i + W(C, C_i) at every defect;
   - every rising defect has y_i < 2^(k_i+7) (runs and pure towers), and
     every run of s copies from height y_s has N^(4s) >= |D| y_s + b0
     (runs family);
   - Delta does not divide rho(w); the reduced denominator c, its bit
     length, at most 5 bits below Delta; c x is an integer cycle of
     x -> (3x+c)/2, x/2;
   - (G) K < 11 (64/25)^r (10 + 14 log2 K), with K below 1/300 of its
     right side, and K < r (1 + (2 + alpha) log2 y_max);
   - (S) at entrances: |x_t - x_t'| >= 2^l for every pair of circuit
     entrances whose parity words share l letters, by an exact close-pair
     scan over the rotation order;
   - for words marked "all": (S) at every pair of the A positions by the
     same scan, and by brute force over all pairs when A <= BRUTE_FULL;
   - for words marked "entrances": an exact pair where (S) fails, of the
     two-point form (entrance of circuit i, k_j - k_i odd steps into
     circuit j, h_i = h_j, k_j > k_i), its shared length at least the
     form's lower bound, and whether it fails with that lower bound too;
   - the printed decimals of log2 y_max and K/alpha^(2r) (runs family) or
     K/alpha^r (pure towers), truncated.
2. Controls: an r = 8 tower that passes (E), (W) and (S) at entrances
   and fails (S) at 45 distinct pairs of positions, one a named two-point
   pair; a pure tower with equal h on consecutive tower circuits failing
   the two-point inequality there; the integrality test accepts the
   trivial word (1,1).
3. Statements over the families: K < 11 r L on every word verified at all
   positions, K > 11 r L on the two entrance-level runs words; the growth
   ratios, alpha^2, the background share and log2 B at r = 8 as printed on
   the page.
4. Lemma A thresholds and the Corollary S1 threshold at Hercher's floor
   K > 72*10^9, with the monotonicity margins they use.
5. Proposition S on positive cycles of T_c(x) = (3x+c)/2 (x odd), x/2
   (x even), odd 0 < |c| < CMAX, 3 not dividing c, found from odd starts
   below XLIM: for every cycle with two circuit types and every circuit
   type taken as background, the run law (Z = D(x+c) - b0 c is a nonzero
   multiple of N^s on each nonempty run) and 2^(a(s-1)) < x_max for all c;
   for c > 0 the proof's exact height and run inequalities in their
   c-adjusted form; the census counts. Control: for c = -1 the search finds
   exactly the cycles with minima 1, 5 and 17.

Run from the repository root:

    uv run --no-sync python \
        wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/evidence/main.py

Runtime: about 40 s full, about 2 s with --quick. The quick run omits the
five entrance-level words and the statements about them, the brute-force
pass on words with A above 500, and runs check 5 with CMAX = 1000,
XLIM = 2000; its census counts are pinned separately and are not the
page's.
"""

import sys
from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser, log2_enclosure

# tower families: (r, background, defects, runs after each defect, level)
RUNS = (
    (3, (6, 1), ((6, 2), (10, 3), (7, 16)), (1, 2, 0), "all"),
    (4, (6, 1), ((4, 1), (5, 2), (8, 3), (6, 15)), (0, 1, 2, 0), "all"),
    (
        5,
        (9, 1),
        ((9, 2), (16, 3), (31, 1), (65, 2), (50, 156)),
        (1, 2, 4, 8, 0),
        "all",
    ),
    (
        6,
        (7, 1),
        ((5, 1), (10, 2), (16, 3), (29, 1), (54, 2), (101, 157)),
        (1, 1, 2, 3, 6, 0),
        "all",
    ),
    (
        7,
        (9, 1),
        ((9, 2), (16, 3), (31, 1), (65, 2), (135, 3), (279, 1), (516, 880)),
        (1, 2, 4, 8, 16, 34, 0),
        "all",
    ),
    (
        8,
        (11, 1),
        (
            (10, 2), (19, 3), (38, 1), (81, 2), (175, 3), (372, 1), (790, 2),
            (1161, 2349),
        ),
        (1, 2, 4, 9, 18, 37, 79, 0),
        "all",
    ),
    (
        9,
        (13, 1),
        (
            (14, 1), (34, 1), (79, 1), (184, 1), (423, 1), (960, 1), (2174, 1),
            (4911, 1), (10710, 17343),
        ),
        (2, 4, 9, 20, 44, 99, 222, 501, 0),
        "entrances",
    ),
    (
        10,
        (16, 1),
        (
            (13, 1), (36, 1), (89, 1), (207, 1), (478, 1), (1099, 1), (2518, 1),
            (5763, 1), (13179, 1), (24449, 44430),
        ),
        (2, 4, 8, 18, 41, 93, 212, 484, 1107, 0),
        "entrances",
    ),
)
SINGLE = (
    (3, (6, 2), ((5, 1), (8, 3), (10, 11)), (1, 0, 0), "all"),
    (4, (6, 2), ((5, 1), (8, 3), (10, 1), (12, 17)), (1, 0, 0, 0), "all"),
    (5, (3, 1), ((4, 2), (5, 1), (7, 2), (9, 1), (13, 17)), (1, 0, 0, 0, 0), "all"),
    (
        6,
        (4, 1),
        ((7, 1), (11, 2), (15, 1), (23, 2), (35, 1), (52, 78)),
        (1, 0, 0, 0, 0, 0),
        "all",
    ),
    (
        7,
        (6, 1),
        ((8, 1), (14, 2), (20, 1), (31, 2), (47, 1), (73, 2), (107, 169)),
        (1, 0, 0, 0, 0, 0, 0),
        "all",
    ),
    (
        8,
        (5, 1),
        ((6, 1), (10, 2), (14, 1), (21, 2), (31, 1), (48, 2), (74, 1), (97, 168)),
        (1, 0, 0, 0, 0, 0, 0, 0),
        "all",
    ),
)
# the short family's first r - 1 defects repeat one of three patterns
PAT_A = ((1, 1), (2, 1), (1, 2), (3, 1))
PAT_B = ((1, 1), (2, 1), (3, 1))
PAT_C = ((2, 1), (1, 1), (1, 2))
SHORT_SPECS = (
    (6, (5, 1), PAT_A, (8, 13), (1, 1, 1, 1, 1), "all"),
    (8, (9, 1), PAT_C, (89, 147), (1, 2, 2, 3, 4, 5, 6), "all"),
    (12, (9, 1), PAT_C, (281, 479), (1, 2, 2, 3, 4, 5, 6, 8, 11, 14, 19), "all"),
    (
        13,
        (10, 1),
        PAT_C,
        (520, 831),
        (1, 2, 2, 3, 4, 5, 7, 9, 12, 16, 21, 28),
        "all",
    ),
    (
        14,
        (8, 1),
        PAT_B,
        (491, 804),
        (1, 2, 2, 3, 4, 5, 7, 9, 12, 15, 20, 26, 34),
        "all",
    ),
    (
        15,
        (12, 1),
        PAT_B,
        (5194, 8247),
        (2, 3, 4, 6, 9, 13, 19, 28, 41, 60, 88, 129, 188, 275),
        "entrances",
    ),
    (
        17,
        (12, 1),
        PAT_C,
        (9364, 16413),
        (2, 3, 4, 6, 9, 13, 19, 28, 40, 59, 86, 126, 184, 269, 394, 576),
        "entrances",
    ),
    (
        18,
        (16, 1),
        PAT_C,
        (26000, 43054),
        (2, 3, 4, 6, 9, 14, 20, 30, 45, 67, 100, 149, 222, 331, 494, 737, 1099),
        "entrances",
    ),
)
SHORT = tuple(
    (r, c, tuple(pat[i % len(pat)] for i in range(r - 1)) + (last,), runs + (0,), lvl)
    for r, c, pat, last, runs, lvl in SHORT_SPECS
)
# expected values: (K, A, n, reduced denominator bits, log2 y_max, ratio),
# decimals truncated; ratio is K/alpha^(2r) for runs, K/alpha^r for single
EXPECT = {
    ("runs", 3): (41, 65, 3, 59, "18.7", "2.58"),
    ("runs", 4): (41, 65, 3, 54, "18.3", "1.02"),
    ("runs", 5): (306, 485, 15, 476, "136.7", "3.05"),
    ("runs", 6): (306, 485, 13, 476, "108.0", "1.21"),
    ("runs", 7): (1636, 2593, 65, 2583, "588.3", "2.59"),
    ("runs", 8): (4296, 6809, 150, 6799, "1680.2", "2.70"),
    ("runs", 9): (31202, 49454, 901, 49440, "11092.8", "7.83"),
    ("runs", 10): (79335, 125743, 1969, 125725, "30146.3", "7.92"),
    ("single", 3): (29, 46, 1, 41, "10.7", "7.28"),
    ("single", 4): (41, 65, 1, 59, "16.7", "6.49"),
    ("single", 5): (41, 65, 1, 59, "16.7", "4.09"),
    ("single", 6): (147, 233, 1, 226, "54.7", "9.27"),
    ("single", 7): (306, 485, 1, 476, "116.4", "12.17"),
    ("single", 8): (306, 485, 1, 476, "121.3", "7.68"),
    ("short", 6): (41, 65, 5, 59, "15.9", None),
    ("short", 8): (306, 485, 23, 476, "105.4", None),
    ("short", 12): (971, 1539, 75, 1530, "325.2", None),
    ("short", 13): (1636, 2593, 110, 2583, "537.4", None),
    ("short", 14): (1636, 2593, 140, 2583, "527.6", None),
    ("short", 15): (15601, 24727, 865, 24712, "5225.1", None),
    ("short", 17): (31202, 49454, 1818, 49435, "10950.6", None),
    ("short", 18): (79335, 125743, 3332, 125725, "27863.5", None),
}
# two-point witnesses for the entrance-level words: circuits (i, j) and
# the expected positions, common prefix, k_j - k_i, and whether the
# inequality with its own prefix bound fails: (p1, p2, l, gap, fails)
WITNESS = {
    ("runs", 9): ((1, 0), (15, 1, 41, 1, 1)),
    ("runs", 10): ((0, 1), (0, 17, 47, 3, 1)),
    ("short", 15): ((0, 3), (0, 29, 30, 1, 0)),
    ("short", 17): ((3, 0), (29, 1, 29, 1, 0)),
    ("short", 18): ((3, 0), (37, 1, 37, 1, 0)),
}
# distinct pairs of positions at which the r = 8 control fails (S)
CONTROL_FAILS = 45
# control: an r = 8 tower rejected only at non-entrance positions
CONTROL_8951 = (
    8,
    (10, 1),
    ((11, 1), (26, 1), (59, 1), (132, 1), (295, 1), (656, 1), (1456, 1), (2846, 4882)),
    (2, 4, 8, 18, 39, 86, 190, 0),
)
# control: a pure tower with h = 2 on every tower circuit
CONTROL_EQUAL_H = (
    6,
    (5, 1),
    ((5, 2), (7, 2), (9, 2), (13, 2), (18, 2), (25, 37)),
    (1, 0, 0, 0, 0, 0),
)
BRUTE_FULL = 2600
BRUTE_QUICK = 500
PREC = 64
HERCHER_FLOOR = 72 * 10**9
CMAX_FULL, XLIM_FULL = 10000, 20000
CMAX_QUICK, XLIM_QUICK = 1000, 2000
# census counts: cycles, (cycle, background) instances, nonempty runs,
# runs with s >= 2, largest r, largest K
CENSUS_FULL = (34147, 284465, 653416, 66247, 559, 1136)
CENSUS_QUICK = (1820, 10275, 15812, 1593, 104, 215)
STEP_CAP = 100000


# ------ words and their rational cycles


def circuit_list(
    c: tuple[int, int], defects: tuple, runs: tuple
) -> tuple[list[tuple[int, int]], list[bool]]:
    """Return the circuits of the word and a defect flag for each."""
    circuits, flags = [], []
    for d, s in zip(defects, runs):
        circuits.append(d)
        flags.append(True)
        circuits.extend([c] * s)
        flags.extend([False] * s)
    return circuits, flags


def cycle_numerator(circuits: list[tuple[int, int]]) -> tuple[int, int, int, int]:
    """Return (K, A, E, Delta) with y_0 = x_0 + 1 = E/Delta.

    The composite affine map of the word is y -> (3^K y + E)/2^A.
    """
    k_tot = a_tot = e = 0
    for k, h in circuits:
        e = 3**k * e + (((1 << h) - 1) << (k + a_tot))
        k_tot += k
        a_tot += k + h
    return k_tot, a_tot, e, (1 << a_tot) - 3**k_tot


def entrance_numerators(
    circuits: list[tuple[int, int]], e: int, delta: int
) -> tuple[list[int], bool]:
    """Return eta = y Delta at each circuit entrance and the 2-adic control.

    The control holds when v2(eta) = k exactly at every entrance, every
    halving is exact and the cycle closes.
    """
    eta, out, ok = e, [], True
    for k, h in circuits:
        out.append(eta)
        ok = ok and (eta & ((1 << k) - 1)) == 0 and (eta >> k) & 1 == 1
        num = 3**k * (eta >> k) + delta * ((1 << h) - 1)
        ok = ok and (num & ((1 << h) - 1)) == 0
        eta = num >> h
    return out, ok and eta == e


def parity_bits(circuits: list[tuple[int, int]]) -> bytes:
    """Return the parity word of the cycle, one byte per position."""
    return b"".join(b"\x01" * k + b"\x00" * h for k, h in circuits)


def position_numerators(bits: bytes, x0: int, delta: int, count: int) -> list[int]:
    """Return X_t = x_t Delta for t < count, or [] if a parity disagrees."""
    out, x = [], x0
    for t in range(count):
        out.append(x)
        if (x & 1) != bits[t % len(bits)]:
            return []
        x = (3 * x + delta) >> 1 if x & 1 else x >> 1
    return out


def partial(c1: tuple[int, int], c2: tuple[int, int]) -> int:
    """Return the common parity prefix of two different circuits."""
    if c1[0] != c2[0]:
        return min(c1[0], c2[0])
    return c1[0] + min(c1[1], c2[1])


# ------ exact separation scans


def rotation_order(symbols: list[int]) -> tuple[list[int], list[int]]:
    """Return (order, rank) of the rotations of a primitive cyclic sequence."""
    n = len(symbols)
    rank = list(symbols)
    order = list(range(n))
    span = 1
    while True:
        key = [rank[i] * (n + 1) + rank[(i + span) % n] for i in range(n)]
        order.sort(key=key.__getitem__)
        new = [0] * n
        cls = 0
        for t in range(1, n):
            cls += key[order[t]] != key[order[t - 1]]
            new[order[t]] = cls
        rank = new
        if cls == n - 1:
            return order, rank
        span *= 2
        if span >= 2 * n:
            raise ValueError("the sequence is not primitive")


def rotation_lcp(symbols: list[int], order: list[int], rank: list[int]) -> list[int]:
    """Return the common prefix, in symbols, of rotations adjacent in order."""
    n = len(symbols)
    doubled = symbols + symbols
    out = [0] * (n - 1)
    h = 0
    for i in range(n):
        t = rank[i]
        if t == n - 1:
            h = 0
            continue
        j = order[t + 1]
        while h < n and doubled[i + h] == doubled[j + h]:
            h += 1
        out[t] = h
        h = max(h - 1, 0)
    return out


def separation_scan(
    values: list[int], delta: int, order: list[int], adjacent: list[int]
) -> tuple[int, int]:
    """Check |values[i] - values[j]| >= Delta 2^l over every pair exactly.

    order lists the rotations in lexicographic order and adjacent[t] is the
    common prefix in bits of order[t] and order[t+1], so the common prefix
    of any two is the least adjacent value between them. A pair whose
    prefix is at most g_i = floor(log2(gap_i/Delta)), gap_i the distance
    from values[i] to its nearest other value, passes without comparison;
    every other pair is compared exactly. Returns the numbers of distinct
    pairs compared and of distinct pairs that fail.
    """
    n = len(values)
    by_value = sorted(range(n), key=values.__getitem__)
    floor_log = [0] * n
    for idx, i in enumerate(by_value):
        gaps = []
        if idx > 0:
            gaps.append(values[i] - values[by_value[idx - 1]])
        if idx < n - 1:
            gaps.append(values[by_value[idx + 1]] - values[i])
        floor_log[i] = (min(gaps) // delta).bit_length() - 1
    compared, failures = set(), set()
    for t in range(n):
        i = order[t]
        for step in (1, -1):
            cur = None
            u = t + step
            while 0 <= u < n:
                link = adjacent[u - 1] if step == 1 else adjacent[u]
                cur = link if cur is None else min(cur, link)
                if cur <= floor_log[i]:
                    break
                pair = (min(i, order[u]), max(i, order[u]))
                compared.add(pair)
                if abs(values[i] - values[order[u]]) < (delta << cur):
                    failures.add(pair)
                u += step
    return len(compared), len(failures)


def entrance_scan(
    circuits: list[tuple[int, int]], etas: list[int], delta: int
) -> tuple[int, int]:
    """Run the separation scan over the circuit entrances."""
    m = len(circuits)
    keys = sorted({(k, -h) for k, h in circuits})
    symbols = [keys.index((k, -h)) for k, h in circuits]
    order, rank = rotation_order(symbols)
    common = rotation_lcp(symbols, order, rank)
    lengths = [k + h for k, h in circuits]
    prefix = [0]
    for _ in range(2):
        for length in lengths:
            prefix.append(prefix[-1] + length)
    adjacent = []
    for t in range(m - 1):
        i, j, n_c = order[t], order[t + 1], common[t]
        bits = prefix[i + n_c] - prefix[i]
        nxt_i, nxt_j = circuits[(i + n_c) % m], circuits[(j + n_c) % m]
        adjacent.append(bits + partial(nxt_i, nxt_j))
    return separation_scan(etas, delta, order, adjacent)


def position_scan(bits: bytes, xs: list[int], delta: int) -> tuple[int, int]:
    """Run the separation scan over all positions."""
    symbols = list(bits)
    order, rank = rotation_order(symbols)
    return separation_scan(xs, delta, order, rotation_lcp(symbols, order, rank))


def brute_scan(bits: bytes, xs: list[int], delta: int) -> int:
    """Return the number of failing pairs over all pairs, compared naively."""
    n = len(bits)
    doubled = bits + bits
    failures = 0
    for i in range(n):
        for j in range(i + 1, n):
            ell = 0
            while ell < n and doubled[i + ell] == doubled[j + ell]:
                ell += 1
            failures += abs(xs[i] - xs[j]) < (delta << ell)
    return failures


def two_point(
    circuits: list[tuple[int, int]], bits: bytes, x0: int, delta: int, i: int, j: int
) -> tuple[bool, int, int, int, int, int]:
    """Evaluate the two-point pair of circuits i and j.

    Returns (form, p1, p2, l, fails, fails_bound): form holds when
    h_i = h_j, k_j > k_i and the common prefix l of the two positions is at
    least the bound b = k_i + h + min(k_(i+1), k_(j+1)); fails is 1 when
    |x_p1 - x_p2| < 2^l, and fails_bound is 1 when |x_p1 - x_p2| < 2^b,
    that is when the two-point inequality itself fails.
    """
    m = len(circuits)
    starts = [0]
    for k, h in circuits:
        starts.append(starts[-1] + k + h)
    (ki, hi), (kj, hj) = circuits[i], circuits[j]
    p1, p2 = starts[i], starts[j] + kj - ki
    n = len(bits)
    ell = 0
    while ell < n and bits[(p1 + ell) % n] == bits[(p2 + ell) % n]:
        ell += 1
    bound = ki + hi + min(circuits[(i + 1) % m][0], circuits[(j + 1) % m][0])
    form = (hi == hj) and (kj > ki) and (ell >= bound)
    xs = position_numerators(bits, x0, delta, max(p1, p2) + 1)
    diff = abs(xs[p1] - xs[p2]) if xs else None
    fails = int(diff is not None and diff < (delta << ell))
    fails_bound = int(diff is not None and diff < (delta << bound))
    return form, p1, p2, ell, fails, fails_bound


# ------ exact decimals and logarithms


ALPHA = log2_enclosure(3, PREC)


def log2_ratio(num: int, den: int) -> tuple[Fraction, Fraction]:
    """Return an exact enclosure of log2(num/den)."""
    lo_n, hi_n = log2_enclosure(num, PREC)
    lo_d, hi_d = log2_enclosure(den, PREC)
    return lo_n - hi_d, hi_n - lo_d


def truncated(lo: Fraction, hi: Fraction, digits: int) -> str | None:
    """Return the decimal truncation shared by the enclosure, or None."""
    scale = 10**digits
    a, b = (lo * scale).__floor__(), (hi * scale).__floor__()
    if a != b:
        return None
    whole, frac = divmod(a, scale)
    return f"{whole}.{frac:0{digits}d}" if digits else f"{whole}"


def bound_g(r: int, k: int) -> tuple[Fraction, Fraction]:
    """Return an enclosure of 11 (64/25)^r (10 + 14 log2 K)."""
    lo, hi = log2_enclosure(k, PREC)
    base = 11 * Fraction(64, 25) ** r
    return base * (10 + 14 * lo), base * (10 + 14 * hi)


def continued_fraction_denominators() -> tuple[set[int], set[int]]:
    """Return the convergent and intermediate denominators of log2 3."""
    lo, hi = log2_enclosure(3, 400)
    quotients = []
    while True:
        a, b = lo.__floor__(), hi.__floor__()
        if a != b or lo == a or hi == b:
            break
        quotients.append(a)
        lo, hi = 1 / (hi - a), 1 / (lo - a)
    convergents, intermediate = set(), set()
    q_prev, q = 0, 1
    for a in quotients[1:]:
        for step in range(1, a):
            intermediate.add(q_prev + step * q)
        q_prev, q = q, a * q + q_prev
        convergents.add(q)
    return convergents, intermediate


# ------ check 1: tower words


def check_word(
    checker: Checker,
    label: str,
    word: tuple,
    brute: int,
    key: tuple[str, int],
) -> dict:
    """Run every exact check of one tower word and return its record."""
    r, c, defects, runs = word[:4]
    circuits, flags = circuit_list(c, defects, runs)
    k_tot, a_tot, e, delta = cycle_numerator(circuits)
    k, h = c
    a = k + h
    big_n, big_t = 1 << a, 3**k
    d_c = big_n - big_t
    b0 = big_n - (1 << k)
    rho_c = big_t - (1 << k)
    rec = {"K": k_tot, "A": a_tot, "n": sum(runs), "Delta": delta}
    checker.check(
        f"{label}: Delta > 0 and A is the least integer with 2^A > 3^K",
        delta > 0 and (1 << (a_tot - 1)) < 3**k_tot,
    )
    checker.check(f"{label}: the background has 3^k > 2^(k+h), so D < 0", d_c < 0)
    etas, realized = entrance_numerators(circuits, e, delta)
    checker.check(f"{label}: control, the cycle realizes the word 2-adically", realized)
    checker.check(
        f"{label}: (E) at all {len(circuits)} circuit entrances",
        all(eta >= (delta << ck) for eta, (ck, _) in zip(etas, circuits)),
    )
    defect_at = [t for t, f in enumerate(flags) if f]
    w_ok = rec_ok = True
    for idx, t in enumerate(defect_at):
        ell = runs[idx - 1]
        s = runs[idx]
        eta, eta_next = etas[t], etas[defect_at[(idx + 1) % r]]
        ki, hi = circuits[t]
        n_i, t_i = 1 << (ki + hi), 3**ki
        w_ok = w_ok and abs(d_c * eta - b0 * delta) >= big_t**ell * delta
        wron = b0 * t_i - d_c * (1 << ki) - rho_c * n_i
        rec_ok = rec_ok and (
            n_i * big_n**s * (d_c * eta_next - b0 * delta)
            == big_t**s * (t_i * (d_c * eta - b0 * delta) + wron * delta)
        )
    checker.check(f"{label}: (W) at all {r} defects", w_ok)
    if key[0] != "short":
        checker.check(
            f"{label}: every rising defect has y_i < 2^(k_i+7)",
            all(etas[t] < (delta << (circuits[t][0] + 7)) for t in defect_at[:-1]),
        )
    if key[0] == "runs":
        # a run of s copies from height y_s has N^(4s) >= |D| y_s + b0, that is
        # at least a quarter of the longest run that (R) permits from y_s
        checker.check(
            f"{label}: every run is at least a quarter of the longest (R) permits",
            all(
                big_n ** (4 * runs[idx]) * delta >= -d_c * etas[t + 1] + b0 * delta
                for idx, t in enumerate(defect_at)
                if runs[idx] > 0
            ),
        )
    checker.check(f"{label}: Wronskian recurrence at all {r} defects", rec_ok)
    g = gcd(e, delta)
    den = delta // g
    rec["den_bits"] = den.bit_length()
    checker.check(
        f"{label}: Delta does not divide rho(w); reduced denominator c has"
        f" {rec['den_bits']} bits, at most 5 below Delta",
        den > 1 and delta.bit_length() - den.bit_length() <= 5,
    )
    checker.check(
        f"{label}: c x is an integer cycle of x -> (3x+c)/2, x/2",
        all(eta % g == 0 for eta in etas),
    )
    g_lo, _ = bound_g(r, k_tot)
    checker.check(
        f"{label}: (G) holds with K below 1/300 of its right side",
        300 * k_tot < g_lo,
    )
    compared, failures = entrance_scan(circuits, etas, delta)
    checker.check(
        f"{label}: (S) at entrances ({compared} close pairs compared exactly)",
        failures == 0,
    )
    bits = parity_bits(circuits)
    x0 = e - delta
    if word[4] == "all":
        xs = position_numerators(bits, x0, delta, a_tot)
        checker.check(
            f"{label}: control, parities agree at all positions", len(xs) == a_tot
        )
        compared, failures = position_scan(bits, xs, delta)
        checker.check(
            f"{label}: (S) at all {a_tot} positions ({compared} close pairs"
            " compared exactly)",
            failures == 0,
        )
        if a_tot <= brute:
            checker.check(
                f"{label}: (S) at all {a_tot * (a_tot - 1) // 2} pairs by brute force",
                brute_scan(bits, xs, delta) == 0,
            )
    elif word[4] == "entrances":
        (i, j), expect = WITNESS[key]
        form, p1, p2, ell, fails, fails_bound = two_point(
            circuits, bits, x0, delta, i, j
        )
        gap = circuits[j][0] - circuits[i][0]
        checker.check(
            f"{label}: (S) fails at positions {p1} and {p2}, prefix {ell} bits,"
            f" a two-point pair with k_j - k_i = {gap}; it also fails with the"
            f" prefix replaced by its lower bound: {bool(fails_bound)}",
            form and fails == 1 and (p1, p2, ell, gap, fails_bound) == expect,
        )
    lo, hi = None, None
    for eta in etas:
        e_lo, e_hi = log2_ratio(eta, delta)
        lo = e_lo if lo is None or e_lo > lo else lo
        hi = e_hi if hi is None or e_hi > hi else hi
    rec["log2_ymax"] = truncated(lo, hi, 1)
    checker.check(
        f"{label}: K < r (1 + (2 + alpha) log2 y_max)",
        k_tot < r * (1 + (2 + ALPHA[0]) * lo),
    )
    rec["log2_B"] = log2_ratio(1 << a_tot, delta)
    rec["log2_K"] = log2_enclosure(k_tot, PREC)
    return rec


def check_family(
    checker: Checker, family: str, words: tuple, quick: bool, records: dict
) -> None:
    """Check a family of tower words against its expected values."""
    brute = BRUTE_QUICK if quick else BRUTE_FULL
    for word in words:
        r = word[0]
        if quick and word[4] == "entrances":
            continue
        key = (family, r)
        rec = check_word(checker, f"{family} r={r}", word, brute, key)
        k_tot = rec["K"]
        power = 2 * r if family == "runs" else r
        ratio = None
        if family != "short":
            ratio = truncated(k_tot / ALPHA[1] ** power, k_tot / ALPHA[0] ** power, 2)
        got = (k_tot, rec["A"], rec["n"], rec["den_bits"], rec["log2_ymax"], ratio)
        checker.check(
            f"{family} r={r}: printed values {got}",
            got == EXPECT[key],
            f"expected {EXPECT[key]}",
        )
        records[key] = rec


# ------ check 2: controls


def check_controls(checker: Checker) -> None:
    """Run the controls that would fail if the checks were vacuous."""
    r, c, defects, runs = CONTROL_8951
    circuits, flags = circuit_list(c, defects, runs)
    k_tot, a_tot, e, delta = cycle_numerator(circuits)
    etas, realized = entrance_numerators(circuits, e, delta)
    k, h = c
    big_n, big_t = 1 << (k + h), 3**k
    d_c, b0 = big_n - big_t, big_n - (1 << k)
    defect_at = [t for t, f in enumerate(flags) if f]
    w_ok = all(
        abs(d_c * etas[t] - b0 * delta) >= big_t ** runs[idx - 1] * delta
        for idx, t in enumerate(defect_at)
    )
    e_ok = all(eta >= (delta << ck) for eta, (ck, _) in zip(etas, circuits))
    _, ent_fail = entrance_scan(circuits, etas, delta)
    bits = parity_bits(circuits)
    xs = position_numerators(bits, e - delta, delta, a_tot)
    _, all_fail = position_scan(bits, xs, delta)
    form, p1, p2, ell, fails, fails_bound = two_point(
        circuits, bits, e - delta, delta, 1, 0
    )
    checker.check(
        f"control r=8, K={k_tot}: (E), (W) and (S) at entrances pass,"
        f" (S) fails at {all_fail} pairs of positions",
        realized and e_ok and w_ok and ent_fail == 0
        and all_fail == CONTROL_FAILS and k_tot == 8951,
    )
    checker.check(
        f"control r=8, K={k_tot}: two-point pair at positions {p1} and {p2},"
        f" prefix {ell} bits, fails, also with the prefix lower bound",
        form and fails == 1 and (p1, p2, ell, fails_bound) == (12, 1, 32, 1),
    )
    r, c, defects, runs = CONTROL_EQUAL_H
    circuits, flags = circuit_list(c, defects, runs)
    k_tot, a_tot, e, delta = cycle_numerator(circuits)
    bits = parity_bits(circuits)
    form, p1, p2, ell, fails, fails_bound = two_point(
        circuits, bits, e - delta, delta, 2, 3
    )
    checker.check(
        f"control pure tower K={k_tot}, h = 2 on (7,2) and (9,2): the two-point"
        f" inequality fails at positions {p1} and {p2}, prefix {ell} bits",
        form and fails_bound == 1 and delta > 0 and (p1, p2, ell) == (13, 24, 18),
    )
    k_tot, a_tot, e, delta = cycle_numerator([(1, 1)])
    checker.check("control: the trivial word (1,1) is integral", e % delta == 0)


# ------ check 3: statements over the families


def check_statements(checker: Checker, records: dict, quick: bool) -> None:
    """Check the statements the page makes about the families."""
    convergents, intermediate = continued_fraction_denominators()
    classes = {}
    for rec in records.values():
        k_tot = rec["K"]
        if k_tot in convergents:
            classes[k_tot] = "convergent"
        elif k_tot in intermediate:
            classes[k_tot] = "intermediate"
        elif k_tot % 2 == 0 and k_tot // 2 in convergents:
            classes[k_tot] = "twice a convergent"
        else:
            classes[k_tot] = "other"
    expect_classes = {
        29: "intermediate", 41: "convergent", 147: "intermediate",
        306: "convergent", 971: "intermediate", 1636: "intermediate",
        4296: "intermediate", 15601: "convergent", 31202: "twice a convergent",
        79335: "convergent",
    }
    checker.check(
        f"every K is a convergent, intermediate, or twice a convergent"
        f" denominator of log2 3: {sorted(classes.items())}",
        all(classes[k] == expect_classes[k] for k in classes),
    )
    checker.check(
        "K < 11 r L on every word verified at all positions",
        all(
            rec["K"] < 11 * key[1] * (10 + 14 * rec["log2_K"][0])
            for key, rec in records.items()
            if key not in WITNESS
        ),
    )
    if not quick:
        checker.check(
            "K > 11 r L on the entrance-level runs words r = 9, 10",
            all(
                records[("runs", r)]["K"]
                > 11 * r * (10 + 14 * records[("runs", r)]["log2_K"][1])
                for r in (9, 10)
            ),
        )
    ratio = Fraction(4296, 41)
    checker.check(
        "fifth root of 4296/41 is 2.535...",
        Fraction(2535, 1000) ** 5 <= ratio < Fraction(2536, 1000) ** 5,
    )
    ratio = Fraction(1636, 41)
    checker.check(
        "eighth root of 1636/41 is 1.585...",
        Fraction(1585, 1000) ** 8 <= ratio < Fraction(1586, 1000) ** 8,
    )
    checker.check(
        "alpha^2 is 2.512..., 64/25 is 2.56",
        Fraction(2512, 1000) <= ALPHA[0] ** 2 and ALPHA[1] ** 2 < Fraction(2513, 1000),
    )
    k_bg = 140 * 8
    checker.check(
        "short r=14: the background carries 1120 of 1636 odd steps, 68.4...%",
        records[("short", 14)]["n"] * 8 == k_bg
        and Fraction(684, 1000) <= Fraction(k_bg, 1636) < Fraction(685, 1000),
    )
    lo, hi = records[("runs", 8)]["log2_B"]
    checker.check("runs r=8: 10 < log2 B < 11", lo > 10 and hi < 11)


# ------ check 4: Lemma A and Corollary S1 at Hercher's floor


def check_thresholds(checker: Checker) -> None:
    """Check the threshold arithmetic of Lemma A and Corollary S1."""
    k0 = HERCHER_FLOOR
    l_lo, l_hi = log2_enclosure(k0, PREC)
    big_l_lo, big_l_hi = 10 + 14 * l_lo, 10 + 14 * l_hi
    # K / L(K) increases for K >= k0 because L(k0) > 21 > 14/ln 2
    checker.check(
        "L(K0) > 21 > 14/ln 2, so K/L(K) increases beyond K0", big_l_lo > 21
    )
    q_lo, q_hi = k0 / (11 * big_l_hi), k0 / (11 * big_l_lo)
    m1 = q_lo.__floor__()
    checker.check(
        f"Lemma A, f = 11 r: every cycle with m <= {m1 + 1} circuits is excluded",
        q_hi.__floor__() == m1 and m1 == 12711054,
    )
    m2 = 3565
    checker.check(
        "Lemma A, f = 11 r^2: m <= 3566, and the bound stops there",
        m2**2 <= q_lo and (m2 + 1) ** 2 > q_hi,
    )
    m3 = 233
    checker.check(
        "Lemma A, f = 11 r^3: m <= 234, and the bound stops there",
        m3**3 <= q_lo and (m3 + 1) ** 3 > q_hi,
    )
    checker.check(
        "Lemma A, f = 11 r^(18/5): m <= 92 is covered",
        Fraction(91) ** 18 <= q_lo**5,
    )
    a_lo, a_hi = ALPHA
    m_len = 50

    def s1_bound(r: int, upper: bool) -> Fraction:
        al = a_hi if upper else a_lo
        big_l = big_l_hi if upper else big_l_lo
        lr = log2_enclosure(r, PREC)[1 if upper else 0]
        linear = m_len + (1 + 2 * al) * big_l + (1 + al) * lr
        return (1 + al) * r * r * m_len + r * linear

    # the right side increases with r, so the check at r_max covers every
    # smaller r
    r_max = 23593
    checker.check(
        f"Corollary S1, M = 50: every r <= {r_max} is excluded, r = {r_max + 1} is not",
        s1_bound(r_max, True) < k0 < s1_bound(r_max + 1, False),
    )
    # the bound grows in K by less than one per unit beyond K0
    checker.check(
        "Corollary S1: the right side grows slower than K beyond K0",
        r_max * (1 + 2 * a_hi) * 14 < k0 / 2,
    )


# ------ check 5: Proposition S on cycles of T_c


def t_cycles(c: int, xlim: int) -> list[list[int]]:
    """Return the positive cycles of T_c reached from odd starts below xlim."""
    state: dict[int, int] = {}
    cycles = []
    for start in range(1, xlim, 2):
        if start in state:
            continue
        x, steps, ok = start, 0, True
        while x not in state:
            state[x] = start
            x = (3 * x + c) >> 1 if x & 1 else x >> 1
            steps += 1
            if x <= 0 or steps > STEP_CAP:
                ok = False
                break
        if ok and state[x] == start:
            cyc = [x]
            y = (3 * x + c) >> 1 if x & 1 else x >> 1
            while y != x:
                cyc.append(y)
                y = (3 * y + c) >> 1 if y & 1 else y >> 1
            cycles.append(cyc)
    return cycles


def cycle_circuits(cyc: list[int]) -> list[tuple[int, int, int]] | None:
    """Return [(k, h, entrance)] starting at an entrance, or None."""
    n = len(cyc)
    start = next((i for i in range(n) if cyc[i] & 1 and not cyc[i - 1] & 1), None)
    if start is None:
        return None
    seq = cyc[start:] + cyc[:start]
    out, i = [], 0
    while i < n:
        ent, k, h = seq[i], 0, 0
        while i < n and seq[i] & 1:
            k, i = k + 1, i + 1
        while i < n and not seq[i] & 1:
            h, i = h + 1, i + 1
        out.append((k, h, ent))
    return out


def check_census(
    checker: Checker, cmax: int, xlim: int, expect: tuple[int, ...]
) -> None:
    """Check Proposition S's inputs and inequalities on cycles of T_c."""
    minima = sorted(min(cyc) for cyc in t_cycles(-1, xlim))
    checker.check(
        f"control: T_(-1) has the cycles with minima {minima}", minima == [1, 5, 17]
    )
    counts = dict.fromkeys(
        ("cycles", "instances", "runs", "long runs", "max r", "max K"), 0
    )
    fails = dict.fromkeys(("run law", "run separation", "heights"), 0)
    for cabs in range(1, cmax, 2):
        if cabs % 3 == 0:
            continue
        for c in (cabs, -cabs):
            for cyc in t_cycles(c, xlim):
                circ = cycle_circuits(cyc)
                if circ is None:
                    continue
                types = sorted({(k, h) for k, h, _ in circ})
                if len(types) < 2:
                    continue
                a_cyc = len(cyc)
                k_cyc = sum(x & 1 for x in cyc)
                x_max = max(cyc)
                delta = (1 << a_cyc) - 3**k_cyc
                counts["cycles"] += 1
                counts["max K"] = max(counts["max K"], k_cyc)
                fails["heights"] += c > 0 and delta <= 0
                for k, h in types:
                    census_instance(c, circ, (k, h), a_cyc, delta, x_max, counts, fails)
    checker.check(
        f"Proposition S census, odd 0 < |c| < {cmax}, starts below {xlim}: {counts}",
        tuple(counts.values()) == expect,
        f"expected {expect}",
    )
    for name, bad in fails.items():
        checker.check(f"Proposition S census: no failure of the {name}", bad == 0)


def census_instance(
    c: int,
    circ: list[tuple[int, int, int]],
    bg: tuple[int, int],
    a_cyc: int,
    delta: int,
    x_max: int,
    counts: dict,
    fails: dict,
) -> None:
    """Check one (cycle, background) instance of Proposition S."""
    k, h = bg
    a = k + h
    big_n, big_t = 1 << a, 3**k
    d_c, b0 = big_n - big_t, big_n - (1 << k)
    m = len(circ)
    j0 = next(i for i in range(m) if circ[i][:2] != bg)
    cs = circ[j0:] + circ[:j0]
    defects, runs, i = [], [], 0
    while i < m:
        defects.append(cs[i])
        i += 1
        s, ent = 0, None
        while i < m and cs[i][:2] == bg:
            ent = cs[i][2] if s == 0 else ent
            s, i = s + 1, i + 1
        runs.append((s, ent))
    r = len(defects)
    counts["instances"] += 1
    counts["max r"] = max(counts["max r"], r)
    for s, ent in runs:
        if s == 0:
            continue
        counts["runs"] += 1
        counts["long runs"] += s >= 2
        z = d_c * (ent + c) - b0 * c
        fails["run law"] += z == 0 or z % big_n**s != 0
        fails["run separation"] += not (1 << (a * (s - 1))) < x_max
    if c < 0:
        return
    # 2^(Phi+) = 3^u_p / 2^v_p and 2^(Phi-) = 2^v_m / 3^u_m over the defects
    u_p = v_p = u_m = v_m = 0
    for kd, hd, _ in defects:
        if 3**kd > 1 << (kd + hd):
            u_p, v_p = u_p + kd, v_p + kd + hd
        else:
            u_m, v_m = u_m + kd, v_m + kd + hd
    top = 1 << a_cyc
    bad = 0
    if d_c > 0:
        # y < r B bplus 2^(Phi+) at defects, y_start below it plus one,
        # and c |D y_start - b0| < c N (r B 2^(Phi+) + 1)
        scale = delta * d_c << v_p
        bound = c * r * top * b0 * 3**u_p
        for _, _, ent in defects:
            bad += not (ent + c) * scale < bound
        for s, ent in runs:
            if s == 0:
                continue
            bad += not (ent + c) * scale < bound + c * scale
            z = abs(d_c * (ent + c) - b0 * c)
            run_bound = c * big_n * (r * top * 3**u_p + (delta << v_p))
            bad += not z * (delta << v_p) < run_bound
            bad += not (1 << k) <= ent + c
    else:
        # V_i = y_start + b0/|D| < r B tau 2^(Phi-) at every run start
        gap = big_t - big_n
        bound = c * r * top * big_t << v_m
        for idx, (s, ent) in enumerate(runs):
            start = ent if s > 0 else defects[(idx + 1) % r][2]
            bad += not ((start + c) * gap + c * b0) * delta * 3**u_m < bound
            if s > 0:
                bad += not (1 << k) <= ent + c
    fails["heights"] += bad


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    checker = Checker()
    records: dict = {}
    check_family(checker, "runs", RUNS, args.quick, records)
    check_family(checker, "single", SINGLE, args.quick, records)
    check_family(checker, "short", SHORT, args.quick, records)
    check_controls(checker)
    check_statements(checker, records, args.quick)
    check_thresholds(checker)
    if args.quick:
        check_census(checker, CMAX_QUICK, XLIM_QUICK, CENSUS_QUICK)
    else:
        check_census(checker, CMAX_FULL, XLIM_FULL, CENSUS_FULL)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
