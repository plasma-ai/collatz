#!/usr/bin/env python3
"""Exact checks of the proof of L13487 and of the numbers on its card.

Setting of the claim: depth d >= 7, a = floor(d log2 3) - 2, G = a - d,
q = 2^a / 3^d, u = 2^d / 3^d, blocks 1^d 0^(G + b) with b in {0, 1}, a
plateau of M = 2^(d-6) blocks, s_i the number of long gaps (b = 1) among
its first i blocks, slope rho, spread Delta of e_i = s_i - rho i,
g = d log2 3 - a - rho and ht(m) = 1 + (m/2) log2 m + (m+1) Delta.
Window j has n_j = M - j blocks and the series with coefficients
2^(s_(j+i) - s_j), 0 <= i <= n_j.

Convergents are computed by the order-basis recursion (two rows, pivot of
least degree, as on the corpus's primitive approximation page, Section 4);
check 1 validates that recursion against the definition. Rational and
integer arithmetic is exact; inequalities with logarithms are decided in
certified ball arithmetic (python-flint arb, 256 bits) and count only
when certain.

Checks:

1. The recursion returns exactly the convergents of the definition (rank
   m and a coprime minor vector of degree m), with their exact contacts,
   on sampled windows of up to 40 blocks.
2. Lemma G on sampled windows (depths 8, 11, 14; 64 blocks; 12 words per
   depth: iid, pair and periodic-with-defect words; the windows are words
   only, since the forced value is a rational number that follows the
   block maps): for every convergent of degree m >= 1
   with Q(q) != 0 and contact C, the forced value
   xi = -(1-u) P(q)/Q(q) is iterated exactly through the block maps;
   at every 0 <= t <= C - m the shift identity
   xi_t = -(1-u) P_t(q)/Q(q) holds, and
   log2 |xi_t| < 2 + m d log2 3 + (m/2) log2 m + m (E+ - E-), with E+
   and E- the extremes of e over 1..2m at slope 1/2; the Liouville step
   log2 |Q|_q - min_k (v2 Q_k + a k) < 1 + (m/2) log2 m + m (E+ - E-)
   holds.
3. The case analysis and the coherence step, as word-only statements, on
   plateau words (a random pair word, the Thue-Morse pair word, pair
   words interleaving two periodic sequences, which plant a rational
   structure, and their truncations by random pairs; d = 14, 15, 16;
   entering heights M, 3M/2, 2M and 3M bits; spread 1 about slope 1/2;
   window starts 0, 1, 2, M/16, M/8, M/4, 3M/8, M/2 and the next ones):
   every admissible window either has two consecutive usable convergents
   both satisfying (A), or its last usable convergent has degree at most
   beta_j, contact at least min(m + ceil(n_j/2), n_j), and satisfies (A)
   at 2m+1 or at that contact. For consecutive windows j, j+1 whose last
   usable convergents have degrees at most (n - 5)/2, the shifted pair of
   window j is a polynomial multiple of the last usable convergent of
   window j+1, whose degree is therefore not larger.
4. The computation of the thresholds: for d = 7..20 and Delta = 1, 4 the
   function phi(m) = (d log2 3 - 2g) m - ht(m) increases on
   1 <= m <= (M-1)/2; at d = 11 and 12 for every entering height from 9
   to 3M+2 bits, and at d = 13 and 14 for every 3rd and 11th of them, the
   thresholds, the window J and the truth of the theorem's hypotheses
   agree when computed from the definitions and by bisection.
5. True orbits: for the least integer y >= 2^8 that follows a random
   pair word over a whole plateau (d = 12..16, three words each), the
   T-orbit has the plateau's parities step by step; the height bounds
   (Ub) and (Lb) of the proof hold at every block, with B the bit length
   of y; at d = 12 and 13, for the first five convergents of window 0,
   the shift identity of Lemma G,
   y_t Q(q) + (1-u) P_t(q) = (y_0 Q(q) + (1-u) P(q)) / (c_t q^t), holds
   for the true values at t = 1..min(C - m, 24); and, for consistency,
   the hypotheses of the theorem fail at the height of y.
6. The card's table: for Delta = 1, slope 1/2 and d = 12..20, the largest
   B such that the hypotheses hold at every entering height from 9 to B
   bits (and fail at B + 1); with Delta = 4 at d = 14..20 that largest B
   is below g M.
7. The card's computed consequence: for seeds of exactly L0 = 1000 and
   L0 = 10^6 bits and members whose plateau words at depths 7..d lie in
   {01,10}^*, the depths d <= 60 at which the hypotheses hold at every
   entering height the seed allows.
8. Control: with spread M/4, the spread of the plateau word
   1^(M/2) 0^(M/2) at its best slope 1/2, inequality A(0, m) fails at
   m = floor((M-5)/2) even at the least possible height of 9 bits, so
   window 0 is never admissible, for d = 12..60. The hypotheses of the
   theorem therefore need the spread to be small.
9. Every comparison of balls above was decided.

Run from the repository root:

    uv run --no-sync python \\
        wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/main.py

Runtime: about 5 s with --quick (check 3 at d = 14 only, check 4 at
d = 11 only, the table to d = 16), about 45 s full.
"""

