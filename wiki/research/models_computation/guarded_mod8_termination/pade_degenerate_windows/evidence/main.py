#!/usr/bin/env python3
"""Exact checks for the Pade-degenerate windows of the two-block 8/9 model.

Model. Letters w_1, w_2, ... in {0, 1}, t = 8/9, g_1 = 1 and
g_(i+1) = g_i t^(w_i). A window of 3r - 1 letters gives the terms g_1..g_3r.
It is degenerate at level r when a nonzero Q of degree at most r has
sum_k Q_k g_(j-k) = 0 for r + 1 <= j <= 3r. Its least pair degree is the
least d for which a nonzero Q of degree at most d has these sums zero for
d + 1 <= j <= 3r. Terms are scaled to the integers 8^(s_m) 9^(S - s_m), so
every equation, rank and comparison below is exact (integers, Fractions,
flint). Decimal figures are checked as exact enclosures.

Checks:

1. The 62-letter window W21 at level 21. The closed form
   Q21 = (9 + 8X^2)(9^3 - 8^3 X^6)(9^5 - 8^5 X^10) equals, up to sign, the
   primitive kernel vector found by exact elimination; it solves every
   equation for 21 <= j <= 63; the least pair degree is 20, with a
   one-dimensional kernel; the level-21 matrix has rank 20 of 22 columns; the
   longest repeated factor has length 10. Controls: a seeded random 62-letter
   word has rank 22, and Q21 fails on W21 with any one of letters 4..62
   changed (letters 1..3 lie outside the stretch and are free).
2. Balanced codes. The Morse linearization of G and the affine dependence on
   the coded word for two balanced codes, with an unbalanced code as a
   control that is not affine; W21 is a Morse coding whose last 30 coded
   letters obey (1 + Y)(1 - Y^3)(1 - Y^5) and whose first does not; the same
   Q21 shape works for t = 3/4; the semigroup reading of W21. The family
   windows at r = 29 (periods 4, 5), r = 44 (periods 5, 7) and r = 508
   (periods 61, 67): explicit patterns, the closed-form vector solves every
   equation, least pair degrees 28, 44, 508, longest repeats 14, 14, 34; the
   level-29 window is a prefix of a periodic word whose minimal recurrence is
   its least pair; the infinite coded words of periods (5, 7) and (61, 67)
   have least periods 140 and 16348. Control: the (5, 7) patterns interleaved
   without the code give a window of full rank at level 44, on which the
   vector fails.
3. Census (exhaustive). Counting forces a repeated factor of length ceil(r/2)
   in every window for 2 <= r <= 8 but not for r = 1 or 9 <= r <= 13, where
   a repeat-free window is exhibited. Both moduli used are prime (Miller-Rabin
   with twelve bases, deterministic in this range). Brute force at r = 3, 4, 5
   with exact ranks and an exact Berlekamp-Massey test: the two forms of
   degeneracy agree on every window, and the (base, shift) counts equal those
   of the walk below. A
   depth-first walk modulo the prime 1073741789 visits every window whose
   exact form is degenerate (a rational kernel vector stays a kernel vector
   modulo any prime). Full walk: every level r <= 12, each degenerate
   (base, shift) pair has a repeated factor of length ceil(r/2); counts are
   pinned. Repeat-free walk at r = 13: no degenerate base. Morse-coded
   repeat-free walks, both phases, 14 <= r <= 20: none; r = 21, phase 0:
   twelve bases, each confirmed degenerate exactly, W21 among them. Control:
   the counts at r = 3, 4, 5 and a witness the walk must recover (W21).
4. Structural facts. The transfer identity c = 9 A_(v-1) - 8 X^(l_v) A_v
   with integral A_v, deg A_v = p - l_v, A_v(0) = c_0/9 and leading
   coefficient -c_p/8, on four periodic words and on W21, by exact division
   by 9T - 8; 9 | c_0, 8 | c_p and gaps at most p; A_v(1) = c(1) recorded as
   computed. Periodic words: on every primitive period word of length at
   most 12, the minimal recurrence c has b/gcd(k, b) <= p <= b,
   c_0 = +-9^(pk/b) and |c|_1 <= 9^(pk/b) 2^p; 1 + log2 9 is about 4.17.
5. Persistence. The unique recurrence of W21 predicts the next ratio 10/9;
   the residue-class window (moduli 5, 7) is degenerate at r = 22 with least
   pair degree 22 and predicts 7/9.
6. Shadow data. The constant 9/(8(1 - X0)) of hypothesis (a), and the two
   inequalities showing that the trivial bound 3^(-11r) cannot give (a). For
   W21 and the r = 29 window, with the two blocks before the window both 0:
   log2 |Q|_1, the budget, |Q(X0)|/|Q|_1 against the threshold of (a), and
   the shadow z*; z* is negative for all four choices of the two blocks
   before the window.

Run from the repository root:

    uv run --no-sync python \
        wiki/research/models_computation/guarded_mod8_termination/pade_degenerate_windows/evidence/main.py

Runtime: about three and a half minutes for the full run, almost all of it
the census; about ten seconds with --quick. The quick run walks levels
r <= 9 fully, r = 10 repeat-free and Morse-coded levels 14 <= r <= 16, and
checks periodic words of length at most 9. It does not cover the census at
11 <= r <= 13, the Morse-coded levels 17 <= r <= 21 (so not the census
recovery of W21), or periodic words of length 10 to 12.
"""

