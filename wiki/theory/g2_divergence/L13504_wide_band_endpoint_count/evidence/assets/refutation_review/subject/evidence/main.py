#!/usr/bin/env python3
"""Exact checks for L13504 (endpoint count in bands of width five and eight).

Notation: the odd map sends an odd z to (3z + 1) / 2^e with e = v2(3z + 1);
alpha = log2 3. In a band [L, RL), R = 5 or 8, the label of z is
b = floor(log2(z / L)) in {0, 1, 2}, the toll is t = 2^(2 - b) in {4, 2, 1},
and v = t z. Along a path a_i = e_i - b_i + b_(i+1) and A_i = a_0 + ... +
a_(i-1). A phase is a real u in [1, 2); its record of length m has the
advances a_i = f_(i+1) - f_i with f_i = floor(log2(u 3^i)), and the cap 2
at site i when 4 u 3^i < R 2^(f_i), else 1. A word on a record is a choice
of labels b_0, ..., b_(m-1) with b_i at most the cap and b_(i+1) < b_i + a_i;
its chart is C = sum of 3^(m-1-i) 2^(A_i) t_i. E_3 is the number of ordered
quadruples of words with C_1 + C_2 = C_3 + C_4 modulo 3^m, and E_0 the
number with equality of integers. Integer and Fraction arithmetic is exact.
Logarithms enter only in ball arithmetic (python-flint arb, 256 bits): a
comparison counts only when it holds for every real number in the balls.

Checks:

1. The phase cells at length 120: the cuts are the reductions into [1, 2)
   of 3^(-i) and, for R = 5, of (5/4) 3^(-i), 0 <= i <= 120; there are 242
   cells for R = 5 and 121 for R = 8; the record at the left end of each
   cell equals the record at its midpoint; every advance is 1 or 2; for
   R = 8 every cap is 2.
2. The count on short records, for every cell of every length up to 6 (up
   to 5 with --quick) and both widths: the carry recurrence over pairs of
   labels, a second recurrence over four ordered labels, and a direct
   enumeration of words and pair sums give the same E_0 and E_3.
3. The two recurrences agree on every cell at length 24 (12 with --quick),
   both widths.
4. The certificate at length 120: over every cell, E_3 < 2^285 for R = 5
   and E_3 < 2^354 for R = 8. The largest values and their cells are
   pinned, with the largest E_0. With --quick, every eighth cell and the
   two extremal cells.
5. The exponents: 2^285 < 3^180; d_5 = 285 / (360 alpha) lies below
   1/2 - 0.0005; d_8 = 354 / (360 alpha) lies in (0.6204, 0.6205);
   d_5 + 1/4000 < 0.4998; and the constants of the proof page's sections
   7, 9 and 11.
6. True paths with three labels, for every odd start below 2^13 in the
   bands [16, 80) and [800, 4000) and in [16, 128) and [2048, 16384), 12
   steps each: the identity 2^(a_i) v_(i+1) = 3 v_i + t_i on every edge,
   a_i >= -1, the integrality of the scaled chart, the facts about clean
   edges, and the least residue when v_k < 3^k. The path 23, 35, 53, 5 in
   the band [5, 25), with advances -1, 1, 5 and chart 19, is pinned.
7. The carry example: on two sites with first advance 1 and both caps 2,
   the words 00 and 22 against 10 and 20 have equal chart sums, 25, and
   different toll sums.
8. Controls, each of which must fail the conclusion it is named for:
   - the largest fivefold E_3 is at least 2^284, so the certificate has
     no room for a smaller power of 2;
   - on the extremal fivefold cell E_0 < E_3: equality of integers is
     rarer than equality modulo 3^120, and the proof needs the latter;
   - d_8 > 1/2: the same count does not reach the square root at width 8;
   - the true clean path 1, 1, 1, 1 in the band [1, 5) has advances
     2, 2, 2, which no phase has: the height threshold of the proof is
     needed.

Usage, from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/main.py

The full run takes about a minute; --quick takes about ten seconds
and uses the reduced ranges named above. Dependencies: the repository
environment (python-flint). The program reads no input and writes no file.
Exit status 0 means every check passed.

The claim is asymptotic and its thresholds are not effective, so no finite
computation tests it. Check 4 is different in kind: it is a finite
computation that the proof uses, and the proof is wrong if it fails. The
other checks confirm the definitions, the identities and the constants;
they accompany the proof and do not replace it.
"""

from __future__ import annotations

import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product

from flint import arb, ctx

from tools import Checker, evidence_parser

