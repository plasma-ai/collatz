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
   n -> (2n - 1)/3; and the search against a run through all starts at
   clocks 5 to 10 (5 to 8 with --quick);
6. for the page on the class of n + 1 modulo 3: the step identity of
   the weights 4^(-E_j(n)) / (n + 1)^2 term by term, the convergence of
   every start up to 2^16 and the entrance of the starts 1 to 15 into
   {1, 2}, the constants of the proofs, and enclosures over all positive
   integers of the masses S_j and the shares c_j for j <= 12 (j <= 8
   with --quick).
The pages' mathematical statements rest on their arguments; these checks
cover only the finite facts they quote.
"""

from __future__ import annotations

import math
from fractions import Fraction

import numpy as np
import sparse_starts

from tools import Checker, evidence_parser

Q = Fraction(2, 3)
U = Fraction(4, 3)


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


def check_sparse(checks: Checker, quick: bool) -> None:
    """Check the table of least starts of sparse words and the chains among small starts."""
    good = True
    excess, needed = ([], [])
    for clock, count, bits, positions, _, _ in SPARSE_ROWS:
        start = class_start(clock, positions)
        good = good and len(positions) == count and start.bit_length() == bits
        good = good and sparse_starts.replay(start, clock) == list(positions)
        ratio = count / clock
        entropy = -ratio * math.log2(ratio) - (1 - ratio) * math.log2(1 - ratio)
        excess.append(math.log2(start) - clock + math.log2(math.comb(clock, count)))
        needed.append(max(0.0, ((1 - entropy) * clock - math.log2(start)) / math.log2(clock)))
    checks.check(
        f'each of the {len(SPARSE_ROWS)} pinned rows: the start of the pinned word has the'
        ' pinned bit length, and its first T letters are even exactly at the pinned positions',
        good,
    )
    checks.check(
        f'the pinned starts lie between {min(excess):+.2f} and {max(excess):+.2f} bits of'
        f' 2^T / C(T, s); Hypothesis 2.2 needs at most C = {max(needed):.3f} on them',
        -4.06 < min(excess) < -4.04 and 3.25 < max(excess) < 3.27 and 0.169 < max(needed) < 0.171,
    )
    counts = [row[4] for row in SPARSE_ROWS]
    chains = [row[5] for row in SPARSE_ROWS]
    mean = sum(counts) / len(counts)
    variance = sum((count - mean) ** 2 for count in counts) / (len(counts) - 1)
    checks.check(
        f'the starts at most 64 * 2^T / C(T, s) number between {min(counts)} and {max(counts)},'
        f' mean {mean:.1f}, variance {variance:.0f}; {sum(chains)} of the {sum(counts)} begin'
        ' a chain',
        (min(counts), max(counts), sum(counts), sum(chains)) == SPARSE_TOTALS
        and 146 < variance < 148,
    )
    for row in SPARSE_ROWS:
        clock, count, bits, positions, expected, begin = row
        cheap = count <= 4 if quick else (clock, count) in SPARSE_SEARCHED
        if not cheap:
            continue
        found, _, _ = sparse_starts.search(clock, count, 6, count // 2, 1)
        starts = {start: where for start, where in found}
        least, where = found[0]
        closed = all(
            ((2 * start - 1) // 3 in starts) == (clock - 1 not in where)
            for start, where in found
            if start % 3 == 2
        )
        bottoms = sum(1 for start, where in found if start % 3 != 2 or clock - 1 in where)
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


def class_masses(depth: int) -> tuple[list[int], list[int], list[int], list[int], list[Fraction]]:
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
            ratio = Fraction(4 ** after[j], 4 ** counts[j + 1]) * Fraction(image + 1, start + 1) ** 2
            if start % 2 == 0:
                good = good and ratio == Fraction(1, 4) * Fraction(image + 1, 2 * image + 1) ** 2
                good = good and Fraction(1, 16) < ratio <= Fraction(1, 9)
            else:
                good = good and ratio == Fraction(9, 4) and (image + 1) % 3 == 0
    odd_parents = all(
        ((image + 1) % 3 == 0) == ((2 * image - 1) % 3 == 0 and (2 * image - 1) // 3 % 2 == 1)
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
        and all(2 * e >= j - 13 for m in range(1, 16) for j, e in enumerate(even_counts(m, 400))),
    )

    # the constants of Proposition 2 and its corollary
    slope = 4 / 9 * (1 + 7 / (144 * math.log(2)))
    checks.check(
        'Proposition 2: (y/(2y-1))^2 / 4 - 1/16 = (4y-1)/(16 (2y-1)^2), which decreases and is at most'
        ' 1/(8y), for 2 <= y <= 3000; its value at 2 is 7/144; delta_15 = 67/39204 and delta_N <='
        ' 1/(18 (N + 2)) < 10^-6 at N = 2^16; 0.4756 < A_1 < 0.4757; 1/(3 ln 4) > 0.2404;'
        ' A_1 ln(4)/100 < 0.0066 and 67/39204 + 0.0066 < 1/100',
        all(
            Fraction(1, 4) * Fraction(y, 2 * y - 1) ** 2 - Fraction(1, 16) == share_gap(y)
            and share_gap(y + 1) < share_gap(y) <= Fraction(1, 8 * y)
            for y in range(2, 3001)
        )
        and share_gap(2) == Fraction(7, 144)
        and Fraction(4, 9) * share_gap(17) == Fraction(67, 39204)
        and Fraction(4, 9) * share_gap(limit + 2) <= Fraction(1, 18 * (limit + 2)) < Fraction(1, 10**6)
        and 0.4756 < slope < 0.4757
        and 1 / (3 * math.log(4)) > 0.2404
        and slope * math.log(4) / 100 < 0.0066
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
    print('  c_j for j = 0, 1, ...: ' + ' '.join(f'{float(below[j]):.4f}' for j in range(depth + 1)))
    exact = (math.pi**2 / 54) / (math.pi**2 / 6 - 1)
    checks.check(
        f'for j <= {depth} the enclosure of c_j is narrower than 1/1000 and below 5/12,'
        ' and c_0 = (pi^2/54) / (pi^2/6 - 1)',
        all(above[j] - below[j] < Fraction(1, 1000) and above[j] < Fraction(5, 12) for j in range(depth + 1))
        and float(below[0]) - 1e-9 <= exact <= float(above[0]) + 1e-9,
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
            largest[j] * scale <= high[j] and low[j] ** 2 <= 4 * largest[j] * scale**2 * 4**depth
            for j in range(depth + 1)
        ),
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
        margins[n] = valuation - math.log2(den) - math.log2(abs(q_at) + abs(p_at))
    checks.check(f'Q_n T_q - P_n has exact order 2n+1 for n <= {top}', order_ok)
    checks.check(
        f'remainder valuation at 4/3 is n(3n+1)/2 + 2(2n+1) for n <= {top}',
        valuation_ok,
    )
    peak = max(margins, key=margins.get)
    checks.check(
        'the Liouville margin is largest at n = 17, between 24 and 25',
        peak == 17 and 24 < margins[17] < 25,
    )
    negative_from = 35
    checks.check(
        f'the margin is negative for {negative_from} <= n <= {top}',
        all(margins[n] < 0 for n in range(negative_from, top + 1))
        and margins[negative_from - 1] > 0,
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

    # 6. the finite facts behind the two criteria from the class of n + 1 modulo 3
    check_class_criteria(checks, 8 if args.quick else 12)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