import random
import sys
from fractions import Fraction
from math import gcd
from operator import mul

from flint import fmpq_poly, fmpz_mat, nmod_mat

from tools import Checker, evidence_parser

# the counterexample window at level 21 and the family window at level 29
W21 = "01011010101010011010100110011010010110011001010110010101010110"
W29 = (
    "10011010011001101010100101100110101010100101011010101010011001"
    "011010101001100110100110"
)
# explicit period patterns of the family windows at levels 44 and 508
PATTERNS_44 = ("10011", "0000101")
PATTERNS_508 = (
    "0011101001001000000011101011100001001100100011010110001100001",
    "0010010100100010010011110111010000100001010010101100011101100001011",
)
# periodic words for the transfer identity: (period word, order)
PERIODIC = (("0010110", 7), ("00101101", 6), ("001010110101", 8), ("00101010101101010101", 12))
# census prime, walk counts of degenerate (base, shift) pairs per level
CENSUS_PRIME = 1073741789
WALK_COUNTS = (2, 8, 26, 74, 200, 514, 1268, 3020, 7076, 16258, 36668, 81740)
# full and quick ranges: full walk, repeat-free level, Morse levels, periods
FULL = {"walk": 12, "nonrep": 13, "morse": range(14, 21), "morse21": True, "period": 12}
QUICK = {"walk": 9, "nonrep": 10, "morse": range(14, 17), "morse21": False, "period": 9}
# a modulus for rank lower bounds of the largest matrices
RANK_PRIME = (1 << 61) - 1
SEED = 1206
X0 = Fraction(2**17, 3**11)
TQ = Fraction(8, 9)


def word(text: str) -> list[int]:
    """Return the letters of a 0/1 string."""
    return [int(ch) for ch in text]


def scaled_terms(letters: list[int], num: int = 8, den: int = 9) -> list[int]:
    """Return integers proportional to g_1..g_(n+1) for ratio t = num/den.

    Entry m - 1 is num^(s_m) den^(S - s_m), with s_m the number of ones
    among w_1..w_(m-1) and S the total number of ones.
    """
    prefix = [0]
    for letter in letters:
        prefix.append(prefix[-1] + letter)
    total = prefix[-1]
    return [num**s * den ** (total - s) for s in prefix]


def pade_rows(terms: list[int], d: int, top: int) -> list[list[int]]:
    """Return the rows j = d+1..top, columns k = 0..d, entries g_(j-k)."""
    return [[terms[j - k - 1] for k in range(d + 1)] for j in range(d + 1, top + 1)]


def solves(q: list[int], terms: list[int], lo: int, hi: int) -> bool:
    """Return whether sum_k q_k g_(j-k) = 0 for every lo <= j <= hi."""
    support = [(k, x) for k, x in enumerate(q) if x]
    return all(sum(x * terms[j - k - 1] for k, x in support) == 0 for j in range(lo, hi + 1))


