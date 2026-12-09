"""Exact finite checks for the growth-ceiling research page; --quick shortens.

Run from the repository root with uv run --no-sync python and this path.
Uses exact integers, fractions, numpy integer arrays and tools.Checker;
writes no files. The default run takes under a minute and --quick a few
seconds. It checks:

1. the canonical density-one word w_lin = 1 0 11 0 111 0 ...: its 2-adic
   seed reproduces w_lin, equals -(1 + T_q(4/3))/2 with q = 2/3, and is
   not a positive integer below 2^2048 (2^512 with --quick);
2. the Tschakaloff pair of L774's shape for T_q at Y = 4/3: exact order
   2n + 1, remainder valuation n(3n+1)/2 + 2(2n+1), and the Liouville
   margin, largest at n = 17 and negative for 35 <= n <= 60 (n <= 40
   with --quick);
3. the window identity behind the real shadow on sample orbits;
4. the window-density survey: for every start x_0 with 2^(b-1) <= x_0 < 2^b,
   4 <= b <= 20 (4 <= b <= 14 with --quick), the largest O_t/t over
   t >= A log_2(x_0 + 1), with witness rows pinned;
5. the least starts of sparse words: each pinned start follows its word
   and has its bit length; the search of sparse_starts.py on the rows that
   take seconds (s <= 4 with --quick), with the count of small starts,
   the chains among them and the closure of each list under
   n -> (2n - 1)/3; the search against a run through all starts at
   clocks 5 to 10 (5 to 8 with --quick); and three starts with one even
   letter at the clocks 85, 2858 and 643921, with their bit lengths and
   the constant that the last one forces in Hypothesis 2.2;
6. for the page on the class of n + 1 modulo 3: the step identity of
   the weights 4^(-E_j(n)) / (n + 1)^2 term by term, the convergence of
   every start up to 2^16 and the entrance of the starts 1 to 15 into
   {1, 2}, the constants of the proofs, and enclosures over all positive
   integers of the masses S_j and the shares c_j for j <= 12 (j <= 8
   with --quick); the almost invariant weights of its Proposition 5 at
   three end points, in exact fractions, with their defect and their
   share; and 200 rounds of the proof of its Proposition 6 for three
   choices of the block length and of the odd modulus;
7. for the page on the assignment of marks to binary digits: its step 1
   on every n < 2^11 at three clocks (n < 2^9 with --quick), the count
   of its step 5 on the integers (x + 1) 2^t - 1, the two maps of its
   step 4, and the two integers on which the statement (P) fails, with
   their marks, their neighbourhoods and a largest assignment.
The pages' mathematical statements rest on their arguments; these checks
cover only the finite facts they quote.
"""

from __future__ import annotations

import itertools
import math
from fractions import Fraction

import numpy as np
import sparse_starts
from flint import arb, ctx

from tools import Checker, evidence_parser

Q = Fraction(2, 3)
U = Fraction(4, 3)

# (T, p, bits of the start 2^p u - 1 with u = -3^(-p) mod 2^(T-p)): one even letter, at the position p
ONE_EVEN_ROWS = ((85, 56, 72), (2858, 1270, 2836), (643921, 500108, 643878))

# Proposition 5 of the class page: (L, u, eps) with the end point z = 2 * 3^L * u - 1, and (D, least start)
ALMOST_INVARIANT = (
    (6, 1, Fraction(1, 100)),
    (8, 5, Fraction(1, 100)),
    (10, 1, Fraction(1, 1000)),
)
ALMOST_INVARIANT_ROWS = ((8, 127), (9, 2559), (18, 1819))
# Proposition 6 of the class page: (k, q), the block length and the odd modulus of the cells
REARRANGEMENTS = ((1, 1), (3, 3), (8, 7))

# the integer of 60 bits on which (P) fails, its clock, and its marks (height, row, column, neighbourhood)
MARK_START = 762345303179641433
MARK_CLOCK = 53
MARK_ROWS = (
    *(
        (height, 0, 30 - height, (2, 3, *range(7, 31 - height)))
        for height in range(17, 24)
    ),
    (24, 6, 8, (8,)),
    (25, 9, 13, (11, 13)),
    (26, 9, 11, (11,)),
)
# the integer of 601 bits on which two rows fail, and its clock
TWO_ROW_START = int(
    '186032a3398aba3de0d4c8f947f7c73d000262919363e2dfdb34e809e7c2c340'
    'f5ae305be11b429c3a7c409f755d486046b5cfbc68dc62f09ab4cedfe8c00228'
    'c0a5455555555555555553b',
    16,
)
TWO_ROW_CLOCK = 532


