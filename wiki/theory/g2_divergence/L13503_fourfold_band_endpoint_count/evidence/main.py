#!/usr/bin/env python3
"""Exact checks for L13503 (endpoint count in fourfold bands at the long odd clock).

Notation: the odd map sends an odd z to (3z + 1) / 2^e with e = v2(3z + 1);
alpha = log2 3, d = 2 - alpha, h = 1 - d^2,
g = (1 - 2d) log2 6 + d log2 15, tau = (7/10) alpha - 1; for a real X the
clock is k = ceil((7/10) log2 X) and q = 3^k. In a band [L, 4L) the label
of z is b = 0 below 2L and 1 from 2L on, the toll is t = 2 - b, and
v = t z. Along a path a_i = e_i - b_i + b_(i+1) and A_i = a_0 + ... +
a_(i-1). Integer and Fraction arithmetic is exact. Logarithms enter only in
ball arithmetic (python-flint arb, 256 bits): a comparison counts only when
it holds for every real number in the balls.

Checks:

1. The constants of the proof, in ball arithmetic: h = (1 - 2d) + d alpha;
   4h - g in (1.2502, 1.2503); the two exponents 19h / (20 alpha) < 0.49614
   and (7/10) h - (19/20) (tau / alpha) (4h - g) < 0.49739; the limit of
   r/k lies in (0.0937, 0.0938) and 1/4 + 4 r/k < 2/3; and the size
   conditions of Lemma 8.2 of the proof page (the exponents of M, P, D,
   PD and of the decay of |w| / M).
2. The clock window of the method: the exponent at the clock kappa log2 X,
   kappa h - (19/20) (kappa - 1/alpha) (4h - g), is above 1/2 at
   kappa = 0.6927 and below it at 0.6928, and the four pieces end before
   2k/3 at kappa = 0.708 and not at 0.709.
3. The local counts: four tolls in {1, 2} with t1 + t2 = t3 + t4 number 6;
   the three states 00, 10, 11 of a pair have six distinct unordered sums,
   and their quadruples with equal sums number 15.
4. Every clean path in one band [X/4, X), X = 2^B, for even B from 14 to 24
   (14 and 16 with --quick), at the clock k: each advance a_i is 1 or 2,
   no two consecutive advances are 1, the labels are never 01 across an
   advance of 1, the affine identity holds, and v_k is the least residue
   modulo 3^k of the sum the proof names. The numbers of distinct
   endpoints are pinned and are below X^0.499.
5. Paths with exceptional edges at X = 2^16 in the bands [2048, 8192) and
   [16384, 65536), k = 12: the same identity and least residue across
   exits, a_i >= 0, the rise bound 4 * 8^j, and the exact form of the
   bound on 2^(A_i - A_s); the numbers of distinct endpoints with at most
   0, 1 and 2 exceptional edges are pinned, and one path with two
   exceptional edges that rises above X is pinned.
6. The table of the fixed schedule f_i = floor(log2(3^(i+1) / 2)) at
   B = 24, 28, 32 (24 with --quick): legal label strings, odd least
   residues in [2L, 4L), and endpoints that pass the backward replay.
7. The four pieces at X = 2^100 on that schedule, r = 6, in a model that
   pairs each position of advance 1 with the next (the proof's own p is 0
   on a piece of 6 positions): the integer
   energy of each piece equals 6^(r-2p) 15^p, the energy of the bins is
   at most that, and the largest fourfold count in one bin, to the
   fourth power, is at most the product of the four bin energies.
8. The pair (m, eps) = (40000, 10^-9) is admissible: both left sides of
   display (9.1) of the proof page are below 0.499.
9. The constant of the cycle clause: 4^0.998 / (3 ln 2) < 2.
10. Controls, each of which must fail the conclusion it is named for:
   - at X = 2^48 three true paths in the band [2^46, 2^48) give two pairs
     of strings in the piece [8, 11) with equal bin sums and different
     integer sums, and the bin energy of that piece, 156, exceeds
     6^(r-2p) 15^p = 90 when position 8 is paired with position 9 (the
     proof's own p is 0 on a piece of 3 positions): the energy bound holds
     only for large X;
   - at the short clock floor(log3(X/4)) the one band at X = 2^16 has 352
     clean endpoints, more than X^0.499;
   - the pair (40000, 2.5 * 10^-9) is not admissible: the second left
     side of display (9.1) is above 0.499;
   - a pair with all four states has 36 quadruples with equal sums, not
     15, and three tolls 1, 2, 4 give two different sums that agree
     modulo 3.

Usage, from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/main.py

The full run takes about three seconds; --quick takes under a second and uses
the shorter ranges named above. Dependencies: the repository environment
(python-flint). The program reads no input and writes no file. Exit status
0 means every check passed.

The claim is asymptotic and its threshold is not effective. No finite
computation tests it, and the first control shows that a step of its proof
is false at an explicit size. The checks confirm the identities, the local
counts, the constants and the objects counted; they accompany the proof and
do not replace it.
"""