def primitive(vector: list[int]) -> list[int]:
    """Return the vector divided by the gcd of its entries, signs kept."""
    g = 0
    for x in vector:
        g = gcd(g, x)
    return [x // g for x in vector]


def same_up_to_sign(a: list[int], b: list[int]) -> bool:
    """Return whether a = b or a = -b."""
    return a in (b, [-x for x in b])


def integer_coeffs(poly: fmpq_poly) -> list[int]:
    """Return the primitive integer coefficient list proportional to a rational polynomial."""
    coeffs = [Fraction(int(x.p), int(x.q)) for x in poly.coeffs()]
    lcm = 1
    for x in coeffs:
        lcm = lcm * x.denominator // gcd(lcm, x.denominator)
    return primitive([int(x * lcm) for x in coeffs])


def divides(divisor: list[int], dividend: list[int]) -> bool:
    """Return whether one integer polynomial divides another over Q."""
    return fmpq_poly(dividend) % fmpq_poly(divisor) == 0


def least_pair(letters: list[int], r: int) -> tuple[int, int, list[int]] | None:
    """Return (least pair degree d <= r, kernel dimension, primitive kernel vector)."""
    terms = scaled_terms(letters)
    top = len(terms)
    for d in range(r + 1):
        matrix = fmpz_mat(pade_rows(terms, d, top))
        if matrix.rank() < d + 1:
            basis, nullity = matrix.nullspace()
            return d, nullity, primitive([int(basis[i, 0]) for i in range(d + 1)])
    return None


def rank_mod(letters: list[int], d: int) -> int:
    """Return the rank modulo RANK_PRIME of the degree-d Pade system of the window."""
    terms = [x % RANK_PRIME for x in scaled_terms(letters)]
    return nmod_mat(pade_rows(terms, d, len(terms)), RANK_PRIME).rank()


def has_repeat(text: str, length: int) -> bool:
    """Return whether some factor of the given length occurs at two positions."""
    seen = set()
    for i in range(len(text) - length + 1):
        factor = text[i : i + length]
        if factor in seen:
            return True
        seen.add(factor)
    return False


def longest_repeat(text: str) -> int:
    """Return the length of the longest factor occurring at two positions."""
    best = 0
    while best + 1 < len(text) and has_repeat(text, best + 1):
        best += 1
    return best


def morse(e: list[int]) -> list[int]:
    """Return the Morse coding 0 -> 01, 1 -> 10."""
    out = []
    for x in e:
        out += [x, 1 - x]
    return out


def interleave(patterns: tuple[str, ...], n: int) -> list[int]:
    """Return n letters taking the patterns in turn, each read periodically."""
    g = len(patterns)
    return [int(patterns[i % g][(i // g) % len(patterns[i % g])]) for i in range(n)]


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    """Return the product of two coefficient lists."""
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def in_x(b_coeffs: list[int], num: int = 8, den: int = 9) -> list[int]:
    """Return den^q B((num/den) X^2) as integer coefficients in X, q = deg B."""
    q = len(b_coeffs) - 1
    out = [0] * (2 * q + 1)
    for i, x in enumerate(b_coeffs):
        out[2 * i] = x * num**i * den ** (q - i)
    return out


def family_b(n1: int, n2: int) -> list[int]:
    """Return B(Y) = (1 - Y^(2 n1))(1 + Y^2 + ... + Y^(2 n2 - 2))."""
    left = [1] + [0] * (2 * n1 - 1) + [-1]
    right = [0] * (2 * n2 - 1)
    for i in range(n2):
        right[2 * i] = 1
    return poly_mul(left, right)


def within(value: Fraction, center: Fraction, half: Fraction) -> bool:
    """Return whether |value - center| <= half."""
    return abs(value - center) <= half


def log2_between(value: Fraction, lo: Fraction, hi: Fraction) -> bool:
    """Return whether 2^lo < value < 2^hi, by exact integer powers."""
    value = Fraction(value)

    def above(bound: Fraction) -> bool:
        # value > 2^(a/b) iff value^b > 2^a
        a, b = bound.numerator, bound.denominator
        return value**b > Fraction(2) ** a

    return above(Fraction(lo)) and not above(Fraction(hi))


def check_w21(checker: Checker) -> list[int]:
    """Run check 1 and return Q21."""
    print("1. The 62-letter window at level 21")
    letters = word(W21)
    terms = scaled_terms(letters)
    q21 = poly_mul(poly_mul([9, 0, 8], [729, 0, 0, 0, 0, 0, -512]), [59049] + [0] * 9 + [-32768])
    pair = least_pair(letters, 21)
    checker.check("W21 has 62 = 3*21 - 1 letters", len(letters) == 62)
    checker.check(
        "least pair degree 20, kernel dimension 1, kernel vector equal to the closed form Q21",
        pair is not None and pair[:2] == (20, 1) and same_up_to_sign(pair[2], q21 + [0, 0]),
    )
    checker.check("Q21 solves every equation 21 <= j <= 63 (contains the level-21 range)", solves(q21, terms, 21, 63))
    level = fmpz_mat(pade_rows(terms, 21, 63))
    checker.check("level-21 matrix: 42 rows, rank 20 of 22 columns", (level.nrows(), level.rank()) == (42, 20))
    checker.check(
        "longest repeated factor of W21 has length 10 (Lemma D needs 11)",
        longest_repeat(W21) == 10 and has_repeat(W21, 10) and not has_repeat(W21, 11),
    )
    checker.check("|Q21|_1 = 17 * 1241 * 91817", sum(abs(x) for x in q21) == 17 * 1241 * 91817)
    rng = random.Random(SEED)
    control = [rng.randint(0, 1) for _ in range(62)]
    control_rank = fmpz_mat(pade_rows(scaled_terms(control), 21, 63)).rank()
    checker.check("control: a seeded random 62-letter word has rank 22 (not degenerate)", control_rank == 22)
    # letters 1..3 only rescale the terms g_4..g_63 that the equations use
    kept = []
    for i in range(62):
        changed = letters[:]
        changed[i] = 1 - changed[i]
        if solves(q21, scaled_terms(changed), 22, 63):
            kept.append(i + 1)
    checker.check(
        "control: Q21 fails on W21 with any one of letters 4..62 changed; letters 1..3 are free",
        kept == [1, 2, 3],
    )
    return q21


def check_codes(checker: Checker, q21: list[int]) -> None:
    """Run check 2."""
    print("2. Balanced codes and the family windows")
    rng = random.Random(SEED + 1)
    # Morse linearization: g_(2j+1) = t^j and g_(2j+2) = t^j (1 + (t - 1) e_j)
    good = True
    for n in (1, 5, 31, 80):
        e = [rng.randint(0, 1) for _ in range(n)]
        g = [Fraction(1)]
        for x in morse(e):
            g.append(g[-1] * (TQ if x else 1))
        good &= all(g[2 * j] == TQ**j for j in range(n + 1))
        good &= all(g[2 * j + 1] == TQ**j * (1 + (TQ - 1) * e[j]) for j in range(n))
    checker.check("Morse linearization of G on random coded words of 1, 5, 31, 80 letters", good)

    def coded_terms(code: tuple[str, str], e: list[int]) -> list[Fraction]:
        g = [Fraction(1)]
        for x in e:
            for ch in code[x]:
                g.append(g[-1] * (TQ if ch == "1" else 1))
        return g

    def affine(code: tuple[str, str], n: int) -> bool:
        zero = coded_terms(code, [0] * n)
        units = []
        for j in range(n):
            e = [0] * n
            e[j] = 1
            units.append([a - b for a, b in zip(coded_terms(code, e), zero)])
        for _ in range(20):
            e = [rng.randint(0, 1) for _ in range(n)]
            predicted = [zero[m] + sum(units[j][m] for j in range(n) if e[j]) for m in range(len(zero))]
            if coded_terms(code, e) != predicted:
                return False
        return True

    checker.check(
        "terms are affine in the coded word for the balanced codes (01, 10) and (0011, 0101)",
        affine(("01", "10"), 12) and affine(("0011", "0101"), 12),
    )
    checker.check("control: the unbalanced code (01, 11) is not affine", not affine(("01", "11"), 12))
    # W21 is a Morse coding; its last 30 coded letters obey B21, the first does not
    pairs = [W21[2 * i : 2 * i + 2] for i in range(31)]
    e = [1 if p == "10" else 0 for p in pairs]
    b21 = poly_mul(poly_mul([1, 1], [1, 0, 0, -1]), [1, 0, 0, 0, 0, -1])

    def b21_sum(i: int) -> int:
        return sum(b21[k] * e[i - k] for k in range(10))

    checker.check(
        "W21 is the Morse coding of e = 0011111011101011001010001000001",
        set(pairs) <= {"01", "10"} and "".join(map(str, e)) == "0011111011101011001010001000001",
    )
    checker.check(
        "B21(Y) = (1 + Y)(1 - Y^3)(1 - Y^5) annihilates e at 10 <= i <= 30, not at i = 9",
        all(b21_sum(i) == 0 for i in range(10, 31)) and b21_sum(9) != 0,
    )
    checker.check("Q21 is 9^9 B21(t X^2)", q21 == in_x(b21))
    checker.check(
        "the same shape works for t = 3/4: 4^9 B21(3X^2/4) solves j = 21..63 on W21",
        solves(in_x(b21, 3, 4), scaled_terms(word(W21), 3, 4), 21, 63),
    )
    semigroup = {6 * a + 10 * b + 15 * c for a in range(6) for b in range(4) for c in range(3)}
    checker.check(
        "e_(30-i) = [i in <6, 10, 15>] for 0 <= i <= 29",
        all(e[30 - i] == (i in semigroup) for i in range(30)),
    )
    # family windows
    letters29 = word(W29)
    b29 = poly_mul([1, 0, 0, 0, 1], [1] + [0] * 9 + [-1])
    q29 = in_x(b29)
    e29 = interleave(("1100", "01111"), 200)
    product = [sum(b29[k] * e29[i - k] for k in range(len(b29)) if i >= k) for i in range(200)]
    checker.check(
        "B = (1 + Y^4)(1 - Y^10) has B(1) = 0, and B E is a polynomial of degree 13"
        " for the interleaving of 1100 and 01111 (coefficients to index 199)",
        sum(b29) == 0 and product[13] != 0 and not any(product[14:]),
    )
    pair29 = least_pair(letters29, 29)
    checker.check(
        "W29 is the first 86 letters of the Morse coding of the interleaving of 1100 and 01111",
        letters29 == morse(interleave(("1100", "01111"), 43)),
    )
    checker.check(
        "W29: 9^14 B(tX^2), B = (1 + Y^4)(1 - Y^10), is the kernel vector at least pair degree 28",
        pair29 is not None and pair29[:2] == (28, 1) and same_up_to_sign(pair29[2], q29)
        and solves(q29, scaled_terms(letters29), 29, 87),
    )
    checker.check(
        "W29: longest repeated factor 14 (Lemma D needs 15)",
        longest_repeat(W29) == 14,
    )
    # the infinite coded word repeats after 80 letters with 40 ones
    cycle = morse(interleave(("1100", "01111"), 40))
    numerator = fmpq_poly(scaled_terms(cycle)[:80])
    denominator = fmpq_poly([9**40] + [0] * 79 + [-(8**40)])
    checker.check(
        "W29 is a prefix of a periodic word of the model whose minimal recurrence is 9^14 B(tX^2)",
        letters29 == (cycle + cycle)[:86]
        and same_up_to_sign(integer_coeffs(denominator // numerator.gcd(denominator)), q29),
    )
    for (n1, n2), patterns, repeat in (((5, 7), PATTERNS_44, 14), ((61, 67), PATTERNS_508, 34)):
        r = 4 * (n1 + n2) - 4
        size = 3 * r - 1
        letters = morse(interleave(patterns, (size + 1) // 2))[:size]
        q = in_x(family_b(n1, n2))
        text = "".join(map(str, letters))
        checker.check(
            f"periods ({n1}, {n2}): patterns of lengths {len(patterns[0])}, {len(patterns[1])};"
            f" the closed-form vector of degree {r} solves all {2 * r} equations of level {r}",
            tuple(map(len, patterns)) == (n1, n2) and len(q) - 1 == r and solves(q, scaled_terms(letters), r + 1, 3 * r),
        )
        checker.check(
            f"periods ({n1}, {n2}): least pair degree {r} (full rank {r} modulo a prime at degree {r - 1})",
            rank_mod(letters, r - 1) == r,
        )
        checker.check(
            f"periods ({n1}, {n2}): longest repeated factor {repeat} (Lemma D needs {(r + 1) // 2})",
            longest_repeat(text) == repeat,
        )
        # least period of the infinite coded word, which repeats after 4 n1 n2 letters
        period = 4 * n1 * n2
        cycle = morse(interleave(patterns, period // 2))
        least = next(
            s for s in range(1, period + 1)
            if period % s == 0 and all(cycle[i] == cycle[(i + s) % period] for i in range(period))
        )
        checker.check(f"periods ({n1}, {n2}): the infinite coded word has least period {period}", least == period)
        if n1 == 5:
            # the same patterns interleaved directly, without the balanced code
            direct = interleave(patterns, size)
            terms = [x % RANK_PRIME for x in scaled_terms(direct)]
            direct_rank = nmod_mat(pade_rows(terms, r, 3 * r), RANK_PRIME).rank()
            checker.check(
                "control: the same patterns interleaved without the code give a window of full rank 45"
                " at level 44 (not degenerate), and the vector fails on it",
                direct_rank == r + 1 and not solves(q, scaled_terms(direct), r + 1, 3 * r),
            )


def linear_complexity(seq: list[Fraction]) -> int:
    """Return the linear complexity of a finite sequence over Q (Berlekamp-Massey)."""
    c, b_poly = [Fraction(1)], [Fraction(1)]
    length, shift, last = 0, 1, Fraction(1)
    for n, value in enumerate(seq):
        d = value + sum(c[i] * seq[n - i] for i in range(1, min(length, len(c) - 1) + 1))
        if d == 0:
            shift += 1
            continue
        old = c[:]
        c = c + [Fraction(0)] * max(0, len(b_poly) + shift - len(c))
        for i, x in enumerate(b_poly):
            c[i + shift] -= d / last * x
        if 2 * length <= n:
            length, b_poly, last, shift = n + 1 - length, old, d, 1
        else:
            shift += 1
    return length


def rational_terms(letters: list[int]) -> list[Fraction]:
    """Return g_1..g_(n+1) as Fractions."""
    g = [Fraction(1)]
    for x in letters:
        g.append(g[-1] * (TQ if x else 1))
    return g


def census_walk(top: int, nonrep: int | None, phase: int | None) -> dict:
    """Walk words keeping the Berlekamp-Massey state modulo CENSUS_PRIME.

    With nonrep None: every word whose term prefixes have complexity at most
    top, to 3 top terms; for each level r <= top count the degenerate
    (base, shift) pairs and those bases without a repeated factor of length
    ceil(r/2). With nonrep = r: only words without a repeated factor of
    length ceil(r/2), complexity at most r, and the Morse pairing of the
    given phase when phase is not None; list every degenerate base.
    """
    prime = CENSUS_PRIME
    ratio = 8 * pow(9, -1, prime) % prime
    level = nonrep if nonrep is not None else top
    depth = 3 * level
    span = (level + 1) // 2
    mask = (1 << span) - 1
    counts = [0] * (top + 1)
    bare = [0] * (top + 1)
    found = []
    seen = set()
    nodes = [0]

    def repeated(code: int, nlet: int, length: int) -> bool:
        if nlet - length + 1 <= 1:
            return False
        window_mask = (1 << length) - 1
        factors = set()
        for i in range(nlet - length + 1):
            f = (code >> i) & window_mask
            if f in factors:
                return True
            factors.add(f)
        return False

    def visit(n: int, rs: list[int], c: list[int], b: list[int], length: int, m: int, last: int, code: int) -> None:
        # n terms processed; rs holds them newest first; the new letter is letter n
        for bit in (0, 1):
            # in a Morse-coded walk the second letter of each pair differs from the first
            if (phase is not None) and (n > phase) and ((n - phase) % 2 == 0) and (bit == ((code >> (n - 2)) & 1)):
                continue
            code2 = code | (bit << (n - 1))
            factor = None
            if (nonrep is not None) and (n >= span):
                factor = (code2 >> (n - span)) & mask
                if factor in seen:
                    continue
            nodes[0] += 1
            value = rs[0] * ratio % prime if bit else rs[0]
            rs2 = [value] + rs
            d = sum(map(mul, c, rs2)) % prime
            if d == 0:
                c2, b2, length2, m2, last2 = c, b, length, m + 1, last
            else:
                size = max(len(c), m + len(b))
                t_poly = [last * x % prime for x in c] + [0] * (size - len(c))
                for i, x in enumerate(b):
                    t_poly[i + m] = (t_poly[i + m] - d * x) % prime
                if 2 * length <= n:
                    length2 = n + 1 - length
                    if length2 > level:
                        continue
                    c2, b2, m2, last2 = t_poly, c, 1, d
                else:
                    c2, b2, length2, m2, last2 = t_poly, b, length, m + 1, last
            nt = n + 1
            if nonrep is None:
                if 3 * length2 <= nt:
                    for r in range((nt + 2) // 3, min(top, (nt - length2) // 2) + 1):
                        counts[r] += 1
                        if not repeated(code2, n, (r + 1) // 2):
                            bare[r] += 1
            elif 2 * nonrep + length2 <= nt <= 3 * nonrep:
                found.append((code2, n, 3 * nonrep - nt))
            if nt < depth:
                if factor is not None:
                    seen.add(factor)
                visit(nt, rs2, c2, b2, length2, m2, last2, code2)
                if factor is not None:
                    seen.discard(factor)

    # after the first term g_1 = 1 the connection polynomial is 1 - X
    visit(1, [1], [1, prime - 1], [1], 1, 1, 1, 0)
    return {"counts": counts, "bare": bare, "found": found, "nodes": nodes[0]}


def decode(code: int, nlet: int) -> str:
    """Return the letters of a walk code."""
    return "".join("1" if (code >> i) & 1 else "0" for i in range(nlet))


def repeat_free(length: int, span: int) -> str | None:
    """Return a 0/1 word of the given length with no repeated factor of length span."""
    letters = []
    factors = set()

    def extend() -> bool:
        if len(letters) == length:
            return True
        for bit in (0, 1):
            letters.append(bit)
            factor = tuple(letters[-span:]) if len(letters) >= span else None
            if (factor is None) or (factor not in factors):
                if factor is not None:
                    factors.add(factor)
                if extend():
                    return True
                if factor is not None:
                    factors.discard(factor)
            letters.pop()
        return False

    return "".join(map(str, letters)) if extend() else None


def is_prime(n: int) -> bool:
    """Return whether n < 3.3 * 10^24 is prime (Miller-Rabin with the first twelve prime bases)."""
    bases = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    if n < 2:
        return False
    for p in bases:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def check_census(checker: Checker, ranges: dict) -> None:
    """Run check 3."""
    print("3. Census of degenerate windows")
    checker.check(
        "the census modulus 1073741789 and the rank modulus 2^61 - 1 are prime",
        is_prime(CENSUS_PRIME) and is_prime(RANK_PRIME) and not is_prime(CENSUS_PRIME + 2),
    )
    # for 2 <= r <= 8 counting forces the repeat; at r = 1 and from r = 9 on it does not
    forced = all(3 * r - (r + 1) // 2 > 2 ** ((r + 1) // 2) for r in range(2, 9))
    witnesses = [repeat_free(3 * r - 1, (r + 1) // 2) for r in (1, *range(9, 14))]
    checker.check(
        "2 <= r <= 8: every window has a repeated factor of length ceil(r/2) by counting;"
        " r = 1 and 9 <= r <= 13: some window has none",
        forced and all(
            w is not None and not has_repeat(w, (r + 1) // 2) for r, w in zip((1, *range(9, 14)), witnesses)
        ),
    )
    # brute force with exact arithmetic at r = 3, 4, 5
    exact_pairs = {}
    mismatches = 0
    for r in (3, 4, 5):
        for code in range(1 << (3 * r - 1)):
            letters = [(code >> i) & 1 for i in range(3 * r - 1)]
            by_rank = fmpz_mat(pade_rows(scaled_terms(letters), r, 3 * r)).rank() <= r
            g = rational_terms(letters)
            by_complexity = any(linear_complexity(g[: 3 * r - a]) <= r - a for a in range(r))
            mismatches += by_rank != by_complexity
        pairs = 0
        for a in range(r):
            for code in range(1 << (3 * r - a - 1)):
                letters = [(code >> i) & 1 for i in range(3 * r - a - 1)]
                pairs += linear_complexity(rational_terms(letters)) <= r - a
        exact_pairs[r] = pairs
    checker.check(
        "r = 3, 4, 5, every window: rank at most r iff some shift a has complexity at most r - a",
        mismatches == 0,
        f"{mismatches} disagreements",
    )
    walk = census_walk(ranges["walk"], None, None)
    checker.check(
        "exact (base, shift) counts at r = 3, 4, 5 equal the walk's counts 26, 74, 200",
        [exact_pairs[r] for r in (3, 4, 5)] == [walk["counts"][r] for r in (3, 4, 5)] == [26, 74, 200],
    )
    top = ranges["walk"]
    checker.check(
        f"walk to level {top} ({walk['nodes']} nodes): counts per level"
        f" {', '.join(map(str, walk['counts'][1:]))} match the pinned counts",
        walk["counts"][1:] == list(WALK_COUNTS[:top]),
    )
    checker.check(
        f"every degenerate (base, shift) pair at r <= {top} has a repeated factor of length ceil(r/2)",
        not any(walk["bare"]),
    )
    level = ranges["nonrep"]
    free = census_walk(level, level, None)
    checker.check(
        f"r = {level}: no degenerate base without a repeated factor of length {(level + 1) // 2}"
        f" ({free['nodes']} nodes)",
        not free["found"],
    )
    empty = True
    nodes = 0
    for r in ranges["morse"]:
        for phase in (0, 1):
            result = census_walk(r, r, phase)
            empty &= not result["found"]
            nodes += result["nodes"]
    span = ranges["morse"]
    checker.check(
        f"Morse-coded windows, both phases, {span[0]} <= r <= {span[-1]}: no degenerate base"
        f" without a repeated factor of length ceil(r/2) ({nodes} nodes)",
        empty,
    )
    if ranges["morse21"]:
        result = census_walk(21, 21, 0)
        bases = [(decode(code, nlet), a) for code, nlet, a in result["found"]]
        exact = all(
            linear_complexity(rational_terms(word(text))) <= 21 - a and not has_repeat(text, 11)
            for text, a in bases
        )
        checker.check(
            f"Morse-coded windows, phase 0, r = 21 ({result['nodes']} nodes): twelve degenerate bases"
            " without a repeated factor of length 11, each confirmed exactly, W21 among them",
            len(bases) == 12 and exact and (W21, 0) in bases,
        )


def divide_by_root(poly: list[int]) -> list[Fraction] | None:
    """Return D with poly(T) = (9T - 8) D(T), or None when 8/9 is not a root."""
    # synthetic division by T - 8/9 from the top, then by 9
    quotient = []
    carry = Fraction(0)
    for x in reversed(poly):
        carry = carry * TQ + x
        quotient.append(carry)
    remainder = quotient.pop()
    if remainder != 0:
        return None
    return [x / 9 for x in reversed(quotient)]


def transfer(c: list[int], letters: list[int], start: int) -> dict:
    """Check the transfer identity for c on the stretch of terms start..end.

    c is primitive with c_0 c_p != 0 and its recurrence holds at every
    j in [start + p, end], end the last term index. Returns counts.
    """
    p = len(c) - 1
    end = len(letters) + 1
    ones = [i + 2 for i, x in enumerate(letters) if x]
    valid = range(start + p + 1, end + 1)
    d_rows = {}
    integral = True
    for j in valid:
        r_poly = [0] * (len(ones) + 1)
        for v, n in enumerate(ones, start=1):
            if 0 <= j - n <= p:
                r_poly[v] = c[j - n]
        quotient = divide_by_root(r_poly)
        if quotient is None:
            return {"tested": 0, "bad": 1, "values": set(), "gaps": False}
        integral &= all(x.denominator == 1 for x in quotient)
        d_rows[j] = quotient + [Fraction(0)]

    def a_poly(v: int) -> list[Fraction]:
        # A_v(X) = sum_j d_(j,v) X^(j - n_(v+1)), v counted from 1
        base = ones[v]
        coeffs = [Fraction(0)] * (end - base + 1)
        for j, row in d_rows.items():
            if (j >= base) and row[v]:
                coeffs[j - base] = row[v]
            elif row[v]:
                return []
        while coeffs and coeffs[-1] == 0:
            coeffs.pop()
        return coeffs

    tested = bad = 0
    values = set()
    gaps = True
    for v in range(2, len(ones)):
        n_v = ones[v - 1]
        if not (n_v in valid and n_v + p in valid):
            continue
        gap = ones[v] - n_v
        prev, cur = a_poly(v - 1), a_poly(v)
        lhs = [Fraction(0)] * (p + 1)
        ok = bool(prev) and bool(cur) and (len(cur) - 1 == p - gap)
        if ok:
            for i, x in enumerate(prev):
                lhs[i] += 9 * x
            for i, x in enumerate(cur):
                lhs[i + gap] -= 8 * x
            ok = lhs == [Fraction(x) for x in c]
            ok &= (prev[0] == Fraction(c[0], 9)) and (cur[-1] == Fraction(-c[p], 8))
            values.add(sum(cur))
        gaps &= gap <= p
        tested += 1
        bad += not ok
    return {"tested": tested, "bad": bad + (not integral), "values": values, "gaps": gaps}


def check_structure(checker: Checker, q21: list[int], periods: int) -> None:
    """Run check 4."""
    print("4. Structural facts")
    for text, order in PERIODIC:
        b = len(text)
        k = text.count("1")
        letters = word(text) * 12
        pair = least_pair(letters, b)
        p, _, c = pair
        if c[0] < 0:
            c = [-x for x in c]
        result = transfer(c, letters, 1)
        target = [9**k] + [0] * (b - 1) + [-(8**k)]
        checker.check(
            f"period word {text}: order {order}, period {b}, {k} ones; c divides 9^{k} - 8^{k} X^{b};"
            f" c_0 = 9^(pk/b), 8 | c_p; transfer identity at {result['tested']} ones",
            p == order and c[-1] != 0 and divides(c, target) and (p * k) % b == 0
            and c[0] == 9 ** (p * k // b) and c[-1] % 8 == 0 and result["tested"] > 0
            and result["bad"] == 0 and result["gaps"] and result["values"] == {sum(c)},
        )
    # W21: c = Q21, of degree 18, whose recurrence holds on the terms g_3..g_63
    c21 = q21
    result = transfer(c21, word(W21), 3)
    checker.check(
        f"W21: transfer identity at {result['tested']} ones, 9 | c_0, 8 | c_p, gaps at most 18,"
        " A_v(1) = c(1) at every tested one",
        result["tested"] > 0 and result["bad"] == 0 and c21[0] % 9 == 0 and c21[-1] % 8 == 0
        and result["gaps"] and result["values"] == {sum(c21)},
    )
    # every primitive period word of length at most `periods`
    words = bad = shorter = 0
    for b in range(1, periods + 1):
        for code in range(1 << b):
            letters = [(code >> i) & 1 for i in range(b)]
            if any(b % s == 0 and letters == letters[s:] + letters[:s] for s in range(1, b)):
                continue
            k = sum(letters)
            # G = X N(X)/(9^k - 8^k X^b); its reduced denominator is the minimal recurrence
            numerator = fmpq_poly(scaled_terms(letters)[:b])
            denominator = fmpq_poly([9**k] + [0] * (b - 1) + [-(8**k)])
            coeffs = integer_coeffs(denominator // numerator.gcd(denominator))
            p = len(coeffs) - 1
            words += 1
            shorter += p < b
            ok = (b // gcd(k, b) <= p <= b) and ((p * k) % b == 0)
            ok = ok and abs(coeffs[0]) == 9 ** (p * k // b)
            ok = ok and sum(abs(x) for x in coeffs) ** b <= 9 ** (p * k) * 2 ** (p * b)
            bad += not ok
    checker.check(
        f"all {words} primitive period words of length at most {periods}: b/gcd(k, b) <= p <= b,"
        f" c_0 = +-9^(pk/b), |c|_1 <= 9^(pk/b) 2^p ({shorter} with p < b)",
        words > 0 and bad == 0 and shorter > 0,
    )
    checker.check(
        "1 + log2 9 lies within 0.005 of 4.17",
        log2_between(Fraction(9), Fraction(4165, 1000) - 1, Fraction(4175, 1000) - 1),
    )


def next_ratio(letters: list[int], q: list[int]) -> Fraction:
    """Return the ratio to the last term of the next term the recurrence q predicts."""
    g = rational_terms(letters)
    following = -sum(q[k] * g[len(g) - k] for k in range(1, len(q))) / q[0]
    return following / g[-1]


def check_persistence(checker: Checker, q21: list[int]) -> None:
    """Run check 5."""
    print("5. Recurrences that leave the model")
    checker.check("W21: its unique recurrence predicts the next ratio 10/9", next_ratio(word(W21), q21) == Fraction(10, 9))
    full = [(j % 5 == 1) + (j % 7 == 2) for j in range(105)]
    common = next(j for j in range(35) if full[j] == 2)
    e = full[common + 1 : common + 35]
    coded = morse(e)
    window = coded[len(coded) - 65 :]
    pair = least_pair(window, 22)
    checker.check(
        "residues 1 mod 5 and 2 mod 7 after their common point 16: 65 coded letters, least pair degree 22,"
        " kernel dimension 1, next ratio 7/9",
        max(e) <= 1 and pair is not None and pair[:2] == (22, 1) and pair[2][0] != 0
        and next_ratio(window, pair[2]) == Fraction(7, 9) and common == 16,
    )


def check_shadow(checker: Checker, q21: list[int]) -> None:
    """Run check 6."""
    print("6. Shadow data for hypothesis (a)")
    constant = Fraction(9, 8) / (1 - X0)
    checker.check("9/(8(1 - X0)) lies in (4.32, 4.33)", Fraction(432, 100) < constant < Fraction(433, 100))
    checker.check(
        "3^22 < 2^51 (so 3^(-11r) < X0^(3r)) and 9 X0/(8(1 - X0)) >= 1",
        3**22 < 2**51 and constant * X0 >= 1,
    )
    q29 = in_x(poly_mul([1, 0, 0, 0, 1], [1] + [0] * 9 + [-1]))
    # (window, level, vector, log2 |Q|_1, budget, |Q(X0)|/|Q|_1, z*)
    cases = (
        ("W21", W21, 21, q21 + [0, 0], "30.9", "298.7", "0.256", "-3.862"),
        ("W29", W29, 29, q29, "45.5", "414.1", "0.497", "-3.799"),
    )
    for name, text, r, q, height, budget, ratio, shadow in cases:
        letters = word(text)
        norm = sum(abs(x) for x in q)
        q_at = sum(x * X0**k for k, x in enumerate(q))
        n = 3 * r + 1
        holds_a = abs(q_at) > constant * X0**n * norm
        signs = []
        z_00 = None
        for e0, e1 in ((0, 0), (0, 1), (1, 0), (1, 1)):
            blocks = [e0, e1] + letters
            prefix = [0]
            for x in blocks:
                prefix.append(prefix[-1] + x)
            c = [TQ ** prefix[j + 1] for j in range(len(q))]
            p_at = sum(sum(q[k] * c[i - k] for k in range(i + 1)) * X0**i for i in range(len(q)))
            z = -Fraction(3, 2) * X0 * p_at / q_at
            signs.append(z < 0)
            if (e0, e1) == (0, 0):
                z_00 = z
                big = 51 * r + 3 * prefix[r + 2] - 1
                small = 22 * r + 2 * prefix[2 * r + 1]
                beta = Fraction(2**big, 3**small * (2 * r + 2))
        tenth = Fraction(1, 20)
        checker.check(
            f"{name}: log2 |Q|_1 within 0.05 of {height}, budget within 0.05 of {budget}"
            " (two blocks before the window both 0)",
            log2_between(Fraction(norm), Fraction(height) - tenth, Fraction(height) + tenth)
            and log2_between(beta, Fraction(budget) - tenth, Fraction(budget) + tenth),
        )
        checker.check(
            f"{name}: |Q(X0)|/|Q|_1 within 0.0005 of {ratio}; hypothesis (a) holds",
            within(abs(q_at) / norm, Fraction(ratio), Fraction(5, 10000)) and holds_a,
        )
        checker.check(
            f"{name}: z* within 0.0005 of {shadow} for blocks 0, 0; z* < 0 for all four choices of the two blocks",
            within(z_00, Fraction(shadow), Fraction(5, 10000)) and all(signs),
        )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split("\n")[0]).parse_args()
    ranges = QUICK if args.quick else FULL
    checker = Checker()
    q21 = check_w21(checker)
    check_codes(checker, q21)
    check_census(checker, ranges)
    check_structure(checker, q21, ranges["period"])
    check_persistence(checker, q21)
    check_shadow(checker, q21)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