import random
import sys
from fractions import Fraction
from math import gcd

from flint import arb, ctx, fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

SEED = 13487
# check 2: depths and windows
G_DEPTHS = (8, 11, 14)
G_WORDS = 12
# check 3: depths and planted periods
CASE_DEPTHS = (14, 15, 16)
QUICK_CASE_DEPTHS = (14,)
PERIODS = ((3, 4), (5, 7), (7, 9))
# check 6: the card's table for Delta = 1, as (B_max, B_max / M to two
# decimals, B_max / (g M) to two decimals)
TABLE = {
    12: (90, "1.41", "0.93"),
    13: (221, "1.73", "0.82"),
    14: (470, "1.84", "1.09"),
    15: (1041, "2.03", "0.89"),
    16: (2057, "2.01", "1.08"),
    17: (4442, "2.17", "0.89"),
    18: (8647, "2.11", "1.04"),
    19: (15991, "1.95", "1.21"),
    20: (36130, "2.21", "1.00"),
}
QUICK_TABLE_DEPTHS = (12, 13, 14, 15, 16)
SPREAD4_DEPTHS = (14, 15, 16, 17, 18, 19, 20)
QUICK_SPREAD4_DEPTHS = (14, 15, 16)
# check 7: the card's lists, as ranges of depths
PAIR_TAIL = [32, 33, 34, 35, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 49, 50, 51, 52]
PAIR_TAIL += [54, 55, 56, 57, 58, 59]
LISTS = {
    1000: [20, 22, 25, 26, 27, 28, 29, 30] + PAIR_TAIL,
    10**6: [27, 29] + PAIR_TAIL,
}


def params(d: int) -> tuple[int, int, Fraction, Fraction]:
    """Return (a, G, q, 1 - u) for depth d."""
    a = (3**d).bit_length() - 1 - 2
    return a, a - d, Fraction(1 << a, 3**d), Fraction(3**d - 2**d, 3**d)