# (T, s, bits of the least start, its even positions, starts at most 64 * 2^T / C(T, s), chains among them)
SPARSE_ROWS = (
    (100, 10, 56, (10, 21, 32, 46, 52, 56, 63, 79, 84, 86), 42, 29),
    (150, 10, 100, (9, 11, 13, 17, 31, 36, 42, 76, 95, 143), 74, 50),
    (200, 10, 144, (6, 17, 46, 51, 66, 82, 99, 110, 129, 184), 79, 56),
    (500, 1, 490, (133,), 46, 30),
    (500, 2, 485, (90, 223), 46, 31),
    (500, 3, 476, (238, 285, 433), 50, 28),
    (500, 4, 471, (30, 161, 190, 432), 61, 44),
    (500, 5, 463, (50, 279, 341, 419, 437), 57, 31),
    (500, 6, 458, (100, 207, 338, 366, 429, 435), 52, 35),
    (500, 7, 451, (38, 43, 83, 182, 357, 449, 470), 68, 44),
    (500, 8, 445, (17, 52, 122, 183, 223, 254, 302, 461), 69, 41),
    (550, 1, 540, (256,), 73, 41),
    (550, 2, 534, (128, 327), 55, 38),
    (550, 3, 523, (106, 408, 482), 69, 39),
    (550, 4, 519, (8, 116, 476, 494), 71, 45),
    (550, 5, 508, (239, 285, 359, 432, 548), 78, 54),
    (600, 6, 556, (8, 40, 192, 194, 196, 381), 46, 34),
    (700, 7, 647, (135, 149, 218, 450, 558, 596, 635), 56, 38),
    (1000, 1, 989, (805,), 65, 44),
    (1000, 2, 981, (37, 505), 69, 42),
    (1000, 3, 974, (60, 377, 728), 74, 55),
    (1000, 4, 966, (150, 330, 351, 601), 51, 42),
    (1000, 5, 961, (20, 374, 513, 828, 920), 54, 37),
    (1000, 6, 950, (44, 243, 514, 624, 733, 886), 83, 53),
    (1000, 7, 943, (155, 249, 305, 421, 562, 694, 952), 49, 35),
)
# least count, largest count, sum of the counts and sum of the chains over the rows
SPARSE_TOTALS = (42, 83, 1537, 1016)
# the rows that the default run recomputes by the search
SPARSE_SEARCHED = {
    (100, 10), (500, 1), (500, 2), (500, 3), (500, 4), (500, 5), (500, 6), (550, 1), (550, 2), (550, 3),
    (550, 4), (550, 5), (600, 6), (1000, 1), (1000, 2), (1000, 3), (1000, 4), (1000, 5),
}  # fmt: skip


def wlin(length: int) -> list[int]:
    """Return the first ``length`` letters of 1 0 11 0 111 0 ...."""
    word: list[int] = []
    run = 1
    while len(word) < length:
        word += [1] * run + [0]
        run += 1
    return word[:length]


def seed_residue(word: list[int], bits: int) -> int:
    """Return -sum_(t<bits) w_t 2^t 3^(-O_(t+1)) modulo 2^bits."""
    modulus = 1 << bits
    total = 0
    ones = 0
    for t in range(bits):
        if word[t]:
            ones += 1
            total += pow(2, t, modulus) * pow(3, -ones, modulus)
    return (-total) % modulus


def follows(x: int, word: list[int]) -> bool:
    """Return whether the shortcut orbit of the 2-adic residue x follows word."""
    for letter in word:
        if x & 1 != letter:
            return False
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
    return True


def v2(value: Fraction) -> int:
    """Return the 2-adic valuation of a nonzero rational."""
    num, den = value.numerator, value.denominator
    out = 0
    while num % 2 == 0:
        num //= 2
        out += 1
    while den % 2 == 0:
        den //= 2
        out -= 1
    return out