from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction
from itertools import product

from flint import arb, ctx

from tools import Checker, evidence_parser

# clean one-band runs: exponent B, clock k, distinct endpoints
CLEAN_COUNTS = {
    14: (10, 33),
    16: (12, 45),
    18: (13, 82),
    20: (14, 247),
    22: (16, 296),
    24: (17, 801),
}
QUICK_CLEAN = (14, 16)
# the short clock at X = 2^16: floor(log3(X/4)) and its endpoint count
SHORT_CLOCK = (16, 8, 352)
# two bands at X = 2^16: lower edges, clock, endpoints by exceptional budget
TWO_BANDS = ((2048, 16384), 12, {0: 47, 1: 106, 2: 250})
PINNED_EXCURSION = (17895, 36283, 67949)
# the table of the fixed schedule: B -> (k, strings, odd residues, replayed)
TABLE = {
    24: (17, 8748, 278, 22),
    28: (20, 52488, 982, 69),
    32: (23, 314928, 3582, 186),
}
QUICK_TABLE = (24,)
# the four pieces at X = 2^100: integer energies and bin energies
PIECES_100 = ((8100, 5820), (3375, 2895), (8100, 5764), (3375, 3087))
# the finite failure at X = 2^48: starts, ends, labels at 8..10, C, bin
FAILURE_48 = (
    (106591132944889, 197357651520781, (0, 0, 0), 46, 15),
    (107144640137721, 198382491736463, (0, 0, 1), 38, 12),
    (105186503309817, 194756924815139, (1, 0, 0), 37, 12),
)
FAILURE_ENERGY = (156, 90)
# an admissible coding pair and one that the accounting rejects
CODING_PASS = (40000, Fraction(1, 10**9))
CODING_FAIL = (40000, Fraction(25, 10**10))


def odd_step(z: int) -> tuple[int, int]:
    """Return the next odd value after z and the exponent e = v2(3z + 1)."""
    n = 3 * z + 1
    e = (n & -n).bit_length() - 1
    return n >> e, e