TOLLS = (4, 2, 1)
PAIRS = tuple(combinations_with_replacement(range(3), 2))
PAIR_TOLLS = tuple(TOLLS[x] + TOLLS[y] for x, y in PAIRS)
PAIR_ORDERS = tuple(1 if x == y else 2 for x, y in PAIRS)
LENGTH = 120
# the certificate: width -> (exponent of 2 for E_3, cell, left end, E_3)
CERTIFICATE = {
    5: (
        285,
        36,
        Fraction(65536, 59049),
        58914920097602107964115543713264593275747015111776837750801367457801046386958563496192,
    ),
    8: (
        354,
        120,
        Fraction(38685626227668133590597632, 19383245667680019896796723),
        28765779958668464431614633014049378120807969247079182601200057413993087798932797625953048591020876494573471,
    ),
}
# bit lengths of the largest E_0 at length 120
ORDINARY_BITS = {5: 284, 8: 350}
SHORT_LENGTHS, QUICK_SHORT_LENGTHS = range(1, 7), range(1, 6)
MIDDLE_LENGTH, QUICK_MIDDLE_LENGTH = 24, 12
QUICK_STRIDE = 8
PATH_STEPS = 12
BAND_SYSTEMS = {5: (16, 800), 8: (16, 2048)}
PINNED_PATH = ((23, 35, 53, 5), 5, (-1, 1, 5), 19)


def floor_log2(value: Fraction) -> int:
    """Return floor(log2(value)) for a positive rational."""
    num, den = value.numerator, value.denominator
    f = num.bit_length() - den.bit_length()
    if f >= 0:
        return f if num >= den << f else f - 1
    return f if num << -f >= den else f - 1


def odd_step(z: int) -> tuple[int, int]:
    """Return the next odd value after z and the exponent e = v2(3z + 1)."""
    n = 3 * z + 1
    e = (n & -n).bit_length() - 1
    return n >> e, e


# ------ phases, cells and records


def phase_cuts(m: int, width: int) -> list[Fraction]:
    """Return the left ends of the phase cells in [1, 2), in order."""
    seeds = (Fraction(1), Fraction(5, 4)) if width == 5 else (Fraction(1),)
    cuts = set()
    for i in range(m + 1):
        for seed in seeds:
            value = seed / 3**i
            cuts.add(value / Fraction(2) ** floor_log2(value))
    return sorted(cuts)