def tschakaloff_pair(
    n: int, powers: dict[int, Fraction]
) -> tuple[list[Fraction], list[Fraction]]:
    """Return the coefficient lists of L774's Q_n and P_n for T_q, q = 2/3."""

    def qpow(e: int) -> Fraction:
        if e not in powers:
            powers[e] = Q**e
        return powers[e]

    gauss = [Fraction(1)]
    for k in range(1, n + 1):
        gauss.append(gauss[-1] * (1 - qpow(n - k + 1)) / (1 - qpow(k)))
    q_coeffs = [(-1) ** k * gauss[k] * qpow(k * n) for k in range(n + 1)]
    p_coeffs = [
        sum(q_coeffs[k] * qpow((ell - k) * (ell - k - 1) // 2) for k in range(ell + 1))
        for ell in range(n + 1)
    ]
    return q_coeffs, p_coeffs


def window_survey(
    bits: int, ratios: tuple[float, ...]
) -> dict[float, tuple[int, int, int]]:
    """Return, per A, the best (O, t, x_0) with t >= A log_2(x_0+1) over 2^(b-1) <= x_0 < 2^b."""
    lo, hi = 1 << (bits - 1), 1 << bits
    x0 = np.arange(lo, hi, dtype=np.uint64)
    log_size = np.log2(x0.astype(np.float64) + 1.0)
    t_min = {a: np.ceil(a * log_size).astype(np.int64) for a in ratios}
    horizon = math.ceil(max(ratios) * bits) + 600
    x = x0.copy()
    odd = np.zeros(x.size, dtype=np.int64)
    best = dict.fromkeys(ratios, (0, 1, 0))
    for t in range(1, horizon + 1):
        mask = (x & np.uint64(1)).astype(bool)
        if int(x.max()) >= 1 << 62:
            raise OverflowError('orbit value too large for uint64')
        odd += mask
        x = np.where(
            mask, (np.uint64(3) * x + np.uint64(1)) >> np.uint64(1), x >> np.uint64(1)
        )
        for a in ratios:
            eligible = t >= t_min[a]
            if not eligible.any():
                continue
            cand = np.where(eligible, odd, -1)
            i = int(np.argmax(cand))
            o_best, t_best, _ = best[a]
            if cand[i] >= 0 and cand[i] * t_best > o_best * t:
                best[a] = (int(cand[i]), t, int(x0[i]))
    if not bool(np.all(x <= np.uint64(2))):
        raise RuntimeError(
            'some orbit had not reached the cycle 1 <-> 2 by the horizon'
        )
    return best


def class_start(clock: int, positions: tuple[int, ...]) -> int:
    """Return the least start whose first clock letters are even exactly at the positions."""
    modulus = 1 << clock
    ratio = 2 * pow(3, -1, modulus) % modulus
    total = sum(pow(ratio, p - j, modulus) << j for j, p in enumerate(positions))
    return (-1 - total) % modulus


def _log2_arb(val: arb) -> arb:
    """Return certified ball log2(val) at current flint ctx precision."""
    return val.log() / arb(2).log()


def check_sparse(checks: Checker, quick: bool) -> None:
    """Check the table of least starts of sparse words and the chains among small starts."""
    ctx.prec = 256
    good = True
    excess_balls: list[arb] = []
    needed_balls: list[arb] = []
    for clock, count, bits, positions, _, _ in SPARSE_ROWS:
        start = class_start(clock, positions)
        good = good and len(positions) == count and start.bit_length() == bits
        good = good and sparse_starts.replay(start, clock) == list(positions)
        ratio = arb(count) / clock
        entropy = -ratio * _log2_arb(ratio) - (1 - ratio) * _log2_arb(1 - ratio)
        log2_start = _log2_arb(arb(start))
        excess_balls.append(
            log2_start - clock + _log2_arb(arb(math.comb(clock, count)))
        )
        raw_needed = ((1 - entropy) * clock - log2_start) / _log2_arb(arb(clock))
        needed_balls.append(raw_needed if bool(raw_needed > 0) else arb(0))
    checks.check(
        f'each of the {len(SPARSE_ROWS)} pinned rows: the start of the pinned word has the'
        ' pinned bit length, and its first T letters are even exactly at the pinned positions',
        good,
    )
    min_excess = min(excess_balls, key=lambda b: float(b.mid()))
    max_excess = max(excess_balls, key=lambda b: float(b.mid()))
    max_needed = max(needed_balls, key=lambda b: float(b.mid()))
    min_ex_ok = all(bool(min_excess <= b) or min_excess is b for b in excess_balls)
    max_ex_ok = all(bool(b <= max_excess) or b is max_excess for b in excess_balls)
    max_nd_ok = all(bool(b <= max_needed) or b is max_needed for b in needed_balls)
    checks.check(
        f'the pinned starts lie between {float(min_excess.mid()):+.2f} and'
        f' {float(max_excess.mid()):+.2f} bits of 2^T / C(T, s); Hypothesis 2.2 needs at most'
        f' C = {float(max_needed.mid()):.3f} on them',
        min_ex_ok
        and max_ex_ok
        and max_nd_ok
        and bool(arb('-4.06') < min_excess)
        and bool(min_excess < arb('-4.04'))
        and bool(arb('3.25') < max_excess)
        and bool(max_excess < arb('3.27'))
        and bool(arb('0.169') < max_needed)
        and bool(max_needed < arb('0.171')),
    )
    counts = [row[4] for row in SPARSE_ROWS]
    chains = [row[5] for row in SPARSE_ROWS]
    mean_q = Fraction(sum(counts), len(counts))
    variance_q = sum((count - mean_q) ** 2 for count in counts) / (len(counts) - 1)
    checks.check(
        f'the starts at most 64 * 2^T / C(T, s) number between {min(counts)} and {max(counts)},'
        f' mean {float(mean_q):.1f}, variance {float(variance_q):.0f}; {sum(chains)} of the'
        f' {sum(counts)} begin a chain',
        (min(counts), max(counts), sum(counts), sum(chains)) == SPARSE_TOTALS
        and 146 < variance_q < 148,
    )
    for row in SPARSE_ROWS:
        clock, count, bits, positions, expected, begin = row
        cheap = count <= 4 if quick else (clock, count) in SPARSE_SEARCHED
        if not cheap:
            continue
        found, _, _ = sparse_starts.search(clock, count, 6, count // 2, 1)
        starts = dict(found)
        least, where = found[0]
        closed = all(
            ((2 * start - 1) // 3 in starts) == (clock - 1 not in where)
            for start, where in found
            if start % 3 == 2
        )
        bottoms = sum(
            1 for start, where in found if start % 3 != 2 or clock - 1 in where
        )
        checks.check(
            f'T = {clock}, s = {count}: the search finds the least start of {bits} bits at'
            f' {list(positions)}, {len(found)} starts at most 64 * 2^T / C(T, s), and'
            f' {bottoms} chains; the list is closed under n -> (2n - 1)/3',
            least == class_start(clock, positions)
            and tuple(where) == positions
            and (len(found), bottoms) == (expected, begin)
            and closed,
        )
    good = True
    for clock in range(5, 9 if quick else 11):
        table: dict[int, list[int]] = {}
        for start in range(1, 1 << clock):
            table.setdefault(len(sparse_starts.replay(start, clock)), []).append(start)
        for count in range(1, clock):
            found, bound, _ = sparse_starts.search(clock, count, 6, count // 2, 1)
            brute = [start for start in table.get(count, []) if start <= bound]
            good = good and [start for start, _ in found] == brute
    checks.check(
        'for every clock from 5 to 10 (8 with --quick) and every number of even letters,'
        ' the search returns the list that a run through all starts gives',
        good,
    )


def even_counts(start: int, clock: int) -> list[int]:
    """Return E_0(start), ..., E_clock(start), the numbers of even terms before each step."""
    counts = [0]
    for _ in range(clock):
        counts.append(counts[-1] + (start % 2 == 0))
        start = start // 2 if start % 2 == 0 else (3 * start + 1) // 2
    return counts


def class_masses(
    depth: int,
) -> tuple[list[int], list[int], list[int], list[int], list[Fraction]]:
    """Enclose S_j and its part on 3 | n + 1 for j <= depth, as integers over 2^200 4^depth.

    The first depth parities of n depend on n modulo 2^depth alone, so the
    sums run over the classes of n modulo 3 * 2^depth: 48 terms of each
    class exactly, and the rest between two integrals. The last list is
    4^depth M_j, the largest single weight, which the least member of a
    class carries.
    """
    scale = 1 << 200
    modulus = 3 << depth
    low, high = ([0] * (depth + 1), [0] * (depth + 1))
    marked_low, marked_high = ([0] * (depth + 1), [0] * (depth + 1))
    largest = [Fraction(0)] * (depth + 1)
    for residue in range(modulus):
        first = residue + 1 if residue else modulus + 1
        below = above = 0
        for k in range(48):
            term = scale // (first + k * modulus) ** 2
            below += term
            above += term + 1
        below += scale // (modulus * (first + 48 * modulus))
        above += scale // (modulus * (first + 47 * modulus)) + 1
        marked = first % 3 == 0
        for j, evens in enumerate(even_counts(residue, depth)):
            weight = 4 ** (depth - evens)
            low[j] += weight * below
            high[j] += weight * above
            largest[j] = max(largest[j], Fraction(weight, first**2))
            if marked:
                marked_low[j] += weight * below
                marked_high[j] += weight * above
    return (low, high, marked_low, marked_high, largest)


def share_gap(y: int) -> Fraction:
    """Return g(y) = (4y - 1) / (16 (2y - 1)^2), the excess over 1/16 of the even parent's factor."""
    return Fraction(4 * y - 1, 16 * (2 * y - 1) ** 2)


def check_class_criteria(checks: Checker, depth: int) -> None:
    """Check the finite facts of the page on the class of n + 1 modulo 3."""
    # the step identity, term by term: w_j(n) = 4^(-E_j(n)) / (n + 1)^2 and m = T(n)
    good = True
    for start in range(1, 1201):
        image = start // 2 if start % 2 == 0 else (3 * start + 1) // 2
        counts, after = (even_counts(start, 13), even_counts(image, 12))
        for j in range(12):
            ratio = (
                Fraction(4 ** after[j], 4 ** counts[j + 1])
                * Fraction(image + 1, start + 1) ** 2
            )
            if start % 2 == 0:
                good = (
                    good
                    and ratio
                    == Fraction(1, 4) * Fraction(image + 1, 2 * image + 1) ** 2
                )
                good = good and Fraction(1, 16) < ratio <= Fraction(1, 9)
            else:
                good = good and ratio == Fraction(9, 4) and (image + 1) % 3 == 0
    odd_parents = all(
        ((image + 1) % 3 == 0)
        == ((2 * image - 1) % 3 == 0 and (2 * image - 1) // 3 % 2 == 1)
        for image in range(1, 3001)
    )
    checks.check(
        'for n <= 1200 and j < 12: w_(j+1)(n) / w_j(T(n)) is ((m+1)/(2m+1))^2 / 4, in (1/16, 1/9],'
        ' at even n and 9/4 at odd n; m <= 3000 has an odd parent exactly when 3 | m + 1',
        good and odd_parents,
    )

    # small starts: entrance into {1, 2}, and the even steps after it
    limit = 1 << 16
    entrance = [0] * (limit + 1)
    for start in range(3, limit + 1):
        value, steps = (start, 0)
        while value >= start:
            value = value // 2 if value % 2 == 0 else (3 * value + 1) // 2
            steps += 1
        entrance[start] = steps + entrance[value]
    print(f'  the starts up to 2^16 enter {{1, 2}} after at most {max(entrance)} steps')
    checks.check(
        'every start up to 2^16 reaches 1; starts 1 to 15 enter {1, 2} after'
        ' 0 0 4 1 3 5 10 2 12 4 9 6 6 11 11 steps, and 2 E_j(m) >= j - 13 for j <= 400',
        entrance[1:16] == [0, 0, 4, 1, 3, 5, 10, 2, 12, 4, 9, 6, 6, 11, 11]
        and all(
            2 * e >= j - 13
            for m in range(1, 16)
            for j, e in enumerate(even_counts(m, 400))
        ),
    )

    # the constants of Proposition 2 and its corollary
    ctx.prec = 256
    ln2_arb = arb(2).log()
    ln4_arb = arb(4).log()
    slope_arb = (arb(4) / 9) * (1 + arb(7) / (144 * ln2_arb))
    checks.check(
        'Proposition 2: (y/(2y-1))^2 / 4 - 1/16 = (4y-1)/(16 (2y-1)^2), which decreases and is at most'
        ' 1/(8y), for 2 <= y <= 3000; its value at 2 is 7/144; delta_15 = 67/39204 and delta_N <='
        ' 1/(18 (N + 2)) < 10^-6 at N = 2^16; 0.4756 < A_1 < 0.4757; 1/(3 ln 4) > 0.2404;'
        ' A_1 ln(4)/100 < 0.0066 and 67/39204 + 0.0066 < 1/100',
        all(
            Fraction(1, 4) * Fraction(y, 2 * y - 1) ** 2 - Fraction(1, 16)
            == share_gap(y)
            and share_gap(y + 1) < share_gap(y) <= Fraction(1, 8 * y)
            for y in range(2, 3001)
        )
        and share_gap(2) == Fraction(7, 144)
        and Fraction(4, 9) * share_gap(17) == Fraction(67, 39204)
        and Fraction(4, 9) * share_gap(limit + 2)
        <= Fraction(1, 18 * (limit + 2))
        < Fraction(1, 10**6)
        and bool(arb('0.4756') < slope_arb)
        and bool(slope_arb < arb('0.4757'))
        and bool(1 / (3 * ln4_arb) > arb('0.2404'))
        and bool(slope_arb * ln4_arb / 100 < arb('0.0066'))
        and Fraction(67, 39204) + Fraction(66, 10000) < Fraction(1, 100),
    )
    checks.check(
        'Proposition 3: 3/8 < (49/80)^2; (17/33)^3 < (3/8)^2; 49/80 + 3/8 = 79/80',
        Fraction(3, 8) < Fraction(49, 80) ** 2
        and Fraction(17, 33) ** 3 < Fraction(3, 8) ** 2
        and Fraction(49, 80) + Fraction(3, 8) == Fraction(79, 80),
    )

    # the masses S_j and the shares c_j, enclosed
    low, high, marked_low, marked_high, largest = class_masses(depth)
    scale = 1 << 200
    below = [Fraction(marked_low[j], high[j]) for j in range(depth + 1)]
    above = [Fraction(marked_high[j], low[j]) for j in range(depth + 1)]
    print(
        '  c_j for j = 0, 1, ...: '
        + ' '.join(f'{float(below[j]):.4f}' for j in range(depth + 1))
    )
    pi2_arb = arb.pi() ** 2
    exact_c0 = (pi2_arb / 54) / (pi2_arb / 6 - 1)
    below0_arb = arb(below[0].numerator) / below[0].denominator
    above0_arb = arb(above[0].numerator) / above[0].denominator
    checks.check(
        f'for j <= {depth} the enclosure of c_j is narrower than 1/1000 and below 5/12,'
        ' and c_0 = (pi^2/54) / (pi^2/6 - 1)',
        all(
            above[j] - below[j] < Fraction(1, 1000) and above[j] < Fraction(5, 12)
            for j in range(depth + 1)
        )
        and bool(below0_arb <= exact_c0)
        and bool(exact_c0 <= above0_arb),
    )
    checks.check(
        f'for j < {depth} the enclosures agree with S_(j+1) <= S_j and with'
        ' S_j / 16 < S_(j+1) - (9/4) (S_j c_j) <= S_j / 9',
        all(
            low[j + 1] <= high[j]
            and 16 * (4 * high[j + 1] - 9 * marked_low[j]) > 4 * low[j]
            and 9 * (4 * low[j + 1] - 9 * marked_high[j]) <= 4 * high[j]
            for j in range(depth)
        ),
    )
    checks.check(
        f'for j <= {depth} the enclosures agree with M_j <= S_j <= 2 sqrt(M_j)',
        all(
            largest[j] * scale <= high[j]
            and low[j] ** 2 <= 4 * largest[j] * scale**2 * 4**depth
            for j in range(depth + 1)
        ),
    )


def push_weights(weights: dict[int, Fraction]) -> dict[int, Fraction]:
    """Return P nu: the weight at m goes to 2m and, when 3 | m + 1, to (2m - 1)/3."""
    out: dict[int, Fraction] = {}
    for m, weight in weights.items():
        even = 2 * m
        out[even] = out.get(even, 0) + weight * Fraction(
            (m + 1) ** 2, 4 * (2 * m + 1) ** 2
        )
        if (m + 1) % 3 == 0:
            odd = (2 * m - 1) // 3
            out[odd] = out.get(odd, 0) + weight * Fraction(9, 4)
    return out


def check_class_barriers(checks: Checker) -> None:
    """Check the weights of Proposition 5 and the round of Proposition 6 of the class page."""
    good = True
    for (depth_floor, u, eps), (depth_found, least_start) in zip(
        ALMOST_INVARIANT, ALMOST_INVARIANT_ROWS, strict=True
    ):
        z = 2 * 3**depth_floor * u - 1
        level = {z: Fraction(1)}
        total = dict(level)
        masses = [Fraction(1)]
        depth = 0
        while True:
            following = push_weights(level)
            mass = sum(following.values())
            if depth >= depth_floor and mass <= eps * sum(masses):
                break
            # the lower bound (9/4)^d along the odd parents, for d <= L
            good = good and (
                depth + 1 > depth_floor or mass >= Fraction(9, 4) ** (depth + 1)
            )
            good = good and mass < (z + 1) ** 2
            level = following
            masses.append(mass)
            depth += 1
            for n, weight in level.items():
                total[n] = total.get(n, 0) + weight
        norm = sum(total.values())
        pushed = push_weights(total)
        defect = sum(
            abs(pushed.get(n, 0) - total.get(n, 0)) for n in set(pushed) | set(total)
        )
        share = sum(weight for n, weight in total.items() if (n + 1) % 3 == 0) / norm
        formula = Fraction(9, 4) * share * norm + sum(
            (Fraction(1, 16) + share_gap(n + 1)) * weight for n, weight in total.items()
        )
        eta = defect / norm
        good = good and (depth, min(total)) == (depth_found, least_start)
        good = (
            good and defect == mass + 1 and eta <= eps + Fraction(4, 9) ** depth_floor
        )
        good = good and sum(pushed.values()) == formula
        good = good and -Fraction(4, 9) * (
            eta + Fraction(1, 8 * (least_start + 1))
        ) <= share - Fraction(5, 12)
        good = good and share - Fraction(5, 12) <= Fraction(4, 9) * eta
        print(
            f'  L = {depth_floor}, u = {u}: D = {depth}, {len(total)} starts, the least {min(total)};'
            f' defect {float(eta):.2e}, share - 5/12 = {float(share - Fraction(5, 12)):.2e}'
        )
    checks.check(
        'Proposition 5 of the class page at (L, u, eps) = (6, 1, 1/100), (8, 5, 1/100), (10, 1, 1/1000):'
        ' the weights sum of P^d delta_z over d <= D have D = 8, 9, 18 and least starts 127, 2559, 1819,'
        ' defect W_(D+1) + 1 at most (eps + (4/9)^L) times their sum, and a share within the stated bounds',
        good,
    )

    good = True
    for k, q in REARRANGEMENTS:
        log_q = (q - 1).bit_length()

        def read(h: int, k: int = k) -> int:
            return max(0, 9 * h // 10 - 2 * k - 8)

        x = 2**60 - 1
        for _ in range(200):
            h = x.bit_length() - 1
            free = h - log_q
            good = good and (x + 1) % 2 ** read(h) == 0 and free >= read(h) + k
            good = good and all(read(h + i) + log_q + k <= h for i in range(k + 1))
            # the integer of the shell that is -1 modulo 2^free and x modulo q
            moved = next(
                c
                for c in range(2**free - 1 + 2**h, 2 ** (h + 1), 2**free)
                if c % q == x % q
            )
            good = good and (moved - x) % (2 ** read(h) * q) == 0
            for _ in range(k):
                good = good and moved % 2 == 1
                moved = (3 * moved + 1) // 2
            shell = moved.bit_length() - 1
            good = good and h <= shell <= h + k and (moved + 1) % 2 ** read(shell) == 0
            x = moved
    checks.check(
        'Proposition 6 of the class page, 200 rounds from 2^60 - 1 for (k, q) = (1, 1), (3, 3), (8, 7) with'
        ' b_h = max(0, floor(9h/10) - 2k - 8): condition (3) holds, the moved integer is in the same cell, its'
        " next k steps are odd, and it lands in a shell h' <= h + k in the class -1 modulo 2^(b_h')",
        good,
    )


def check_one_even(checks: Checker) -> None:
    """Check the three starts with one even letter and the constant they force in Hypothesis 2.2."""
    good = True
    for clock, place, bits in ONE_EVEN_ROWS:
        width = clock - place
        u = (-pow(3, -place, 2**width)) % 2**width
        start = (u << place) - 1
        good = (
            good
            and u & 1 == 1
            and (3**place * u + 1) % 2**width == 0
            and start.bit_length() == bits
        )
        if clock < 5000:
            good = good and follows(start, [1] * place + [0] + [1] * (width - 1))
    clock, _, bits = ONE_EVEN_ROWS[-1]
    # (1 - H(r)) j > j - log2 j - 1.4427 at r = 1 - 1/j, because (j - 1) log2(j/(j - 1)) < 1/ln 2 < 1.4427;
    # a start below 2^bits therefore forces j^C >= 2^(j - bits - 1.4427) / j, and C >= 1.15 as soon as
    # j^2.15 <= 2^(j - bits - 1.4427)
    slack = clock - bits
    checks.check(
        'one even letter: the starts 2^p u - 1 with u = -3^(-p) mod 2^(T - p) at (T, p) = (85, 56),'
        ' (2858, 1270) and (643921, 500108) have the word 1^p 0 1^(T-p-1) and 72, 2836 and 643878 bits;'
        ' the last forces C >= 1.15 in Hypothesis 2.2: 643921^215 <= 2^4155 and 41.55 <= 43 - 1.4427',
        good
        and slack == 43
        and clock**215 <= 2**4155
        and Fraction(4155, 100) <= slack - Fraction(14427, 10**4),
    )


def mark_step(x: int) -> int:
    """Return T(x) for the shortcut map."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def mark_counts(x: int, steps: int) -> list[int]:
    """Return the numbers of even terms among the first 0, 1, ..., steps terms of the orbit of x."""
    counts = [0]
    for _ in range(steps):
        counts.append(counts[-1] + (1 - (x & 1)))
        x = mark_step(x)
    return counts


def band_marks(
    n: int, clock: int
) -> tuple[list[tuple[int, int, int, frozenset[int]]], bool]:
    """Return the marks (height, row, column, uncut neighbourhood) of the full band, and whether step 1 holds."""
    bits = n.bit_length()
    rows = [mark_counts(n >> i, clock) for i in range(bits)]
    psi = [row[clock] for row in rows]
    found = []
    sound = True
    missed: dict[int, int] = {}
    for height in range(psi[0] + 1, clock // 2 + 1):
        row = max(i for i in range(bits) if psi[i] < height)
        here, above = rows[row], rows[row + 1]
        splice = [here[j + 1] + above[clock - 1] - above[j] for j in range(clock)]
        sound = (
            sound
            and row <= bits - 2
            and here[1] == 0
            and splice[-1] == psi[row]
            and splice[0] >= height - 1
        )
        sound = sound and all(abs(b - a) <= 1 for a, b in itertools.pairwise(splice))
        drops = [
            j
            for j in range(clock - 1)
            if splice[j] == height and splice[j + 1] == height - 1
        ]
        if not drops:
            missed[row] = missed.get(row, 0) + 1
            sound = sound and height == splice[0] + 1
            continue
        last = drops[-1]
        column = row + 1 + last
        odd = frozenset(
            row + 1 + k for k in range(last + 1) if here[k + 2] == here[k + 1]
        )
        sound = sound and column in odd
        found.append((height, row, column, odd))
    sound = sound and all(count <= 1 for count in missed.values())
    sound = sound and len(found) >= (clock // 2 - psi[0]) - (bits - 1)
    by_row: dict[int, list[int]] = {}
    for _, row, column, _ in found:
        by_row.setdefault(row, []).append(column)
    sound = sound and all(
        len(set(columns)) == len(columns) for columns in by_row.values()
    )
    return (found, sound)


def largest_matching(items: list[frozenset[int]]) -> int:
    """Return the size of a largest assignment of the items to distinct members of their sets."""
    owner: dict[int, int] = {}

    def place(index: int, seen: set[int]) -> bool:
        for column in sorted(items[index]):
            if column in seen:
                continue
            seen.add(column)
            if column not in owner or place(owner[column], seen):
                owner[column] = index
                return True
        return False

    return sum(1 for index in range(len(items)) if place(index, set()))


def check_marks(checks: Checker, quick: bool) -> None:
    """Check the finite facts of the page on the assignment of marks to binary digits."""
    top = 2**9 if quick else 2**11
    good = True
    pairs = 0
    for n in range(2, top):
        bits = n.bit_length()
        for clock in (bits, 2 * bits, 4 * bits):
            _, sound = band_marks(n, clock)
            good = good and sound
            pairs += 1
    checks.check(
        f'marks, step 1, on {pairs} pairs (n < {top}, clocks b, 2b, 4b, full band): the row of a height is odd'
        ' and at most b - 2; the splice moves by steps of at most 1 from at least h - 1 to psi_i; a row misses'
        " only the height H_i(0) + 1; the marks number at least (hi - lo) - (b - 1); a mark's column is in its"
        ' uncut neighbourhood; the marks of a row have different columns',
        good,
    )

    lifts = True
    for x in range(1, 2**6 if quick else 2**8):
        for clock in (8, 16, 32):
            n = (x + 1) * 2**clock - 1
            bits = n.bit_length()
            found, _ = band_marks(n, clock)
            least = min(
                mark_counts(x >> k, clock)[clock] for k in range(x.bit_length())
            )
            upper = [(h, row, col, cols) for h, row, col, cols in found if row >= clock]
            lifts = lifts and n >> clock == x and mark_counts(n, clock)[clock] == 0
            lifts = lifts and bits == x.bit_length() + clock
            lifts = lifts and len(upper) >= clock // 2 - least - (x.bit_length() - 1)
            lifts = lifts and all(clock < q for *_, cols in upper for q in cols)
            lifts = lifts and all(row >= clock for h, row, _, _ in found if h > least)
    checks.check(
        'marks, step 5, on the integers (x + 1) 2^t - 1 with t = 8, 16, 32: E_t(n) = 0, the rows from t on are'
        ' the prefixes of x, the heights above R* have their rows there, those rows carry at least'
        ' hi - R* - (b(x) - 1) marks, and their neighbourhoods lie above the column t',
        lifts,
    )

    toy = True
    for k in range(2, 6 if quick else 8):
        q = 2**k - 1
        for start in range(1, 4 * q):
            if math.gcd(start, q) != 1:
                continue
            value = start
            even = 0
            for clock in range(1, 6 * k + 1):
                even += 1 - (value & 1)
                value = value // 2 if value % 2 == 0 else (value + q) // 2
                toy = toy and even >= (clock - start.bit_length()) // k
        cycle = [q - 1]
        for _ in range(k - 1):
            last = cycle[-1]
            cycle.append(last // 2 if last % 2 == 0 else (last + q) // 2)
        back = cycle[-1] // 2 if cycle[-1] % 2 == 0 else (cycle[-1] + q) // 2
        toy = toy and back == q - 1 and sum(1 for value in cycle if value % 2 == 0) == 1
        toy = toy and sorted(cycle) == sorted(q - 2**j for j in range(k))
    sign = True
    for k in range(2, 8 if quick else 11):
        q = 3**k - 2 ** (k + 1)
        start = 3**k - 2**k
        value = start
        parities = []
        for _ in range(k + 1):
            parities.append(value & 1)
            value = value // 2 if value % 2 == 0 else (3 * value - q) // 2
        sign = (
            sign
            and value == start
            and parities == [1] * k + [0]
            and math.gcd(start, q) == 1
        )
    checks.check(
        'marks, step 4: for q = 2^k - 1 and the map x/2, (x + q)/2 on the integers prime to q,'
        ' E_t(x) >= floor((t - b(x))/k), and q - 1 lies on the cycle of the q - 2^j with one even term;'
        ' for q = 3^k - 2^(k+1) and the map x/2, (3x - q)/2, the start 3^k - 2^k is prime to q and lies on a'
        ' cycle of k odd steps and one even step',
        toy and sign,
    )

    found, sound = band_marks(MARK_START, MARK_CLOCK)
    listed = [(h, row, col, tuple(sorted(cols))) for h, row, col, cols in found]
    union = frozenset().union(*(cols for *_, cols in found))
    checks.check(
        'marks, the integer of 60 bits at the clock 53: psi_0 = 16, the ten heights 17 to 26 have the marks'
        ' and neighbourhoods of the page, every column is below the top digit, the neighbourhoods have nine'
        ' columns in all, and a largest assignment of one mark to a digit places nine',
        sound
        and MARK_START.bit_length() == 60
        and mark_counts(MARK_START, MARK_CLOCK)[MARK_CLOCK] == 16
        and listed == [(h, row, col, tuple(cols)) for h, row, col, cols in MARK_ROWS]
        and union == frozenset({2, 3, *range(7, 14)})
        and max(col for _, _, col, _ in found) <= 58
        and largest_matching([cols for *_, cols in found]) == 9,
    )

    cut = frozenset({1, 3, 4, *range(7, 61)})
    found, sound = band_marks(TWO_ROW_START, TWO_ROW_CLOCK)
    family = [(h, row, col, cols) for h, row, col, cols in found if cols <= cut]
    heights = {row: sorted(h for h, r, _, _ in family if r == row) for row in (0, 5)}
    load: dict[int, int] = {}
    for _, _, col, _ in family:
        load[col] = load.get(col, 0) + 1
    checks.check(
        'marks, the integer of 601 bits at the clock 532: psi_0 = 160; the marks with neighbourhoods inside'
        ' {1, 3, 4} and [7, 60] are the heights 170 to 182 on row 0 and 203 to 250 on row 5, 61 marks; their'
        ' neighbourhoods have that set of 57 columns as union; a largest assignment of one mark to a digit'
        ' places 57; and giving each mark its own column loads no digit more than twice',
        sound
        and TWO_ROW_START.bit_length() == 601
        and mark_counts(TWO_ROW_START, TWO_ROW_CLOCK)[TWO_ROW_CLOCK] == 160
        and {row for _, row, _, _ in family} == {0, 5}
        and heights[0] == list(range(170, 183))
        and heights[5] == list(range(203, 251))
        and frozenset().union(*(cols for *_, cols in family)) == cut
        and len(cut) == 57
        and largest_matching([cols for *_, cols in family]) == 57
        and max(load.values()) <= 2,
    )


def main() -> int:
    """Run the research-page checks and return the exit code."""
    args = evidence_parser(__doc__).parse_args()
    checks = Checker()

    # 1. the canonical word, its seed, theta form and finite certificate
    bits = 512 if args.quick else 2048
    word = wlin(bits + 256)
    seed = seed_residue(word, bits)
    checks.check(
        f'seed of w_lin mod 2^{bits} follows w_lin for {bits} steps',
        follows(seed, word[:bits]),
    )
    modulus = 1 << bits
    theta = 0
    j = 0
    while j * (j + 1) // 2 < bits:
        theta = (
            theta
            + pow(2, j, modulus)
            * pow(2, j * (j + 1) // 2, modulus)
            * pow(3, -(j * (j + 1) // 2), modulus)
        ) % modulus
        j += 1
    checks.check('T_q(4/3) = sum 2^j (2/3)^(j(j+1)/2) is odd in Z_2', theta % 2 == 1)
    checks.check(
        'seed of w_lin = -(1 + T_q(4/3))/2 mod 2^(bits-1)',
        (seed - ((-(1 + theta)) // 2)) % (1 << (bits - 1)) == 0,
    )
    longer = seed_residue(word, bits + 256)
    checks.check(
        f'no positive integer below 2^{bits} has parity word w_lin',
        longer >= 1 << bits,
        'the residue at 2^(bits+256) is below 2^bits',
    )

    # 2. the L774-shaped Tschakaloff pair at q = 2/3, Y = 4/3
    top = 40 if args.quick else 60
    powers: dict[int, Fraction] = {}
    order_ok = valuation_ok = True
    margins: dict[int, float] = {}
    for n in range(1, top + 1):
        q_coeffs, p_coeffs = tschakaloff_pair(n, powers)
        tail = [
            sum(
                q_coeffs[k] * Q ** ((ell - k) * (ell - k - 1) // 2)
                for k in range(n + 1)
            )
            for ell in range(n + 1, 2 * n + 2)
        ]
        order_ok &= all(c == 0 for c in tail[:n]) and tail[n] != 0
        lead = tail[n] * U ** (2 * n + 1)
        valuation = v2(lead)
        # every later term is deeper: v_2 of the k-th coefficient of Q_n is kn (the
        # Gaussian binomials are 2-adic units), so the term of degree ell >= 2n+2 has
        # valuation >= n^2 + (ell-n)(ell-n-1)/2 + 2 ell, increasing in ell
        units = all(v2(c) == k * n for k, c in enumerate(q_coeffs))
        later_bound = n * n + (n + 2) * (n + 1) // 2 + 2 * (2 * n + 2)
        later_deeper = units and later_bound > valuation
        valuation_ok &= later_deeper and valuation == n * (3 * n + 1) // 2 + 2 * (
            2 * n + 1
        )
        q_at = sum(c * U**k for k, c in enumerate(q_coeffs))
        p_at = sum(c * U**k for k, c in enumerate(p_coeffs))
        den = max(q_at.denominator, p_at.denominator)
        margins[n] = Fraction(1 << valuation, 1) / (den * (abs(q_at) + abs(p_at)))
    checks.check(f'Q_n T_q - P_n has exact order 2n+1 for n <= {top}', order_ok)
    checks.check(
        f'remainder valuation at 4/3 is n(3n+1)/2 + 2(2n+1) for n <= {top}',
        valuation_ok,
    )
    peak = max(margins, key=margins.__getitem__)
    checks.check(
        'the Liouville margin is largest at n = 17, between 24 and 25',
        peak == 17 and (1 << 24) < margins[17] < (1 << 25),
    )
    negative_from = 35
    checks.check(
        f'the margin is negative for {negative_from} <= n <= {top}',
        all(margins[n] < 1 for n in range(negative_from, top + 1))
        and margins[negative_from - 1] > 1,
    )

    # 3. the window identity 2^(L-t) y_L = 3^(O_L-O_t) y_t + sum over zeros j in [t, L)
    identity_ok = True
    for x_start in (27, 703, 159487, 2**40 - 1, 3**30 + 2):
        values = [x_start]
        for _ in range(200):
            x = values[-1]
            values.append((3 * x + 1) // 2 if x & 1 else x // 2)
        letters = [v & 1 for v in values]
        for t in range(0, 150, 7):
            for length in (1, 13, 50):
                end = t + length
                ones_t = sum(letters[:t])
                ones_end = sum(letters[:end])
                shadow = sum(
                    2 ** (j - t) * 3 ** (ones_end - sum(letters[:j]))
                    for j in range(t, end)
                    if letters[j] == 0
                )
                lhs = 2**length * (values[end] + 1)
                rhs = 3 ** (ones_end - ones_t) * (values[t] + 1) + shadow
                identity_ok &= lhs == rhs
    checks.check(
        'window identity of the real shadow on five sample orbits', identity_ok
    )

    # 4. the window-density survey with pinned witness rows
    ratios = (1.5, 2.0, 3.0, 4.0, 6.0)
    top_bits = 14 if args.quick else 20
    overall = dict.fromkeys(ratios, (0, 1, 0, 0))
    rows = {}
    for b in range(4, top_bits + 1):
        best = window_survey(b, ratios)
        rows[b] = best
        for a in ratios:
            o, t, x0 = best[a]
            ob, tb, _, _ = overall[a]
            if o * tb > ob * t:
                overall[a] = (o, t, x0, b)
        print(
            f'  b={b:2d} '
            + '  '.join(f'A={a}:{best[a][0]}/{best[a][1]}' for a in ratios)
        )
    checks.check(
        'witness row b=13, A=1.5: 18/20 at x_0 = 8191', rows[13][1.5] == (18, 20, 8191)
    )
    checks.check(
        'witness row b=5, A=3: 15/19 at x_0 = 31', rows[5][3.0] == (15, 19, 31)
    )
    if not args.quick:
        checks.check(
            'witness row b=18, A=1.5: 24/26 at x_0 = 159487',
            rows[18][1.5] == (24, 26, 159487),
        )
        checks.check(
            'witness row b=18, A=2: 32/35 at x_0 = 159487',
            rows[18][2.0] == (32, 35, 159487),
        )
        checks.check(
            'over b <= 20 the maxima for A = 2, 3, 4, 6 are 32/35, 15/19, 17/22, 3/4',
            [Fraction(overall[a][0], overall[a][1]) for a in (2.0, 3.0, 4.0, 6.0)]
            == [Fraction(32, 35), Fraction(15, 19), Fraction(17, 22), Fraction(3, 4)],
        )

    # 5. the least starts of sparse words
    check_sparse(checks, args.quick)
    check_one_even(checks)

    # 6. the finite facts behind the two criteria from the class of n + 1 modulo 3
    check_class_criteria(checks, 8 if args.quick else 12)
    check_class_barriers(checks)

    # 7. the marks of the assignment page and the two integers on which (P) fails
    check_marks(checks, args.quick)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
