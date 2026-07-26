#!/usr/bin/env python3
"""Evidence for L135 (difference lattice autocorrelation).

What this checks
----------------
1. Isometry A(i), exhaustive: for every pair of distinct odd
   integers in [1, 2^B] and in [-2^B, -1] (B = 7 quick, 9 full), the
   longest common prefix of the forward parity words under T has
   length exactly v_2(x - x').
2. Isometry A(i), large fixed pairs: 300 deterministic
   (fixed-seed) pairs of distinct odd integers with |x| < 2^48,
   mixed signs, same identity.
3. Autocorrelation A(ii) on the trivial T-cycle (1, 2) and the three
   cousin cycles (-1; -5; -17): all n elements pairwise distinct
   mod 2^n; for odd pairs, v_2(y_i - y_j) equals the rotation
   agreement length A_ij of the cyclic parity word; every
   A_ij <= n - 1.
4. Run condition (the mechanism behind B(i)): for every odd z with
   |z| <= 2^B, z != -1, the T-orbit of z opens with exactly
   v_2(z + 1) odd values.
5. Part B on the -5 and -17 cycles: v_2(z_i + 1) = k_i exactly on
   cyclic words; one-class congruence -1 mod 2^k for all starts of
   runs of length >= k; pairwise v_2(z_i - z_j) >= min(k_i, k_j);
   width floor (m_k - 1)*2^k <= x_max - x_min at every k; and the
   bookkeeping identity K = sum_k m_k <= m*k* + (k_max - k*).
6. Sharpness B(iii): the -17 cycle attains the bookkeeping with
   equality (7 = 2*3 + 1); its run starts -17, -41 are both
   -1 mod 8 and 24 apart.
7. Part B(i) on orbit segments (sign-uniformity): interior maximal
   odd runs of 25 fixed-seed positive and 3 negative orbit segments
   read their lengths off v_2(z + 1) exactly.
8. Part C constant: two-sided certification 7.25 < c_3 < 7.26 for
   c_3 = 13.3*(0.46057/ln 2) - log_2 3, by atanh-series enclosures
   of ln 2 and ln 3 with explicit geometric tail bounds, and
   consistency of the derived log_2 3 enclosure with the shared
   certified enclosure from tools.
9. Door witnesses (algebraic_conjugacy): consecutive differences
   inside a 1-run have ratio exactly 3/2 and break the d_i | d_{i+1}
   forcing (7 -> 11 -> 17 and -17 -> -25 -> -37); the K = 2 cousin
   (-5, -7) has the integer interpolant c(X) = -X - 12 permitted by
   the polynomial-cycle theorem; the K = 7 odd cycle of -17 has a
   non-integer interpolant coefficient (no Z[X]-dynamics frame).
10. Mutation falsifiability: a corrupted cyclic word breaks the
    A_ij = v_2 identity; a corrupted run length breaks
    v_2(z + 1) = k; a shifted claimed window (7.24, 7.25) for c_3
    is refuted by the certified enclosure.

Exact arithmetic only (integers and Fractions; no floats anywhere).
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.1 s in both modes (full widens the exhaustive ranges
from 2^7 to 2^9 and lengthens the segment sweep).
"""

import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2
from tools.core.exactlog import log2_enclosure

# ---------------------------------------------------------------- #
# Cycle and word machinery. The shared maps are charter-domain     #
# (positive integers); the claim is sign-uniform, so the map and   #
# word helpers here are claim-local and sign-agnostic (negative    #
# cousin-cycle elements and positive integers share one calculus). #
# ---------------------------------------------------------------- #