def v2(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    n = abs(n)
    return (n & -n).bit_length() - 1


def prefix(word: list[int]) -> list[int]:
    """Return s_0, ..., s_n for a choice word."""
    s = [0]
    for letter in word:
        s.append(s[-1] + letter)
    return s


def degree(poly: list[int]) -> int:
    """Return the degree of a coefficient list (-1 for zero)."""
    for k in range(len(poly) - 1, -1, -1):
        if poly[k]:
            return k
    return -1


def trim(poly: list[int]) -> list[int]:
    """Drop trailing zero coefficients, keeping at least one entry."""
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def mul_trunc(qc: list[int], c: list[int], top: int) -> list[int]:
    """Return the coefficients 0..top of Q(z) H(z)."""
    return [
        sum(qc[k] * c[i - k] for k in range(min(i, len(qc) - 1) + 1))
        for i in range(top + 1)
    ]


def contact(qc: list[int], pc: list[int], c: list[int], n: int) -> int:
    """Return the contact of (Q, P) read from c_0..c_n (n + 1 if larger)."""
    prod = mul_trunc(qc, c, n)
    for i in range(n + 1):
        if prod[i] != (pc[i] if i < len(pc) else 0):
            return i
    return n + 1


def normalize(qc: list[int], pc: list[int]) -> tuple[tuple, tuple]:
    """Return the primitive pair with Q(0) > 0, as tuples without trailing zeros."""
    content = 0
    for x in qc + pc:
        content = gcd(content, x)
    sign = 1 if qc[0] > 0 else -1
    return (
        tuple(trim([sign * x // content for x in qc])),
        tuple(trim([sign * x // content for x in pc])),
    )


def convergents_definition(c: list[int], n: int) -> list[dict]:
    """Return the convergents of degree m with 2m <= n, from the definition."""
    out = [dict(m=0, Q=[1], P=[1])]
    for m in range(1, n // 2 + 1):
        rows = [[c[r - k] for k in range(m + 1)] for r in range(m + 1, 2 * m + 1)]
        if fmpz_mat(rows).rank() < m:
            continue
        qhat = []
        for k in range(m + 1):
            minor = [[row[j] for j in range(m + 1) if j != k] for row in rows]
            qhat.append((-1) ** k * int(fmpz_mat(minor).det()))
        pc = mul_trunc(qhat, c, m)
        if fmpz_poly(qhat).gcd(fmpz_poly(pc)).degree() == 0 and max(
            degree(qhat), degree(pc)
        ) == m:
            out.append(dict(m=m, Q=qhat, P=pc))
    for cv in out:
        cv["contact"] = contact(cv["Q"], cv["P"], c, n)
    return out


def convergents(c: list[int], n: int) -> list[dict]:
    """Return the convergents read from c_0..c_n by the order-basis recursion.

    Two rows of contact at least N are kept. At each N the row of least
    degree with a nonzero coefficient at z^N is the pivot; the other row
    is cleared at z^N by a cross combination and the pivot is multiplied
    by z. A pivot that was not multiplied at the previous step is recorded
    as a convergent of exact contact N; at the end, the unshifted row of
    smaller degree is recorded with contact n + 1.
    """
    rows = [[[1], [0], 0, False], [[0], [1], 0, False]]
    out = []
    for big_n in range(n + 1):
        disc = []
        for qc, pc, _, _ in rows:
            acc = 0
            for k in range(min(len(qc) - 1, big_n) + 1):
                if qc[k]:
                    acc += qc[k] * c[big_n - k]
            if big_n < len(pc):
                acc -= pc[big_n]
            disc.append(acc)
        cand = [i for i in (0, 1) if disc[i]]
        piv = min(cand, key=lambda i: (rows[i][2], 0 if rows[i][3] else 1))
        oth = 1 - piv
        qp, pp = rows[piv][0], rows[piv][1]
        if not rows[piv][3]:
            out.append(dict(m=rows[piv][2], Q=qp[:], P=pp[:], contact=big_n))
        if disc[oth]:
            dp, do = disc[piv], disc[oth]
            qo, po = rows[oth][0], rows[oth][1]
            qn = [
                dp * (qo[k] if k < len(qo) else 0) - do * (qp[k] if k < len(qp) else 0)
                for k in range(max(len(qp), len(qo)))
            ]
            pn = [
                dp * (po[k] if k < len(po) else 0) - do * (pp[k] if k < len(pp) else 0)
                for k in range(max(len(pp), len(po)))
            ]
            content = 0
            for x in qn + pn:
                content = gcd(content, x)
                if content == 1:
                    break
            if content > 1:
                qn = [x // content for x in qn]
                pn = [x // content for x in pn]
            rows[oth][0], rows[oth][1] = trim(qn), trim(pn)
        rows[oth][3] = False
        rows[piv] = [[0] + qp, [0] + pp, rows[piv][2] + 1, True]
    last = 0 if not rows[0][3] else 1
    if not rows[last][3] and rows[last][2] < rows[1 - last][2]:
        qc, pc = rows[last][0][:], rows[last][1][:]
        out.append(dict(m=rows[last][2], Q=qc, P=pc, contact=n + 1))
    return out[1:]


UNDECIDED = [0]


def decide(margin: arb) -> bool:
    """Return whether a ball is certainly positive, counting undecided balls."""
    if margin > 0:
        return True
    if not margin < 0:
        UNDECIDED[0] += 1
    return False


class Plateau:
    """Ball-arithmetic data of the theorem at one depth, slope and spread."""

    def __init__(self, d: int, rho: Fraction, spread: Fraction) -> None:
        """Bind the depth, slope and spread."""
        self.d = d
        self.big_m = 1 << (d - 6)
        self.a = (3**d).bit_length() - 1 - 2
        self.ln2 = arb(2).log()
        self.log3d = d * arb(3).log() / self.ln2
        self.rho = arb(rho.numerator) / rho.denominator
        self.spread = arb(spread.numerator) / spread.denominator
        self.g = self.log3d - self.a - self.rho

    def ht(self, m: int) -> arb:
        """Return ht(m) = 1 + (m/2) log2 m + (m+1) Delta."""
        log_term = arb(0) if m <= 1 else arb(m) * arb(m).log() / (2 * self.ln2)
        return 1 + log_term + (m + 1) * self.spread

    def ub(self, bp: int, index: int) -> arb:
        """Return the height bound B' + g n + Delta + 1/100 at plateau index n."""
        return bp + self.g * index + self.spread + arb(1) / 100

    def affordable(self, bp: int, j: int, m: int, big_n: int) -> bool:
        """Return whether F_j(N, m) > 0 certainly: (A) at contact N in window j."""
        margin = self.log3d * (big_n - m - 1) - self.ub(bp, j + big_n)
        return decide(margin - self.ht(m) - arb(1) / 100)

    def cond_a(self, bp: int, j: int, m: int) -> bool:
        """Return whether A(j, m) certainly holds."""
        return self.affordable(bp, j, m, 2 * m + 1)

    def phi(self, m: int) -> arb:
        """Return phi(m) = (d log2 3 - 2g) m - ht(m)."""
        return (self.log3d - 2 * self.g) * m - self.ht(m)

    def beta_def(self, bp: int, j: int) -> int:
        """Return beta_j from its definition (scan down from the top)."""
        top = (self.big_m - j - 1) // 2
        m = top
        while m >= 1 and self.cond_a(bp, j, m):
            m -= 1
        return m + 1

    def admissible_def(self, bp: int, j: int) -> bool:
        """Return whether window j is admissible, from the definition."""
        return 2 * self.beta_def(bp, j) <= self.big_m - j - 5

    def hypotheses_def(self, bp: int) -> tuple[bool, tuple]:
        """Return the truth of the theorem's hypotheses, from the definitions."""
        if not self.admissible_def(bp, 0):
            return False, ()
        big_j = 0
        while big_j + 1 < self.big_m and self.admissible_def(bp, big_j + 1):
            big_j += 1
        return self.final(bp, self.beta_def(bp, 0), big_j)

    def beta_fast(self, bp: int, j: int) -> int:
        """Return beta_j by bisection; valid when phi increases."""
        top = (self.big_m - j - 1) // 2
        if top < 1 or not self.cond_a(bp, j, top):
            return max(top, 0) + 1
        lo, hi = 1, top
        while lo < hi:
            mid = (lo + hi) // 2
            if self.cond_a(bp, j, mid):
                hi = mid
            else:
                lo = mid + 1
        return lo

    def admissible_fast(self, bp: int, j: int) -> bool:
        """Return admissibility of window j; valid when phi increases."""
        b = (self.big_m - j - 5) // 2
        return b >= 1 and self.cond_a(bp, j, b)

    def hypotheses_fast(self, bp: int) -> tuple[bool, tuple]:
        """Return the truth of the theorem's hypotheses by bisection."""
        if not self.admissible_fast(bp, 0):
            return False, ()
        lo, hi = 0, self.big_m - 7
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.admissible_fast(bp, mid):
                lo = mid
            else:
                hi = mid - 1
        return self.final(bp, self.beta_fast(bp, 0), lo)

    def final(self, bp: int, beta0: int, big_j: int) -> tuple[bool, tuple]:
        """Return the truth of (F) given beta_0 and J."""
        p = big_j + (self.big_m - big_j) // 2
        log_term = self.ht(beta0) - 1 - (beta0 + 1) * self.spread
        rhs = 2 + beta0 * self.log3d + log_term + beta0 * self.spread
        slack = bp - 1 + self.g * p - self.spread - rhs
        if not (slack >= 0 or slack < 0):
            UNDECIDED[0] += 1
        return bool(slack >= 0), (beta0, big_j, p, slack)


def pairs_word(eps: list[int]) -> list[int]:
    """Return the pair word with pair (1, 0) for 1 and (0, 1) for 0."""
    return [x for e in eps for x in ((1, 0) if e else (0, 1))]


def check_recursion(checker: Checker) -> None:
    """Run check 1."""
    rng = random.Random(SEED)
    cases = bad = 0
    for n in (8, 12, 17, 24, 31, 40):
        for trial in range(12):
            if trial % 3 == 0:
                word = [rng.randint(0, 1) for _ in range(n)]
            elif trial % 3 == 1:
                word = pairs_word([rng.randint(0, 1) for _ in range(n // 2 + 1)])[:n]
            else:
                period = [rng.randint(0, 1) for _ in range(rng.randint(2, 5))]
                word = [period[i % len(period)] for i in range(n)]
            c = [1 << si for si in prefix(word)]
            by_def = {
                cv["m"]: (normalize(cv["Q"], cv["P"]), cv["contact"])
                for cv in convergents_definition(c, n)
            }
            by_rec = {
                cv["m"]: (normalize(cv["Q"], cv["P"]), cv["contact"])
                for cv in convergents(c, n)
                if 2 * cv["m"] <= n
            }
            cases += 1
            bad += by_def != by_rec
    checker.check(
        f"1. the recursion returns exactly the convergents of the definition"
        f" ({cases} windows)",
        bad == 0,
        f"{bad} of {cases} differ",
    )


def check_lemma_g(checker: Checker) -> None:
    """Run check 2."""
    rng = random.Random(SEED + 1)
    cases = steps = bad_bound = bad_shift = bad_liouville = zero_q = 0
    worst = None
    for d in G_DEPTHS:
        a, _, q, one_u = params(d)
        c_const = 3**d - 2**d
        log3d = d * arb(3).log() / arb(2).log()
        n = 64
        for trial in range(G_WORDS):
            if trial % 3 == 0:
                word = [rng.randint(0, 1) for _ in range(n)]
            elif trial % 3 == 1:
                word = pairs_word([rng.randint(0, 1) for _ in range(n // 2)])
            else:
                period = [rng.randint(0, 1) for _ in range(rng.randint(3, 9))]
                word = [period[i % len(period)] for i in range(n)]
                for _ in range(2):
                    word[rng.randrange(n // 2, n)] ^= 1
            s = prefix(word)
            c = [1 << si for si in s]
            e = [Fraction(2 * s[i] - i, 2) for i in range(n + 1)]
            for cv in convergents(c, n):
                m = cv["m"]
                if m == 0 or 2 * m > n:
                    continue
                qc, pc = cv["Q"], cv["P"]
                q_at = sum(qc[k] * q**k for k in range(len(qc)))
                if q_at == 0:
                    zero_q += 1
                    continue
                cases += 1
                top = min(cv["contact"], n)
                e_hi, e_lo = max(e[1 : 2 * m + 1]), min(e[1 : 2 * m + 1])
                width = int(2 * m * (e_hi - e_lo))
                cap = 16 * 3 ** (2 * d * m) * m**m * (1 << width)
                # Liouville step, squared:
                # |Q|_q 2^(-min(v2 Q_k + a k)) < 2 m^(m/2) 2^(m(E+ - E-))
                norm_q = sum(abs(qc[k]) * q**k for k in range(len(qc)))
                low = min(v2(qc[k]) + a * k for k in range(len(qc)) if qc[k])
                lhs = norm_q * norm_q * Fraction(1, 1 << (2 * low))
                bad_liouville += not (lhs < 4 * m**m * (1 << width))
                xi = -one_u * Fraction(
                    sum(pc[k] * q**k for k in range(len(pc)))
                ) / q_at
                for t in range(0, top - m + 1):
                    if t > 0:
                        xi = (3**d * xi + c_const) / (1 << (a + word[t - 1]))
                    steps += 1
                    bad_bound += not (xi * xi < cap)
                    if xi != 0:
                        size = (
                            arb(abs(xi.numerator)).log() - arb(xi.denominator).log()
                        ) / arb(2).log() - (2 + m * log3d + width / 2)
                        if m > 1:
                            size -= arb(m) * arb(m).log() / (2 * arb(2).log())
                        if worst is None or bool(size > worst):
                            worst = size
                    # P_t = truncation below degree m of Q times the shifted series
                    shifted = [Fraction(c[t + i], c[t]) for i in range(m)]
                    if t > 0:
                        pt = [
                            sum(
                                qc[k] * shifted[i - k]
                                for k in range(min(i, len(qc) - 1) + 1)
                            )
                            for i in range(m)
                        ]
                    else:
                        pt = [Fraction(x) for x in pc]
                    forced = -one_u * sum(pt[i] * q**i for i in range(len(pt))) / q_at
                    bad_shift += forced != xi
    checker.check(
        f"2. Lemma G bound on the forced orbit ({cases} convergents, {steps} steps)",
        cases > 0 and bad_bound == 0,
        f"{bad_bound} failures",
    )
    checker.check(
        f"2. shift identity xi_t = -(1-u) P_t(q)/Q(q) ({steps} steps)",
        steps > 0 and bad_shift == 0,
        f"{bad_shift} failures",
    )
    checker.check(
        f"2. Liouville step for the denominator ({cases} convergents)",
        bad_liouville == 0,
        f"{bad_liouville} failures",
    )
    print(
        f"  Q(q) = 0 in {zero_q} convergents; largest log2|xi_t| minus bound:"
        f" {worst.mid().str(6, radius=False)}"
    )


def last_usable(c: list[int], n: int) -> tuple[list[dict], dict]:
    """Return the usable convergents of a window and the last of them."""
    usable = [cv for cv in convergents(c, n) if 2 * cv["m"] + 1 <= n]
    return usable, usable[-1]


def check_cases(checker: Checker, depths: tuple) -> None:
    """Run check 3."""
    rng = random.Random(SEED + 2)
    counts = {"pair": 0, "shadow": 0, "violation": 0, "not admissible": 0}
    coherent = incoherent = 0
    for d in depths:
        plat = Plateau(d, Fraction(1, 2), Fraction(1))
        big_m = plat.big_m
        half = big_m // 2
        words = [
            pairs_word([rng.randint(0, 1) for _ in range(half)]),
            pairs_word([bin(i).count("1") % 2 for i in range(half)]),
        ]
        for p1, p2 in PERIODS:
            # pair choices interleaving two periodic sequences: a planted
            # rational structure, then the same truncated by random pairs
            first = [rng.randint(0, 1) for _ in range(p1)]
            second = [rng.randint(0, 1) for _ in range(p2)]
            first[0], first[1], second[0], second[1] = 0, 1, 1, 0
            eps = [
                first[(i // 2) % p1] if i % 2 == 0 else second[(i // 2) % p2]
                for i in range(half)
            ]
            words.append(pairs_word(eps))
            cut = (3 * big_m) // 8
            tail = [rng.randint(0, 1) for _ in range(half - cut)]
            words.append(pairs_word(eps[:cut] + tail))
        for word in words:
            s = prefix(word)
            e = [Fraction(2 * s[i] - i, 2) for i in range(big_m + 1)]
            if max(e) - min(e) > 1:
                raise ValueError("pair word with spread above 1")
            cache = {}
            starts = {0, 1, 2, big_m // 16, big_m // 8, big_m // 4, (3 * big_m) // 8, half}
            starts |= {x + 1 for x in starts}
            for bp in (big_m, (3 * big_m) // 2, 2 * big_m, 3 * big_m):
                shadows = {}
                for j in sorted(starts):
                    n = big_m - j
                    beta = plat.beta_def(bp, j)
                    if 2 * beta > n - 5:
                        counts["not admissible"] += 1
                        continue
                    if j not in cache:
                        cw = [1 << (s[j + i] - s[j]) for i in range(n + 1)]
                        cache[j] = (cw, last_usable(cw, n))
                    cw, (usable, last) = cache[j]
                    def forced(cv: dict, j: int = j, n: int = n, bp: int = bp) -> bool:
                        tops = {2 * cv["m"] + 1, min(cv["contact"], n)}
                        return any(plat.affordable(bp, j, cv["m"], nn) for nn in tops)

                    found = None
                    for first, second in zip(usable, usable[1:]):
                        if forced(first) and forced(second):
                            found = "pair"
                            break
                    if found is None:
                        m = last["m"]
                        top = min(last["contact"], n)
                        if m <= beta and top >= min(m + (n + 1) // 2, n) and forced(last):
                            found = "shadow"
                        else:
                            found = "violation"
                    counts[found] += 1
                    shadows[j] = (n, last)
                for j, (n, last) in shadows.items():
                    if j + 1 not in shadows:
                        continue
                    n1, nxt = shadows[j + 1]
                    if 2 * last["m"] > n - 5 or 2 * nxt["m"] > n1 - 5:
                        continue
                    cw = [1 << (s[j + i] - s[j]) for i in range(n + 1)]
                    qc, pc = last["Q"], last["P"]
                    # shifted pair (Q, P_1) with P_1 = (P - Q) / (c_1 z)
                    width = max(len(pc), len(qc))
                    pc_pad, qc_pad = pc + [0] * (width - len(pc)), qc + [0] * (width - len(qc))
                    diff = [Fraction(x - y) for x, y in zip(pc_pad, qc_pad)]
                    if diff[0] != 0:
                        incoherent += 1
                        continue
                    p1 = [x / cw[1] for x in diff[1:]] or [Fraction(0)]
                    # (Q, P_1) proportional to a polynomial multiple of the next shadow
                    cross = fmpz_poly(qc) * fmpz_poly(nxt["P"])
                    den = 1
                    for x in p1:
                        den = den * x.denominator // gcd(den, x.denominator)
                    p1_int = fmpz_poly([int(x * den) for x in p1])
                    cross = cross * den - fmpz_poly(nxt["Q"]) * p1_int
                    if cross == 0 and nxt["m"] <= last["m"]:
                        coherent += 1
                    else:
                        incoherent += 1
    checker.check(
        f"3. case analysis: {counts['pair']} pair windows, {counts['shadow']} shadow windows,"
        f" {counts['not admissible']} windows not admissible",
        counts["violation"] == 0 and counts["pair"] + counts["shadow"] > 0,
        f"{counts['violation']} violations",
    )
    checker.check(
        f"3. coherence of consecutive shadows ({coherent} window pairs)",
        coherent > 0 and incoherent == 0,
        f"{incoherent} failures",
    )


def check_thresholds(checker: Checker, quick: bool) -> None:
    """Run check 4."""
    bad = steps = 0
    for d in range(7, 21):
        for spread in (Fraction(1), Fraction(4)):
            plat = Plateau(d, Fraction(1, 2), spread)
            prev = plat.phi(1)
            for m in range(2, (plat.big_m - 1) // 2 + 1):
                cur = plat.phi(m)
                steps += 1
                bad += not bool(cur > prev)
                prev = cur
    checker.check(
        f"4. phi increases on 1 <= m <= (M-1)/2, d = 7..20 ({steps} steps)",
        bad == 0,
        f"{bad} failures",
    )
    cases = bad = 0
    for d, step in ((11, 1),) if quick else ((11, 1), (12, 1), (13, 3), (14, 11)):
        plat = Plateau(d, Fraction(1, 2), Fraction(1))
        for bp in range(9, 3 * plat.big_m + 3, step):
            ok_def, info_def = plat.hypotheses_def(bp)
            ok_fast, info_fast = plat.hypotheses_fast(bp)
            cases += 1
            same = ok_def == ok_fast and info_def[:3] == info_fast[:3]
            bad += not same
    checker.check(
        f"4. definitions and bisection agree on the hypotheses ({cases} heights)",
        bad == 0,
        f"{bad} disagreements",
    )


def realize(d: int, word: list[int]) -> int:
    """Return the least y >= 2^8 whose T-orbit follows the plateau word."""
    a, _, _, _ = params(d)
    c = 3**d - 2**d
    const, length = 0, 0
    for letter in word:
        const = 3**d * const + c * (1 << length)
        length += a + letter
    mod = 1 << length
    y = (-const * pow(3 ** (d * len(word)), -1, mod)) % mod
    return y + mod if y < 256 else y


def check_true_orbits(checker: Checker) -> None:
    """Run check 5 on actual integers that follow pair words."""
    rng = random.Random(SEED + 3)
    cases = bad = heights = bad_heights = shifts = bad_shifts = 0
    for d in (12, 13, 14, 15, 16):
        plat = Plateau(d, Fraction(1, 2), Fraction(1))
        _, big_g, q, one_u = params(d)
        for _ in range(3):
            word = pairs_word([rng.randint(0, 1) for _ in range(plat.big_m // 2)])
            y = realize(d, word)
            # the block values, with the T-orbit checked step by step
            ys, x = [y], y
            for letter in word:
                for step in range(d + big_g + letter):
                    bad_heights += (x % 2 == 1) != (step < d)
                    x = (3 * x + 1) // 2 if x % 2 else x // 2
                ys.append(x)
            # (Ub) and (Lb) at every block, with B the bit length of y
            bp = y.bit_length()
            for n in range(1, plat.big_m + 1):
                log_y = arb(ys[n]).log() / plat.ln2
                heights += 1
                bad_heights += not (log_y < plat.ub(bp, n))
                bad_heights += not (log_y > bp - 1 + plat.g * n - plat.spread)
            # the shift identity of Lemma G for true values, at window 0
            if d <= 13:
                s = prefix(word)
                c = [1 << si for si in s]
                for cv in convergents(c, plat.big_m)[1:6]:
                    m, qc, pc = cv["m"], cv["Q"], cv["P"]
                    q_at = sum(qc[k] * q**k for k in range(len(qc)))
                    base = y * q_at + one_u * sum(pc[k] * q**k for k in range(len(pc)))
                    top = min(cv["contact"], plat.big_m)
                    for t in range(1, min(top - m, 24) + 1):
                        shifted = [Fraction(c[t + i], c[t]) for i in range(m)]
                        pt = [
                            sum(
                                qc[k] * shifted[i - k]
                                for k in range(min(i, len(qc) - 1) + 1)
                            )
                            for i in range(m)
                        ]
                        left = ys[t] * q_at + one_u * sum(
                            pt[i] * q**i for i in range(m)
                        )
                        shifts += 1
                        bad_shifts += left != base / (c[t] * q**t)
            ok, _ = plat.hypotheses_fast(bp)
            cases += 1
            bad += ok
    checker.check(
        f"5. true orbits: parities and the height bounds (Ub), (Lb) ({heights} blocks)",
        heights > 0 and bad_heights == 0,
        f"{bad_heights} failures",
    )
    checker.check(
        f"5. true orbits: the shift identity of Lemma G ({shifts} cases)",
        shifts > 0 and bad_shifts == 0,
        f"{bad_shifts} failures",
    )
    checker.check(
        f"5. the hypotheses fail at the height of actual realizers ({cases} words)",
        bad == 0,
    )


def largest_height(plat: Plateau) -> int | None:
    """Return the largest B with the hypotheses at every height 9..B (None if none).

    The scan stops at the first height where the hypotheses fail; every
    comparison on the way is certified or counted as undecided.
    """
    bp = 9
    while plat.hypotheses_fast(bp)[0]:
        bp += 1
    return None if bp == 9 else bp - 1


def within(value: arb, shown: str) -> bool:
    """Return whether a ball lies within 1/200 of a two-decimal display."""
    gap = value - arb(Fraction(shown).numerator) / Fraction(shown).denominator
    return bool(abs(gap) <= arb(1) / 200)


def check_table(checker: Checker, quick: bool) -> None:
    """Run check 6."""
    depths = QUICK_TABLE_DEPTHS if quick else tuple(TABLE)
    for d in depths:
        plat = Plateau(d, Fraction(1, 2), Fraction(1))
        b_max = largest_height(plat)
        expected, ratio_text, lam_text = TABLE[d]
        ok = b_max == expected
        if ok:
            ok = within(arb(b_max) / plat.big_m, ratio_text)
            ok = ok and within(arb(b_max) / (plat.g * plat.big_m), lam_text)
        checker.check(
            f"6. table: d = {d}, largest height {expected}, about {ratio_text} M"
            f" and {lam_text} g M",
            ok,
            f"computed {b_max}",
        )
    for d in QUICK_SPREAD4_DEPTHS if quick else SPREAD4_DEPTHS:
        plat = Plateau(d, Fraction(1, 2), Fraction(4))
        b_max = largest_height(plat)
        below = b_max is None or bool(b_max < plat.g * plat.big_m)
        checker.check(
            f"6. Delta = 4, d = {d}: largest height {b_max} is below g M",
            below,
        )


def entering_interval(l0: int, d: int) -> tuple[int, int]:
    """Return the least and largest B' a seed of l0 bits can have at plateau d."""
    ln2 = arb(2).log()
    total = 6 * arb(3).log() / ln2 - ((3**6).bit_length() - 1 - 2)
    for dd in range(7, d):
        add = dd * arb(3).log() / ln2 - ((3**dd).bit_length() - 1 - 2) - arb(1) / 2
        total += (1 << (dd - 6)) * add
    eps = arb(4) / (arb(2) ** l0 * ln2)
    low = (l0 + total - 2).floor().unique_fmpz()
    high = (l0 + total + eps).floor().unique_fmpz()
    if low is None or high is None:
        raise ArithmeticError("entering interval not certified")
    return int(low) + 1, int(high) + 1


def check_lists(checker: Checker) -> None:
    """Run check 7."""
    for l0 in LISTS:
        good = []
        for d in range(9, 61):
            plat = Plateau(d, Fraction(1, 2), Fraction(1))
            low, high = entering_interval(l0, d)
            if all(plat.hypotheses_fast(bp)[0] for bp in range(low, high + 1)):
                good.append(d)
        checker.check(
            f"7. seeds of {l0} bits: the card's {len(LISTS[l0])} depths",
            LISTS[l0] == good,
            f"computed {good}",
        )


def check_control(checker: Checker) -> None:
    """Run check 8."""
    bad = 0
    for d in range(12, 61):
        big_m = 1 << (d - 6)
        plat = Plateau(d, Fraction(1, 2), Fraction(big_m, 4))
        bad += plat.admissible_fast(9, 0)
    checker.check(
        "8. control: spread M/4 leaves window 0 inadmissible at 9 bits, d = 12..60",
        bad == 0,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    check_recursion(checker)
    check_lemma_g(checker)
    check_cases(checker, QUICK_CASE_DEPTHS if args.quick else CASE_DEPTHS)
    check_thresholds(checker, args.quick)
    check_true_orbits(checker)
    check_table(checker, args.quick)
    check_lists(checker)
    check_control(checker)
    checker.check(
        "9. every comparison of balls was decided",
        UNDECIDED[0] == 0,
        f"{UNDECIDED[0]} undecided",
    )
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