def clock(bits: int) -> int:
    """Return ceil((7/10) * bits), the clock at X = 2^bits."""
    return -(-7 * bits // 10)


def label(z: int, edges: tuple[int, ...]) -> tuple[int, int]:
    """Return (band index or -1, label b) of z for bands [L, 4L)."""
    for index, low in enumerate(edges):
        if low <= z < 4 * low:
            return index, int(z >= 2 * low)
    return -1, 0


def path_data(z0: int, k: int, edges: tuple[int, ...]) -> dict:
    """Follow k odd steps from z0 and return the quantities of the proof."""
    values, exponents = [z0], []
    for _ in range(k):
        nxt, e = odd_step(values[-1])
        values.append(nxt)
        exponents.append(e)
    bands, labels = zip(*(label(z, edges) for z in values), strict=True)
    advances = [exponents[i] - labels[i] + labels[i + 1] for i in range(k)]
    sums = [0]
    for a in advances:
        sums.append(sums[-1] + a)
    bad = [i for i in range(k) if bands[i] < 0 or bands[i] != bands[i + 1]]
    return {
        'z': values,
        'e': exponents,
        'band': bands,
        'b': labels,
        'a': advances,
        'A': sums,
        'bad': bad,
    }


def identity_holds(data: dict, k: int) -> bool:
    """Check the affine identity and that v_k is the least residue."""
    z, b, cum = data['z'], data['b'], data['A']
    tolls = [2 - b[i] for i in range(k + 1)]
    tail = sum(3 ** (k - 1 - i) * (1 << cum[i]) * tolls[i] for i in range(k))
    v0, vk = tolls[0] * z[0], tolls[k] * z[k]
    q = 3**k
    residue = tail * pow(pow(2, cum[k], q), -1, q) % q
    return (1 << cum[k]) * vk == q * v0 + tail and residue == vk


def fixed_schedule(k: int) -> tuple[list[int], list[int]]:
    """Return the advances and their sums for f_i = floor(log2(3^(i+1)/2))."""
    floors = [(3 ** (i + 1)).bit_length() - 2 for i in range(k + 1)]
    advances = [floors[i + 1] - floors[i] for i in range(k)]
    sums = [f - floors[0] for f in floors]
    return advances, sums


# ------ checks


def check_constants(checker: Checker) -> dict:
    """Check the constants and exponents of the proof in ball arithmetic."""
    alpha = arb(3).log() / arb(2).log()
    d = 2 - alpha
    h = 1 - d * d
    g = (1 - 2 * d) * arb(6).log() / arb(2).log() + d * arb(15).log() / arb(2).log()
    tau = arb(7) / 10 * alpha - 1
    saving = 4 * h - g
    small = 19 * h / (20 * alpha)
    large = arb(7) / 10 * h - arb(19) / 20 * (tau / alpha) * saving
    ratio = arb(19) / 20 * tau / (arb(7) / 10 * alpha)
    checker.check(
        'h = (1 - 2d) + d alpha overlaps 1 - d^2',
        bool(((1 - 2 * d) + d * alpha).overlaps(h)),
    )
    checker.check('log2(4/3) = d', bool((arb(4) / 3).log().overlaps(d * arb(2).log())))
    checker.check(
        '1.2502 < 4h - g < 1.2503', bool(arb('1.2502') < saving < arb('1.2503'))
    )
    checker.check('19h / (20 alpha) < 0.49614', bool(small < arb('0.49614')))
    checker.check(
        '(7/10) h - (19/20) (tau/alpha) (4h - g) < 0.49739',
        bool(large < arb('0.49739')),
    )
    checker.check(
        '0.0937 < lim r/k < 0.0938', bool(arb('0.0937') < ratio < arb('0.0938'))
    )
    checker.check('1/4 + 4 lim r/k < 2/3', bool(arb(1) / 4 + 4 * ratio < arb(2) / 3))
    checker.check(
        'tau/20 - 6 (7/10) 10^-4 > 0.004',
        bool(tau / 20 - arb(42) / 10**5 > arb('0.004')),
    )
    checker.check(
        '(7/10) alpha - 19/20 < 0.16',
        bool(arb(7) / 10 * alpha - arb(19) / 20 < arb('0.16')),
    )
    checker.check(
        '(7/40) alpha > 0.2 and 7/30 > 0.2',
        bool(arb(7) / 40 * alpha > arb('0.2')) and Fraction(7, 30) > Fraction(1, 5),
    )
    checker.check(
        '1 + (7/10) log2 12 < 4',
        bool(1 + arb(7) / 10 * arb(12).log() / arb(2).log() < 4),
    )
    checker.check('19 / (20 alpha) < 7/10', bool(arb(19) / (20 * alpha) < arb(7) / 10))
    return {
        'alpha': alpha,
        'd': d,
        'h': h,
        'saving': saving,
        'small': small,
        'large': large,
    }


def check_window(checker: Checker, consts: dict) -> None:
    """Check the range of clocks in which the method closes."""
    alpha, h, saving = consts['alpha'], consts['h'], consts['saving']

    def exponent(kappa: arb) -> arb:
        """Return the exponent of the count at the clock kappa log2 X."""
        return kappa * h - arb(19) / 20 * (kappa - 1 / alpha) * saving

    def fits(kappa: arb) -> arb:
        """Return 1/4 + 4 lim r/k at the clock kappa log2 X."""
        return arb(1) / 4 + 4 * arb(19) / 20 * (1 - 1 / (alpha * kappa))

    half = arb(1) / 2
    checker.check(
        'exponent above 1/2 at kappa = 0.6927, below at 0.6928',
        bool(exponent(arb('0.6927')) > half) and bool(exponent(arb('0.6928')) < half),
    )
    checker.check(
        'pieces end before 2k/3 at kappa = 0.708, not at 0.709',
        bool(fits(arb('0.708')) < arb(2) / 3) and bool(fits(arb('0.709')) > arb(2) / 3),
    )


def check_local_counts(checker: Checker) -> None:
    """Check the energies of one position and of one pair."""
    single = sum(1 for t in product((1, 2), repeat=4) if t[0] + t[1] == t[2] + t[3])
    checker.check('four tolls with t1 + t2 = t3 + t4 number 6', single == 6)
    states = ((2, 2), (1, 2), (1, 1))
    sums = Counter((s[0] + t[0], s[1] + t[1]) for s in states for t in states)
    checker.check(
        'the three pair states have six distinct unordered sums', len(sums) == 6
    )
    checker.check(
        'quadruples of pair states with equal sums number 15',
        sum(v * v for v in sums.values()) == 15,
    )


def clean_endpoints(bits: int, k: int) -> tuple[int, bool]:
    """Return the number of clean endpoints in [X/4, X) and the path checks."""
    low = 1 << (bits - 2)
    edges = (low,)
    ends, ok = set(), True
    for z0 in range(low | 1, 4 * low, 2):
        z, inside = z0, True
        for _ in range(k):
            z, _ = odd_step(z)
            if not low <= z < 4 * low:
                inside = False
                break
        if not inside:
            continue
        ends.add(z)
        data = path_data(z0, k, edges)
        a, b = data['a'], data['b']
        ok &= all(x in (1, 2) for x in a)
        ok &= all(a[i] + a[i + 1] >= 3 for i in range(k - 1))
        ok &= all((b[i], b[i + 1]) != (0, 1) for i in range(k) if a[i] == 1)
        if 2 * 4 * low < 3**k:
            ok &= identity_holds(data, k)
    return len(ends), ok


def check_clean_paths(checker: Checker, quick: bool) -> None:
    """Check the schedule facts and pin the endpoint counts in one band."""
    for bits, (k, pinned) in CLEAN_COUNTS.items():
        if quick and bits not in QUICK_CLEAN:
            continue
        count, ok = clean_endpoints(bits, k)
        checker.check(f'X = 2^{bits}, k = {k}: clock is ceil(0.7 B)', clock(bits) == k)
        checker.check(f'X = 2^{bits}: schedule facts and identities on clean paths', ok)
        checker.check(
            f'X = 2^{bits}: {pinned} clean endpoints, below X^0.499',
            count == pinned and pinned**1000 < 2 ** (499 * bits),
            str(count),
        )


def check_excursions(checker: Checker) -> None:
    """Check paths with exceptional edges in two bands at X = 2^16."""
    edges, k, pinned = TWO_BANDS
    top = 4 * edges[-1]
    ends = {budget: set() for budget in pinned}
    ok = rise_ok = exact_ok = True
    excursion = False
    for low in edges:
        for z0 in range(low | 1, 4 * low, 2):
            data = path_data(z0, k, edges)
            z, bad = data['z'], data['bad']
            if data['band'][k] < 0 or len(bad) > max(pinned):
                continue
            for budget in pinned:
                if len(bad) <= budget:
                    ends[budget].add(z[k])
            ok &= all(a >= 0 for a in data['a']) and identity_holds(data, k)
            cap = 4 * 8 ** len(bad)
            rise_ok &= all(z[k] <= cap * x <= cap * cap * z[0] for x in z)
            cum, b = data['A'], data['b']
            for s in range(0, k, 3):
                ratio = Fraction(1)
                for i in range(s, k):
                    exact = (
                        Fraction(2) ** (b[i] - b[s])
                        * 3 ** (i - s)
                        * Fraction(z[s], z[i])
                        * ratio
                    )
                    exact_ok &= exact == 1 << (cum[i] - cum[s])
                    ratio *= 1 + Fraction(1, 3 * z[i])
            start, end, peak = PINNED_EXCURSION
            excursion |= (
                (z0, z[k], max(z)) == (start, end, peak)
                and len(bad) == 2
                and peak > top
            )
    checker.check('two bands: a_i >= 0, identity and least residue across exits', ok)
    checker.check('two bands: the rise bound 4 * 8^j from both ends', rise_ok)
    checker.check('two bands: exact form of 2^(A_i - A_s)', exact_ok)
    for budget, count in pinned.items():
        checker.check(
            f'two bands: {count} endpoints with at most {budget} exceptional edges',
            len(ends[budget]) == count,
            str(len(ends[budget])),
        )
    checker.check(
        'two bands: the pinned path with two exceptional edges rises above X', excursion
    )


def table_row(bits: int) -> tuple[int, int, int, int]:
    """Return (k, legal strings, odd residues in [2L, 4L), replayed)."""
    low = 1 << (bits - 2)
    k = clock(bits)
    q = 3**k
    advances, sums = fixed_schedule(k)
    half = pow(2, -1, q)
    weights = [3 ** (k - 1 - i) * pow(half, sums[k] - sums[i], q) % q for i in range(k)]
    legal = hits = replayed = 0
    stack = [(0, 0, 0)]
    while stack:
        i, b, partial = stack.pop()
        partial = (partial + weights[i] * (2 - b)) % q
        for nxt in (0, 1):
            if advances[i] + b - nxt < 1 or (i + 1 == k and nxt == 0):
                continue
            if i + 1 < k:
                stack.append((i + 1, nxt, partial))
                continue
            legal += 1
            if not (2 * low <= partial < 4 * low and partial & 1):
                continue
            hits += 1
            replayed += replay(partial, advances, low)
    return k, legal, hits, replayed


def replay(end: int, advances: list[int], low: int) -> bool:
    """Replay backwards from the endpoint with label 1 and test the path."""
    v, z, nxt = end, end, 1
    for j in range(len(advances) - 1, -1, -1):
        numerator = (1 << advances[j]) * v
        toll = numerator % 3
        if toll == 0:
            return False
        v = (numerator - toll) // 3
        b = 2 - toll
        if b == 0 and v & 1:
            return False
        prev = v >> (1 - b)
        e = advances[j] + b - nxt
        if not prev & 1 or e < 1 or 3 * prev + 1 != z << e:
            return False
        if not (low << b) <= prev < (low << (b + 1)):
            return False
        z, nxt = prev, b
    return nxt == 0


def check_table(checker: Checker, quick: bool) -> None:
    """Check the table of the fixed schedule."""
    for bits, pinned in TABLE.items():
        if quick and bits not in QUICK_TABLE:
            continue
        row = table_row(bits)
        checker.check(
            f'table at X = 2^{bits}: k, strings, residues, replayed = {pinned}',
            row == pinned,
            str(row),
        )


def piece_strings(
    advances: list[int], sums: list[int], s: int, t: int
) -> tuple[list[int], int]:
    """Return the numerators C_I of the product set on [s, t) and its pairs."""
    pairs = {i for i in range(s, t - 1) if advances[i] == 1}
    numerators, i = [0], s
    while i < t:
        first = 3 ** (t - 1 - i) << (sums[i] - sums[s])
        if i in pairs:
            second = 3 ** (t - 2 - i) << (sums[i + 1] - sums[s])
            options = (2 * first + 2 * second, first + 2 * second, first + second)
            i += 2
        else:
            options = (first, 2 * first)
            i += 1
        numerators = [c + o for c in numerators for o in options]
    return numerators, len(pairs)


def pieces(bits: int, shift: int) -> list[dict]:
    """Return the data of the four pieces at X = 2^bits, Y = X / 2^shift."""
    k = clock(bits)
    q = 3**k
    advances, sums = fixed_schedule(k)
    r = 0
    while 3 ** (20 * (r + 1)) << (19 * bits) <= q**19:
        r += 1
    bins_total = -(-q // (1 << (bits - shift)))
    out = []
    for index in range(4):
        s = k // 4 + index * r
        t = s + r
        power = 3**t
        inverse = pow(pow(2, sums[k] - sums[s], power), -1, power)
        numerators, p = piece_strings(advances, sums, s, t)
        bins = [inverse * c % power * bins_total // power for c in numerators]
        integer_sums = Counter(x + y for x in numerators for y in numerators)
        bin_sums = Counter((x + y) % bins_total for x in bins for y in bins)
        out.append(
            {
                'r': r,
                'p': p,
                's': s,
                'M': bins_total,
                'inverse': inverse,
                'numerators': numerators,
                'bins': bins,
                'integer_energy': sum(v * v for v in integer_sums.values()),
                'bin_energy': sum(v * v for v in bin_sums.values()),
                'bound': 6 ** (r - 2 * p) * 15**p,
            }
        )
    return out


def check_pieces(checker: Checker) -> None:
    """Check the energies and the fourfold count at X = 2^100."""
    data = pieces(100, 2)
    checker.check('X = 2^100: r = 6', data[0]['r'] == 6)
    checker.check(
        'X = 2^100: integer energies equal 6^(r-2p) 15^p and are pinned',
        all(
            piece['integer_energy'] == piece['bound'] == pinned[0]
            for piece, pinned in zip(data, PIECES_100, strict=True)
        ),
    )
    checker.check(
        'X = 2^100: bin energies are pinned and at most the integer energies',
        all(
            piece['bin_energy'] == pinned[1] <= piece['bound']
            for piece, pinned in zip(data, PIECES_100, strict=True)
        ),
    )
    total = data[0]['M']
    counts = [Counter(piece['bins']) for piece in data]
    first = Counter()
    for (x, m), (y, n) in product(counts[0].items(), counts[1].items()):
        first[(x + y) % total] += m * n
    second = Counter()
    for (x, m), (y, n) in product(counts[2].items(), counts[3].items()):
        second[(x + y) % total] += m * n
    fourfold = Counter()
    for (x, m), (y, n) in product(first.items(), second.items()):
        fourfold[(x + y) % total] += m * n
    energy_product = 1
    for piece in data:
        energy_product *= piece['bin_energy']
    checker.check(
        'X = 2^100: (largest fourfold count in a bin)^4 <= product of bin energies',
        max(fourfold.values()) ** 4 <= energy_product,
    )


def admissibility(m: int, eps: Fraction, consts: dict) -> tuple[arb, arb]:
    """Return the two left sides of (9.1) of the proof page for (m, eps)."""

    def entropy(x: arb) -> arb:
        """Return the binary entropy of x."""
        return -(x * x.log() + (1 - x) * (1 - x).log()) / arb(2).log()

    d = consts['d']
    small_eps = arb(eps.numerator) / arb(eps.denominator)
    mu = arb(m) * small_eps
    budget = arb(24) / 7
    rho = (
        2 * arb(m + 1).log() / arb(2).log() / m
        + entropy(small_eps)
        + (budget + mu) * entropy(mu / (budget + mu))
    )
    kappa = arb(3) / m + d * mu
    wide = 2 * d + (arb(12) / 5).log() / arb(2).log()
    share = arb(7) / 10
    return (
        consts['small'] + share * (rho + d * kappa),
        consts['large'] + share * (rho + wide * kappa),
    )


def check_coding(checker: Checker, consts: dict) -> None:
    """Check that the pair (40000, 10^-9) is admissible."""
    small, large = admissibility(*CODING_PASS, consts)
    bound = arb('0.499')
    checker.check(
        '(m, eps) = (40000, 10^-9) is admissible: both sides of (9.1) < 0.499',
        m_ok(CODING_PASS) and bool(small < bound) and bool(large < bound),
    )


def m_ok(pair: tuple[int, Fraction]) -> bool:
    """Return whether m >= 8 and 0 < eps <= 10^-4."""
    return pair[0] >= 8 and 0 < pair[1] <= Fraction(1, 10**4)


def check_cycle_constant(checker: Checker) -> None:
    """Check the constant of the cycle clause."""
    value = (arb('0.998') * arb(4).log()).exp() / (3 * arb(2).log())
    checker.check('4^0.998 / (3 ln 2) < 2', bool(value < 2))


def check_controls(checker: Checker, consts: dict) -> None:
    """Check that each control fails the conclusion it is named for."""
    bits, k = 48, clock(48)
    low = 1 << (bits - 2)
    advances, sums = fixed_schedule(k)
    piece = pieces(bits, 1)[0]
    power = 3 ** (piece['s'] + piece['r'])
    rows_ok = (piece['s'], piece['r'], piece['M'], piece['inverse']) == (8, 3, 119, 497)
    rows_ok &= sums[k] - sums[8] == 41
    for start, end, labels, numerator, bin_index in FAILURE_48:
        data = path_data(start, k, (low,))
        rows_ok &= data['z'][k] == end and not data['bad'] and data['a'] == advances
        rows_ok &= tuple(data['b'][8:11]) == labels and low * 2 <= end < low * 4
        tolls = [2 - b for b in labels]
        value = 9 * tolls[0] + 6 * tolls[1] + 8 * tolls[2]
        rows_ok &= value == numerator and value in piece['numerators']
        rows_ok &= 497 * value % power * 119 // power == bin_index
    first, second, third = (row[3:] for row in FAILURE_48)
    rows_ok &= first[1] + second[1] == first[1] + third[1] == 27
    rows_ok &= first[0] + second[0] == 84 and first[0] + third[0] == 83
    checker.check(
        'control: at X = 2^48 equal bin sums 27 with integer sums 84 and 83',
        rows_ok,
    )
    checker.check(
        'control: at X = 2^48 the bin energy 156 exceeds 6^(r-2p) 15^p = 90',
        (piece['bin_energy'], piece['bound']) == FAILURE_ENERGY
        and piece['bin_energy'] > piece['bound'],
    )
    bits, k, pinned = SHORT_CLOCK
    count, _ = clean_endpoints(bits, k)
    checker.check(
        'control: the short clock at X = 2^16 gives 352 endpoints, above X^0.499',
        count == pinned
        and 3 ** (k + 1) > 1 << (bits - 2) >= 3**k
        and pinned**1000 > 2 ** (499 * bits),
        str(count),
    )
    _, large = admissibility(*CODING_FAIL, consts)
    checker.check(
        'control: (40000, 2.5 * 10^-9) is not admissible by (9.1)',
        bool(large > arb('0.499')),
    )
    states = tuple(product((1, 2), repeat=2))
    sums_all = Counter((s[0] + t[0], s[1] + t[1]) for s in states for t in states)
    checker.check(
        'control: a pair with all four states has 36 equal-sum quadruples, not 15',
        sum(v * v for v in sums_all.values()) == 36,
    )
    wide = {x + y for x in (1, 2, 4) for y in (1, 2, 4)}
    checker.check(
        'control: toll sums from {1, 2, 4} collide modulo 3',
        len({x % 3 for x in wide}) < len(wide),
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    consts = check_constants(checker)
    check_window(checker, consts)
    check_local_counts(checker)
    check_clean_paths(checker, args.quick)
    check_excursions(checker)
    check_table(checker, args.quick)
    check_pieces(checker)
    check_coding(checker, consts)
    check_cycle_constant(checker)
    check_controls(checker, consts)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