def record(u: Fraction, m: int, width: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return the advances and the caps of the phase u at length m."""
    floors = [floor_log2(u * 3**i) for i in range(m + 1)]
    advances = tuple(floors[i + 1] - floors[i] for i in range(m))
    caps = tuple(
        2 if 4 * u * 3**i < width * Fraction(2) ** floors[i] else 1 for i in range(m)
    )
    return advances, caps


def cells(m: int, width: int) -> list[tuple[Fraction, tuple, tuple, bool]]:
    """Return, for each cell, its left end, its record, and a constancy flag."""
    cuts = phase_cuts(m, width)
    out = []
    for index, u in enumerate(cuts):
        right = cuts[index + 1] if index + 1 < len(cuts) else Fraction(2)
        advances, caps = record(u, m, width)
        constant = (advances, caps) == record((u + right) / 2, m, width)
        out.append((u, advances, caps, constant))
    return out


# ------ three counts of E_0 and E_3


def pair_rows(advance: int, cap: int) -> list[list[tuple[int, int]]]:
    """Return, for each unordered pair of labels, its successors with weights.

    A pair (x, y), x <= y, is allowed at a site when y is at most the cap.
    A successor pair (v, w), v <= w, is weighted by the number of ways to
    continue the two words: v after x and w after y, or the other way.
    """
    rows = []
    for x, y in PAIRS:
        row = []
        if y <= cap:
            for j, (v, w) in enumerate(PAIRS):
                ways = int(v < x + advance and w < y + advance)
                if v != w:
                    ways += int(w < x + advance and v < y + advance)
                if ways:
                    row.append((j, ways))
        rows.append(row)
    return rows


PAIR_ROWS = {key: pair_rows(*key) for key in product((1, 2), repeat=2)}


def pair_moments(advances: tuple[int, ...], caps: tuple[int, ...]) -> tuple[int, int]:
    """Return (E_0, E_3) by the carry recurrence over two pairs of labels."""
    suffix = {0: {(0, 0): 1}}
    for advance, cap in zip(reversed(advances), reversed(caps), strict=True):
        rows = PAIR_ROWS[advance, cap]
        ways: dict[int, dict[tuple[int, int], int]] = {}
        for h_next, table in suffix.items():
            scaled = h_next << advance
            for p in range(6):
                if not rows[p]:
                    continue
                for q in range(6):
                    if not rows[q]:
                        continue
                    numerator = scaled - (PAIR_TOLLS[p] - PAIR_TOLLS[q])
                    if numerator % 3:
                        continue
                    total = 0
                    for p_next, wp in rows[p]:
                        for q_next, wq in rows[q]:
                            count = table.get((p_next, q_next))
                            if count:
                                total += wp * wq * count
                    if total:
                        ways.setdefault(numerator // 3, {})[p, q] = total
        suffix = ways
    totals = {
        h: sum(PAIR_ORDERS[p] * PAIR_ORDERS[q] * n for (p, q), n in table.items())
        for h, table in suffix.items()
    }
    return totals.get(0, 0), sum(totals.values())


def ordered_moments(
    advances: tuple[int, ...], caps: tuple[int, ...]
) -> tuple[int, int]:
    """Return (E_0, E_3) by a recurrence over four ordered labels."""
    states = list(product(range(3), repeat=4))
    suffix = {0: {(0, 0, 0, 0): 1}}
    for advance, cap in zip(reversed(advances), reversed(caps), strict=True):
        ways: dict[int, dict[tuple[int, ...], int]] = {}
        for h_next, table in suffix.items():
            scaled = h_next << advance
            for labels in states:
                if max(labels) > cap:
                    continue
                delta = (
                    TOLLS[labels[0]]
                    + TOLLS[labels[1]]
                    - TOLLS[labels[2]]
                    - TOLLS[labels[3]]
                )
                numerator = scaled - delta
                if numerator % 3:
                    continue
                total = sum(
                    count
                    for successor, count in table.items()
                    if all(
                        s < b + advance for s, b in zip(successor, labels, strict=True)
                    )
                )
                if total:
                    ways.setdefault(numerator // 3, {})[labels] = total
        suffix = ways
    totals = {h: sum(table.values()) for h, table in suffix.items()}
    return totals.get(0, 0), sum(totals.values())


def brute_moments(advances: tuple[int, ...], caps: tuple[int, ...]) -> tuple[int, int]:
    """Return (E_0, E_3) by enumerating the words and their pair sums."""
    m = len(advances)
    sums = [0]
    for advance in advances:
        sums.append(sums[-1] + advance)
    charts = []
    for word in product(range(3), repeat=m):
        if any(word[i] > caps[i] for i in range(m)):
            continue
        if any(word[i + 1] >= word[i] + advances[i] for i in range(m - 1)):
            continue
        charts.append(
            sum(3 ** (m - 1 - i) * (TOLLS[word[i]] << sums[i]) for i in range(m))
        )
    pair_sums = Counter(x + y for x in charts for y in charts)
    reduced = Counter()
    for value, count in pair_sums.items():
        reduced[value % 3**m] += count
    return (
        sum(n * n for n in pair_sums.values()),
        sum(n * n for n in reduced.values()),
    )


# ------ checks


def check_cells(checker: Checker) -> dict[int, list]:
    """Check the phase cells at the certificate's length."""
    out = {}
    for width, expected in ((5, 2 * (LENGTH + 1)), (8, LENGTH + 1)):
        data = cells(LENGTH, width)
        out[width] = data
        checker.check(
            f'R = {width}: {expected} cells at length {LENGTH}', len(data) == expected
        )
        checker.check(
            f'R = {width}: each record is constant on its cell',
            all(constant for _, _, _, constant in data),
        )
        checker.check(
            f'R = {width}: every advance is 1 or 2',
            all(set(advances) <= {1, 2} for _, advances, _, _ in data),
        )
    checker.check(
        'R = 8: every cap is 2',
        all(set(caps) == {2} for _, _, caps, _ in out[8]),
    )
    return out


def check_short(checker: Checker, lengths: range) -> None:
    """Compare the three counts on every cell of every short length."""
    agree = True
    records = 0
    for m in lengths:
        for width in (5, 8):
            for _, advances, caps, _ in cells(m, width):
                first = pair_moments(advances, caps)
                agree &= first == ordered_moments(advances, caps)
                agree &= first == brute_moments(advances, caps)
                records += 1
    checker.check(
        f'three counts agree on {records} records of length up to {lengths[-1]}',
        agree,
    )


def check_middle(checker: Checker, m: int) -> None:
    """Compare the two recurrences on every cell at a middle length."""
    agree = True
    records = 0
    for width in (5, 8):
        for _, advances, caps, _ in cells(m, width):
            agree &= pair_moments(advances, caps) == ordered_moments(advances, caps)
            records += 1
    checker.check(f'two recurrences agree on {records} records of length {m}', agree)


def check_certificate(checker: Checker, data: dict[int, list], quick: bool) -> dict:
    """Check E_3 on every cell at length 120 and pin the largest values."""
    extremes = {}
    for width, (bits, cell, left, pinned) in CERTIFICATE.items():
        indices = range(len(data[width]))
        if quick:
            indices = sorted(set(range(0, len(data[width]), QUICK_STRIDE)) | {cell})
        below = True
        largest = (0, -1)
        largest_ordinary = 0
        for index in indices:
            _, advances, caps, _ = data[width][index]
            e0, e3 = pair_moments(advances, caps)
            below &= e3 < 1 << bits
            largest = max(largest, (e3, index))
            largest_ordinary = max(largest_ordinary, e0)
        checker.check(
            f'R = {width}: E_3 < 2^{bits} on {len(indices)} cells of length {LENGTH}',
            below,
        )
        checker.check(
            f'R = {width}: the largest E_3 is the pinned value, at cell {cell}',
            largest == (pinned, cell) and data[width][cell][0] == left,
            str(largest),
        )
        if not quick:
            checker.check(
                f'R = {width}: the largest E_0 has {ORDINARY_BITS[width]} bits',
                largest_ordinary.bit_length() == ORDINARY_BITS[width],
                str(largest_ordinary.bit_length()),
            )
        _, advances, caps, _ = data[width][cell]
        extremes[width] = pair_moments(advances, caps)
    return extremes


def check_exponents(checker: Checker) -> None:
    """Check the exponents and constants of the proof in ball arithmetic."""
    alpha = arb(3).log() / arb(2).log()
    d5 = arb(285) / (360 * alpha)
    d8 = arb(354) / (360 * alpha)
    checker.check('2^285 < 3^180', 2**285 < 3**180)
    checker.check('d_5 < 1/2 - 0.0005', bool(d5 < arb('0.4995')))
    checker.check('0.6204 < d_8 < 0.6205', bool(arb('0.6204') < d8 < arb('0.6205')))
    checker.check('d_5 + 1/4000 < 0.4998', bool(d5 + arb(1) / 4000 < arb('0.4998')))
    checker.check(
        '(8 alpha - 2 g_R) / alpha < 6 for R = 5 and R = 8',
        bool((8 * alpha - arb(285) / 60) / alpha < 6)
        and bool((8 * alpha - arb(354) / 60) / alpha < 6),
    )
    checker.check('4 / (3 alpha) < 1', bool(4 / (3 * alpha) < 1))
    checker.check('log2 81 < 7', bool(arb(81).log() / arb(2).log() < 7))
    checker.check(
        'the largest fivefold E_3 is below 0.95 * 2^285',
        100 * CERTIFICATE[5][3] < 95 * 2**285,
    )
    checker.check(
        '288 Y^(8/3 + 2 rho) <= Y^4 needs 8/3 + 1/10 < 4',
        Fraction(8, 3) + Fraction(1, 10) < 4,
    )
    checker.check('1 / (3 ln 2) < 1', bool(1 / (3 * arb(2).log()) < 1))


def band_label(z: int, lows: tuple[int, ...], width: int) -> tuple[int, int]:
    """Return (band index or -1, label) of z for bands [L, width L)."""
    for index, low in enumerate(lows):
        if low <= z < width * low:
            return index, (z // low).bit_length() - 1
    return -1, 0


def path_checks(z0: int, lows: tuple[int, ...], width: int, k: int) -> bool:
    """Check the identity and the clean-edge facts on one path."""
    values, exponents = [z0], []
    for _ in range(k):
        nxt, e = odd_step(values[-1])
        values.append(nxt)
        exponents.append(e)
    bands, labels = zip(*(band_label(z, lows, width) for z in values), strict=True)
    tolls = [TOLLS[b] for b in labels]
    v = [t * z for t, z in zip(tolls, values, strict=True)]
    advances = [exponents[i] - labels[i] + labels[i + 1] for i in range(k)]
    sums = [0]
    for a in advances:
        sums.append(sums[-1] + a)
    ok = all(a >= -1 for a in advances)
    for i in range(k):
        ok &= (v[i + 1] << (advances[i] + 1)) == 2 * (3 * v[i] + tolls[i])
        ok &= all(sums[j] - sums[i] >= j - i - 2 for j in range(i, k + 1))
        if bands[i] >= 0 and bands[i] == bands[i + 1]:
            ok &= advances[i] in (1, 2) and labels[i + 1] < labels[i] + advances[i]
            low = lows[bands[i]]
            cap = 2 if (values[i] << 2) < (width * low << labels[i]) else 1
            ok &= labels[i] <= cap
    low_sum = min(sums)
    chart = sum(3 ** (k - 1 - i) * (tolls[i] << (sums[i] - low_sum)) for i in range(k))
    ok &= (v[k] << (sums[k] - low_sum)) == (3**k * v[0] << -low_sum) + chart
    q = 3**k
    if v[k] < q and bands[k] >= 0:
        inverse = pow(pow(2, sums[k] - low_sum, q), -1, q)
        ok &= chart * inverse % q == v[k]
    return ok


def check_paths(checker: Checker) -> None:
    """Check the three-label identity on true paths, and the pinned path."""
    for width, lows in BAND_SYSTEMS.items():
        ok = True
        count = 0
        for z0 in range(1, 1 << 13, 2):
            if band_label(z0, lows, width)[0] < 0:
                continue
            ok &= path_checks(z0, lows, width, PATH_STEPS)
            count += 1
        checker.check(
            f'R = {width}: identity, a_i >= -1 and clean-edge facts on {count} paths',
            ok,
        )
    values, low, advances, chart = PINNED_PATH
    labels = [band_label(z, (low,), 5)[1] for z in values]
    exponents = [odd_step(z)[1] for z in values[:-1]]
    steps_ok = all(odd_step(values[i])[0] == values[i + 1] for i in range(3))
    got = tuple(exponents[i] - labels[i] + labels[i + 1] for i in range(3))
    sums = [0, got[0], got[0] + got[1]]
    scaled = sum(
        3 ** (2 - i) * Fraction(2) ** sums[i] * TOLLS[labels[i]] for i in range(3)
    )
    checker.check(
        'the path 23, 35, 53, 5 in [5, 25): advances -1, 1, 5 and chart 19',
        steps_ok
        and got == advances
        and scaled == chart
        and 2**5 * TOLLS[labels[3]] * 5 == 27 * TOLLS[labels[0]] * 23 + chart,
    )


def check_carry_example(checker: Checker) -> None:
    """Check the example of a carry between two sites."""
    advances, caps = (1, 1), (2, 2)
    words = {name: tuple(int(c) for c in name) for name in ('00', '22', '10', '20')}
    legal = all(
        w[0] <= caps[0] and w[1] <= caps[1] and w[1] < w[0] + advances[0]
        for w in words.values()
    )

    def chart(word: tuple[int, int]) -> int:
        """Return the chart 3 t_0 + 2^(a_0) t_1 of a two-site word."""
        return 3 * TOLLS[word[0]] + (TOLLS[word[1]] << advances[0])

    toll_sums = [
        tuple(TOLLS[words[x][i]] + TOLLS[words[y][i]] for i in range(2))
        for x, y in (('00', '22'), ('10', '20'))
    ]
    checker.check(
        'carry example: 00 + 22 and 10 + 20 have chart sum 25, toll sums (5, 5) and (3, 8)',
        legal
        and chart(words['00']) + chart(words['22']) == 25
        and chart(words['10']) + chart(words['20']) == 25
        and toll_sums == [(5, 5), (3, 8)],
    )


def check_controls(checker: Checker, extremes: dict) -> None:
    """Check that each control fails the conclusion it is named for."""
    e0, e3 = extremes[5]
    checker.check('control: the largest fivefold E_3 is at least 2^284', e3 >= 1 << 284)
    checker.check('control: E_0 < E_3 on the extremal fivefold cell', e0 < e3)
    alpha = arb(3).log() / arb(2).log()
    checker.check('control: d_8 > 1/2', bool(arb(354) / (360 * alpha) > arb(1) / 2))
    values = [1]
    for _ in range(3):
        values.append(odd_step(values[-1])[0])
    labels = [band_label(z, (1,), 5)[1] for z in values]
    advances = tuple(
        odd_step(values[i])[1] - labels[i] + labels[i + 1] for i in range(3)
    )
    phases = {record(u, 3, 5)[0] for u, _, _, _ in cells(3, 5)}
    checker.check(
        'control: the clean path 1, 1, 1, 1 in [1, 5) has advances 2, 2, 2, which no phase has',
        values == [1, 1, 1, 1] and advances == (2, 2, 2) and advances not in phases,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    ctx.prec = 256
    checker = Checker()
    data = check_cells(checker)
    check_short(checker, QUICK_SHORT_LENGTHS if args.quick else SHORT_LENGTHS)
    check_middle(checker, QUICK_MIDDLE_LENGTH if args.quick else MIDDLE_LENGTH)
    extremes = check_certificate(checker, data, args.quick)
    check_exponents(checker)
    check_paths(checker)
    check_carry_example(checker)
    check_controls(checker, extremes)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