def t_map(n):
    """The shortcut map T on any nonzero integer:
    (3n + 1)/2 for odd n, n/2 for even n."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def t_parity_word(n, k):
    """The first k parities of the T-orbit of n (n itself first)."""
    word = []
    for _ in range(k):
        word.append(n % 2)
        n = t_map(n)
    return word


def t_cycle(seed):
    """The T-cycle through the periodic point seed, in traversal
    order starting at seed."""
    cycle = [seed]
    x = t_map(seed)
    while x != seed:
        cycle.append(x)
        x = t_map(x)
    return cycle


def common_prefix_length(u, w):
    """Length of the longest common prefix of two equal-length
    sequences (len(u) if identical)."""
    for i, (a, b) in enumerate(zip(u, w)):
        if a != b:
            return i
    return len(u)


def rotation_agreement(word, i, j, bound):
    """Agreement length of the rotations of the cyclic word starting
    at positions i and j (periodic extensions compared to first
    mismatch), searched up to `bound`."""
    n = len(word)
    for t in range(bound):
        if word[(i + t) % n] != word[(j + t) % n]:
            return t
    return bound


def cyclic_runs(word):
    """Maximal 1-runs of the cyclic word as (start_position, length)
    pairs; the word must contain at least one 0."""
    n = len(word)
    runs = []
    for i in range(n):
        if word[i] == 1 and word[(i - 1) % n] == 0:
            length, j = 0, i
            while word[j % n] == 1:
                length, j = length + 1, j + 1
            runs.append((i, length))
    return runs


def opening_odd_count(z, cap):
    """Number of consecutive odd values opening the T-orbit of z
    (z itself included), counted up to cap."""
    count, x = 0, z
    while x % 2 == 1 and count <= cap:
        count += 1
        x = t_map(x)
    return count


# ---------------------------------------------------------------- #
# Exact enclosures (atanh series with explicit tail bounds).       #
# ---------------------------------------------------------------- #


def atanh_enclosure(x, terms):
    """Two-sided Fraction enclosure of atanh(x) for 0 < x < 1: the
    partial sum of x^(2j+1)/(2j+1) over j < terms is a lower bound,
    and the geometric tail bound x^(2*terms+1) / ((2*terms+1)*(1-x^2))
    caps the remainder."""
    partial = sum(
        x ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    tail = x ** (2 * terms + 1) / ((2 * terms + 1) * (1 - x * x))
    return partial, partial + tail


def ln_enclosures(terms=30):
    """Certified enclosures of ln 2 = 2*atanh(1/3) and
    ln 3 = ln 2 + 2*atanh(1/5)."""
    a3_lo, a3_hi = atanh_enclosure(Fraction(1, 3), terms)
    a5_lo, a5_hi = atanh_enclosure(Fraction(1, 5), terms)
    ln2 = (2 * a3_lo, 2 * a3_hi)
    ln3 = (ln2[0] + 2 * a5_lo, ln2[1] + 2 * a5_hi)
    return ln2, ln3


def c3_enclosure():
    """Certified enclosure of c_3 = (13.3*0.46057 - ln 3) / ln 2."""
    numerator_constant = Fraction(133, 10) * Fraction(46057, 100000)
    (ln2_lo, ln2_hi), (ln3_lo, ln3_hi) = ln_enclosures()
    lo = (numerator_constant - ln3_hi) / ln2_hi
    hi = (numerator_constant - ln3_lo) / ln2_lo
    return lo, hi


# ---------------------------------------------------------------- #
# Polynomial interpolation over Q (door witness).                  #
# ---------------------------------------------------------------- #


def interpolant_coefficients(points):
    """Coefficients (ascending) of the unique interpolant of degree
    < len(points) through the (x, y) pairs, by Lagrange expansion in
    exact Fractions."""
    coefficients = [Fraction(0)] * len(points)
    for xi, yi in points:
        basis = [Fraction(1)]
        denominator = Fraction(1)
        for xj, _yj in points:
            if xj == xi:
                continue
            # multiply basis by (X - xj)
            product = [Fraction(0)] * (len(basis) + 1)
            for k, bk in enumerate(basis):
                product[k + 1] += bk
                product[k] -= xj * bk
            basis = product
            denominator *= xi - xj
        for k, c in enumerate(basis):
            coefficients[k] += yi * c / denominator
    return coefficients


def evaluate(coefficients, x):
    """Value of the ascending-coefficient polynomial at x."""
    return sum(c * x ** k for k, c in enumerate(coefficients))


# ---------------------------------------------------------------- #
# Checks.                                                          #
# ---------------------------------------------------------------- #


def check_isometry_exhaustive(checker, bound_bits):
    depth = bound_bits + 4
    for sign in (1, -1):
        odds = [sign * x for x in range(1, 2 ** bound_bits, 2)]
        words = {x: t_parity_word(x, depth) for x in odds}
        for a in range(len(odds)):
            for b in range(a + 1, len(odds)):
                x, y = odds[a], odds[b]
                if common_prefix_length(words[x], words[y]) != v2(x - y):
                    checker.check(
                        f"isometry exhaustive: pair ({x}, {y})", False)
                    return
    checker.check(
        f"isometry A(i) exhaustive on all distinct odd pairs in "
        f"[1, 2^{bound_bits}] and [-2^{bound_bits}, -1]: common "
        "parity-prefix length = v_2(x - x')", True)


def check_isometry_large(checker):
    rng = random.Random(0)
    ok = True
    for _ in range(300):
        x = rng.randrange(-2 ** 48, 2 ** 48) | 1
        y = rng.randrange(-2 ** 48, 2 ** 48) | 1
        if x == y:
            continue
        depth = v2(x - y) + 4
        agreement = common_prefix_length(
            t_parity_word(x, depth), t_parity_word(y, depth))
        ok = ok and agreement == v2(x - y)
    checker.check(
        "isometry A(i) on 300 fixed-seed odd pairs, |x| < 2^48, "
        "mixed signs", ok)


def check_cycle_autocorrelation(checker):
    ok = True
    for seed in (1, -1, -5, -17):
        cycle = t_cycle(seed)
        n = len(cycle)
        ok = ok and len({x % 2 ** n for x in cycle}) == n
        word = [x % 2 for x in cycle]
        odd_positions = [i for i in range(n) if word[i] == 1]
        for a in range(len(odd_positions)):
            for b in range(a + 1, len(odd_positions)):
                i, j = odd_positions[a], odd_positions[b]
                agreement = rotation_agreement(word, i, j, n)
                ok = ok and agreement <= n - 1
                ok = ok and v2(cycle[i] - cycle[j]) == agreement
    checker.check(
        "autocorrelation A(ii) on the trivial and all three cousin "
        "cycles: elements distinct mod 2^n, v_2(y_i - y_j) = "
        "rotation agreement A_ij <= n - 1", ok)


def check_run_condition(checker, bound_bits):
    cap = bound_bits + 4
    ok = True
    for z in range(-2 ** bound_bits + 1, 2 ** bound_bits, 2):
        if z == -1:
            continue
        ok = ok and opening_odd_count(z, cap) == v2(z + 1)
    checker.check(
        f"run condition: every odd z with |z| <= 2^{bound_bits}, "
        "z != -1, opens its T-orbit with exactly v_2(z + 1) odd "
        "values", ok)


def part_b_data(seed):
    """(cycle, runs-as-(start_value, length), spread) for the T-cycle
    through seed."""
    cycle = t_cycle(seed)
    word = [x % 2 for x in cycle]
    runs = [(cycle[i], length) for i, length in cyclic_runs(word)]
    spread = max(cycle) - min(cycle)
    return cycle, runs, spread


def check_part_b(checker):
    ok = True
    for seed in (-5, -17):
        _cycle, runs, spread = part_b_data(seed)
        lengths = [length for _z, length in runs]
        starts = [z for z, _length in runs]
        big_k, m = sum(lengths), len(runs)
        k_max = max(lengths)
        # (i) exact valuation reading and one-class congruence
        ok = ok and all(v2(z + 1) == k for z, k in runs)
        for k in range(1, k_max + 1):
            in_class = [z for z, length in runs if length >= k]
            ok = ok and all(z % 2 ** k == 2 ** k - 1 for z in in_class)
            ok = ok and (len(in_class) - 1) * 2 ** k <= spread
        for a in range(m):
            for b in range(a + 1, m):
                pair_min = min(lengths[a], lengths[b])
                ok = ok and v2(starts[a] - starts[b]) >= pair_min
        # (ii) bookkeeping
        m_k = {k: sum(1 for length in lengths if length >= k)
               for k in range(1, k_max + 1)}
        k_star = max((k for k, count in m_k.items() if count >= 2),
                     default=0)
        ok = ok and big_k == sum(m_k.values())
        ok = ok and big_k <= m * k_star + (k_max - k_star)
    checker.check(
        "Part B on the -5 and -17 cycles: exact v_2(z + 1) = k_i, "
        "one-class congruence, width floor, pairwise separation, "
        "bookkeeping K = sum m_k <= m*k* + (k_max - k*)", ok)


def check_minus17_sharpness(checker):
    _cycle, runs, spread = part_b_data(-17)
    lengths = sorted((length for _z, length in runs), reverse=True)
    starts = {z for z, _length in runs}
    ok = lengths == [4, 3] and starts == {-17, -41}
    ok = ok and sum(lengths) == 2 * 3 + (4 - 3)  # K = m*k* + (k_max - k*)
    ok = ok and all(z % 8 == 7 for z in starts)
    ok = ok and abs(-17 - -41) == 24 and 8 <= 24 <= spread
    checker.check(
        "sharpness B(iii): the -17 cycle attains the bookkeeping "
        "with equality (7 = 2*3 + 1); starts -17, -41 in -1 mod 8, "
        "24 apart", ok)


def check_segments(checker, segment_steps):
    rng = random.Random(1)
    seeds = [rng.randrange(1, 2 ** 40) | 1 for _ in range(25)]
    seeds += [-(rng.randrange(1, 2 ** 20) | 1) for _ in range(3)]
    ok = True
    for seed in seeds:
        values = [seed]
        for _ in range(segment_steps):
            values.append(t_map(values[-1]))
        parities = [x % 2 for x in values]
        i, total = 0, len(parities)
        while i < total:
            if parities[i] == 1:
                j = i
                while j < total and parities[j] == 1:
                    j += 1
                if 0 < i and j < total and values[i] != -1:
                    ok = ok and v2(values[i] + 1) == j - i
                i = j
            else:
                i += 1
    checker.check(
        "Part B(i) on orbit segments: interior maximal odd runs of "
        "25 positive and 3 negative fixed-seed segments read their "
        "lengths off v_2(z + 1) exactly", ok)


def check_c3_enclosure(checker):
    lo, hi = c3_enclosure()
    ok = Fraction(725, 100) < lo <= hi < Fraction(726, 100)
    # consistency with the shared certified enclosure: both intervals
    # enclose log_2 3, so they must intersect
    (ln2_lo, ln2_hi), (ln3_lo, ln3_hi) = ln_enclosures()
    derived = (ln3_lo / ln2_hi, ln3_hi / ln2_lo)
    shared = log2_enclosure(3, 64)
    ok = ok and max(derived[0], shared[0]) <= min(derived[1], shared[1])
    checker.check(
        "Part C constant: certified 7.25 < c_3 < 7.26 (atanh-series "
        "enclosures, explicit tail bounds); derived log_2 3 "
        "enclosure consistent with the shared certified enclosure", ok)


def check_door_witnesses(checker):
    # (a) 3/2 difference ratio inside 1-runs breaks d_i | d_{i+1}
    ok = True
    for z in (7, -17):
        a, b, c = z, t_map(z), t_map(t_map(z))
        ok = ok and a % 2 == b % 2 == c % 2 == 1
        d1, d2 = b - a, c - b
        ok = ok and Fraction(d2, d1) == Fraction(3, 2) and d2 % d1 != 0
    # (b) the K = 2 cousin has the permitted integer interpolant
    ok = ok and all(-x - 12 == y for x, y in ((-5, -7), (-7, -5)))
    coefficients = interpolant_coefficients([(-5, -7), (-7, -5)])
    ok = ok and coefficients == [Fraction(-12), Fraction(-1)]
    # (c) the K = 7 odd cycle of -17 has no Z[X] interpolant
    cycle = t_cycle(-17)
    odds = [x for x in cycle if x % 2 == 1]
    pairs = [(odds[i], odds[(i + 1) % len(odds)])
             for i in range(len(odds))]
    coefficients = interpolant_coefficients(pairs)
    ok = ok and all(evaluate(coefficients, x) == y for x, y in pairs)
    ok = ok and any(ck.denominator > 1 for ck in coefficients)
    checker.check(
        "door witnesses: 3/2 ratio breaks divisibility forcing on "
        "7->11->17 and -17->-25->-37; K = 2 cousin interpolant "
        "-X - 12 in Z[X]; K = 7 cousin interpolant not in Z[X]", ok)


def check_mutations(checker):
    # (a) corrupting the cyclic word breaks the A_ij = v_2 identity
    cycle = t_cycle(-17)
    n = len(cycle)
    word = [x % 2 for x in cycle]
    corrupted = list(word)
    corrupted[2] ^= 1
    odd_positions = [i for i in range(n) if word[i] == 1]
    mismatch = any(
        rotation_agreement(corrupted, i, j, n)
        != v2(cycle[i] - cycle[j])
        for a, i in enumerate(odd_positions)
        for j in odd_positions[a + 1:])
    # (b) a corrupted run length breaks the valuation reading
    _cycle, runs, _spread = part_b_data(-17)
    z, k = runs[0]
    mismatch = mismatch and v2(z + 1) != k + 1
    # (c) a shifted claimed window is refuted by the enclosure
    lo, _hi = c3_enclosure()
    mismatch = mismatch and not lo < Fraction(725, 100)
    checker.check(
        "mutations: corrupted word breaks A_ij = v_2, corrupted run "
        "length breaks v_2(z + 1) = k, shifted c_3 window (7.24, "
        "7.25) refuted", mismatch)


def main():
    arguments = evidence_parser(
        'Verify L135 (difference lattice autocorrelation): the '
        'prefix isometry and cycle autocorrelation dictionary, the '
        'run-start congruence separation with exact bookkeeping and '
        'the -17 sharpness witness, the certified c_3 enclosure of '
        'the separation-route window crossing, and the '
        'algebraic-conjugacy door witnesses.').parse_args()
    bound_bits = 7 if arguments.quick else 9
    segment_steps = 200 if arguments.quick else 1000
    checker = Checker()
    check_isometry_exhaustive(checker, bound_bits)
    check_isometry_large(checker)
    check_cycle_autocorrelation(checker)
    check_run_condition(checker, bound_bits)
    check_part_b(checker)
    check_minus17_sharpness(checker)
    check_segments(checker, segment_steps)
    check_c3_enclosure(checker)
    check_door_witnesses(checker)
    check_mutations(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
