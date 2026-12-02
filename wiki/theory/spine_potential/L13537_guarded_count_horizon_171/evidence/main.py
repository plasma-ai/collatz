#!/usr/bin/env python3
"""Checks for L13537: the guarded count at the horizon 171/100.

The claim applies clause (c) of L13533 with the block length 112, the horizon
L = 171/100 and a menu that is the union of three menus. By clause (b) of
L13533 the moments of the block 112 are at most those of the blocks 8, 14 and
16, which divide 112, so the program bounds F_(k,112)(z) by F_(k,b)(z) on the
menu of each b. The rest is the certificate of L13533 with other parameters:
2000 cells of the density, prices of width 1/4000, the reserve 15/10^6, and a
clock of 10,000 cells whose thresholds are taken among the densities
(i + j/50)/2000, with the rates interpolated between the points i/2000.

The program works in integers, in units of 10^-12. It rounds each real input
once, in ball arithmetic and in the direction that makes the result larger.

Checks:

1. log2 3 lies between 1.584962500721 and 1.584962500722.
2. The correlation polynomials sum_x z^(a(x) + a(x + d)) of every difference d,
   computed by a Fourier transform with exact rounding: at b = 8 they equal
   the direct count; at b = 14 and 16 they equal the direct count on 48
   pseudo-random differences and on d = 0, 1 and 2^(b-1); their sum over d is
   (1 + z)^(2b); and d and -d give the same polynomial.
3. Clause (b) of L13533 at the common tilts 1, 4 and 1/4, in exact integers:
   A_(k,16)(z) <= A_(k,8)(z)^2 for every finite order.
4. The upper bounds of F_(k,14) and F_(k,16) on the 61 tilts equal the
   retained assets/moment_rates_14.txt and assets/moment_rates_16.txt.
5. The table of rates at L = 171/100 equals the retained
   assets/rates_171_100.txt and does not increase.
6. With the reserve, the rates at the thresholds 1260, 1261 and 1262 of 2000
   are below 0.54356719, 0.54336675 and 0.54317184.
7. The clock: each threshold is the least tested density that satisfies
   (2.1); (2.2) holds; every cell that is not last leads to a lower cell.
8. The clock: a descent has at most 25 heads, and its odd terms number at
   most (611350912827/40000000000) H < 15.29 H < 16 H; the thresholds run from
   63086/100000 down to 58634/100000.
9. The table of the clock equals the retained assets/clock_171_100.txt.
10. The exponent: 1 - 1777/50000 = 48223/50000 = 0.96446, below the 0.9654
   of L13533.

What the run cannot show. The bound of the claim is for large H, with a
threshold that is not effective: the run checks the finite certificate that
the proof uses, and not the bound.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/spine_potential/L13537_guarded_count_horizon_171/evidence/main.py

Runtime: about half a minute.
"""

from __future__ import annotations

import math
import random
import sys
from collections import Counter
from fractions import Fraction
from itertools import pairwise
from pathlib import Path

import numpy as np
from flint import arb, ctx

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ASSETS = HERE / 'assets'
OUTPUT = HERE / 'output'

UNIT = 10**12
CELLS = 2000
PRICE_STEPS = 4000
FINITE_ORDERS = (2, 3, 4, 5, 6, 8, 10, 12, 16, 24)
ORDERS = (1, *FINITE_ORDERS, 0)  # 0 stands for the order infinity
RESERVE = Fraction(15, 10**6)
HORIZON = Fraction(171, 100)
SIGMA = Fraction(1777, 50000)
CLOCK_CELLS = 10000
TESTS = 50
FIRST, LAST = 1110, 1290
SLACK = Fraction(1, 10**8)
ALPHA_UP = Fraction(1584962500722, 10**12)
ALPHA_LOW = Fraction(1584962500721, 10**12)
WIDE = (14, 16)


def shortcut(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def odd_counts(bits: int) -> list[int]:
    """Return a(x) for every residue x modulo 2^bits."""
    counts = []
    for n in range(1 << bits):
        x, odd = n, 0
        for _ in range(bits):
            odd += x % 2
            x = shortcut(x)
        counts.append(odd)
    return counts


def direct_row(counts: list[int], bits: int, d: int) -> tuple[int, ...]:
    """Return the coefficients of sum_x z^(a(x) + a(x + d)), by a direct count."""
    size = 1 << bits
    row = [0] * (2 * bits + 1)
    for x in range(size):
        row[counts[x] + counts[(x + d) % size]] += 1
    return tuple(row)


def transform_rows(counts: list[int], bits: int) -> np.ndarray:
    """Return the same coefficients for every d, by a Fourier transform with exact rounding."""
    size = 1 << bits
    values = np.array(counts)
    transforms = [np.fft.rfft((values == level).astype(np.float64)) for level in range(bits + 1)]
    table = np.zeros((size, 2 * bits + 1), dtype=np.int64)
    for total in range(2 * bits + 1):
        spectrum = np.zeros(size // 2 + 1, dtype=np.complex128)
        for i in range(max(0, total - bits), min(bits, total) + 1):
            spectrum += np.conj(transforms[i]) * transforms[total - i]
        column = np.fft.irfft(spectrum, n=size)
        rounded = np.rint(column)
        if float(np.abs(column - rounded).max()) > 1e-3:
            raise ValueError('the transform is not close to integers')
        table[:, total] = rounded.astype(np.int64)
    return table


def log2_ball(x: arb) -> arb:
    """Return the base-2 logarithm of a ball."""
    return x.log() / arb(2).log()


def round_up(x: arb) -> int:
    """Return the least integer n for which x < n/UNIT is certified."""
    y = x * UNIT
    n = int(float(y.mid())) - 2
    while not bool(y < n):
        n += 1
    return n


def round_down(x: arb) -> int:
    """Return the largest integer n for which x > n/UNIT is certified."""
    y = x * UNIT
    n = int(float(y.mid())) + 2
    while not bool(y > n):
        n -= 1
    return n


def ceil_div(a: int, b: int) -> int:
    """Return the least integer at least a/b, for b > 0."""
    return -((-a) // b)


def ceil_fraction(x: Fraction) -> int:
    """Return the least integer at least x."""
    return ceil_div(x.numerator, x.denominator)


def menu_small() -> list[Fraction]:
    """Return the 329 tilts used at the block length 8, those of L13533."""
    tilts = [Fraction(t, 128) for t in range(64, 385)]
    tilts += [Fraction(1, 8), Fraction(1, 4), Fraction(3, 8)]
    tilts += [Fraction(n) for n in (4, 6, 8, 12, 16)]
    return sorted(set(tilts))


def menu_wide() -> list[Fraction]:
    """Return the 61 tilts used at the block lengths 14 and 16."""
    base = [Fraction(i, 16) for i in range(3, 56, 2)] + [Fraction(n) for n in (1, 4, 5, 7)]
    return sorted(set(base + [1 / z for z in base]))


def exact_moments(rows: Counter[tuple[int, ...]], bits: int, z: Fraction) -> dict[int, int]:
    """Return A_(k,bits)(z) times the denominator of z to the power 2 k bits, for each finite order."""
    degree = 2 * bits
    u, v = z.numerator, z.denominator
    weights = [u**m * v ** (degree - m) for m in range(degree + 1)]
    totals = dict.fromkeys(FINITE_ORDERS, 0)
    for row, multiplicity in rows.items():
        value = sum(c * w for c, w in zip(row, weights, strict=True) if c)
        for k in FINITE_ORDERS:
            totals[k] += multiplicity * value**k
    return totals


def moment_rates(rows: Counter[tuple[int, ...]], bits: int, tilts: list[Fraction]) -> dict[int, list[int]]:
    """Return upper bounds, in units, of F_(k,bits) at the tilts."""
    rates: dict[int, list[int]] = {k: [] for k in FINITE_ORDERS}
    for z in tilts:
        totals = exact_moments(rows, bits, z)
        for k in FINITE_ORDERS:
            exponent = 2 * bits * k
            bound = (log2_ball(arb(totals[k])) - exponent * log2_ball(arb(z.denominator))) / exponent
            rates[k].append(round_up(bound))
    return rates


def entropy_up(i: int) -> int:
    """Return an upper bound, in units, of H_2 on the cell [i/CELLS, (i + 1)/CELLS]."""
    if i in (CELLS // 2 - 1, CELLS // 2):
        return UNIT
    nearest = Fraction(i + 1, CELLS) if i + 1 < CELLS // 2 else Fraction(i, CELLS)
    p = arb(nearest.numerator) / nearest.denominator
    return round_up(-(p * log2_ball(p) + (1 - p) * log2_ball(1 - p)))


def cell_tables(rates: dict[int, list[int]], tilts: list[Fraction]) -> tuple[np.ndarray, np.ndarray]:
    """Return upper bounds, in units and by cell and order, of V_k and of W_k."""
    logs_low = [round_down(log2_ball(arb(z.numerator) / z.denominator)) for z in tilts]
    above = [z >= 1 for z in tilts]
    costs = np.zeros((CELLS, len(ORDERS)), dtype=np.int64)
    widths = np.zeros((CELLS, len(ORDERS)), dtype=np.int64)
    for i in range(CELLS):
        entropy = entropy_up(i)
        low, top = Fraction(i, CELLS), Fraction(i + 1, CELLS)
        omega_low = min(Fraction(1), 2 * ALPHA_LOW * low)
        omega_top = min(Fraction(1), 2 * ALPHA_UP * top)
        width = max(Fraction(1), ALPHA_UP * top) * omega_top
        for column, k in enumerate(ORDERS):
            if k == 1:
                piece = entropy
            elif k == 0:
                piece = ceil_div(entropy, 2)
            else:
                piece = ceil_div((k + 1) * entropy, 2 * k)
                for index, rate in enumerate(rates[k]):
                    # p log2 z is least at the low end of the cell for z >= 1 and at the top end below 1
                    shift = (i if above[index] else i + 1) * logs_low[index]
                    piece = min(piece, rate - shift // CELLS)
                piece = max(piece, 0)
            costs[i, column] = ceil_fraction(entropy - omega_low * (entropy - piece))
            factor = Fraction(0) if k == 1 else (Fraction(1) if k == 0 else 1 - Fraction(1, k))
            widths[i, column] = ceil_fraction(width * factor * UNIT)
    return costs, widths


def envelope(values: list[int]) -> list[int]:
    """Return, at the points 0..n, the least concave function above the given values there, rounded up."""
    hull: list[int] = []
    for x, y in enumerate(values):
        while len(hull) >= 2:
            x1, x2 = hull[-2], hull[-1]
            # drop x2 when it lies on or below the chord from x1 to x
            if (values[x2] - values[x1]) * (x - x1) <= (y - values[x1]) * (x2 - x1):
                hull.pop()
            else:
                break
        hull.append(x)
    result = list(values)
    for left, right in pairwise(hull):
        for x in range(left + 1, right):
            result[x] = ceil_div(values[left] * (right - x) + values[right] * (x - left), right - left)
    return result


def local_rates(costs: np.ndarray, widths: np.ndarray) -> list[int]:
    """Return upper bounds, in units, of R_L at the thresholds i/CELLS."""
    budget = 2 * (1 - 1 / HORIZON)
    prices = ceil_fraction(PRICE_STEPS / budget)
    best = np.zeros(CELLS + 1, dtype=np.int64)
    scaled = PRICE_STEPS * costs
    for j in range(1, prices + 1):
        # the price cell [(j - 1)/PRICE_STEPS, j/PRICE_STEPS]: widths at its upper end, the charge at its lower end
        cells = (scaled + j * widths).min(axis=1).tolist()
        points = [cells[0]] + [max(a, b) for a, b in pairwise(cells)] + [cells[-1]]
        hull = np.array(envelope(points), dtype=np.int64)
        running = np.maximum.accumulate(hull[::-1])[::-1]
        charge = Fraction(j - 1, PRICE_STEPS) * budget * UNIT
        best = np.maximum(best, -((-running) // PRICE_STEPS) - charge.numerator // charge.denominator)
    return [int(x) for x in best]


def clock(rates: list[int]) -> tuple[list[int], list[int], list[Fraction], bool]:
    """Return by cell of v the numerator of the threshold, the most heads and the largest sum of a descent.

    The last value says whether (2.1) and (2.2) hold and every cell that is not last leads to a lower cell.
    """

    def bound(index: int) -> Fraction:
        i, j = divmod(index, TESTS)
        t = Fraction(j, TESTS)
        return (1 - t) * Fraction(rates[FIRST + i], UNIT) + t * Fraction(rates[FIRST + i + 1], UNIT) + RESERVE

    count = (LAST - FIRST) * TESTS
    numerators, heads, sums = [], [], []
    best_heads: list[int] = []
    best_sums: list[Fraction] = []
    good = True
    index = count - 1
    for cell in range(CLOCK_CELLS):
        low = Fraction(1, 2) + Fraction(cell, 2 * CLOCK_CELLS)
        top = Fraction(1, 2) + Fraction(cell + 1, 2 * CLOCK_CELLS)

        def saves(position: int, low: Fraction = low) -> bool:
            return low * (1 - HORIZON * bound(position)) > SIGMA

        # the rates do not increase with the density, so the least density that saves moves down as v grows
        while index < count - 1 and not saves(index):
            index += 1
        while index > 0 and saves(index - 1):
            index -= 1
        good = good and saves(index) and (index == 0 or not saves(index - 1))
        p = Fraction(FIRST * TESTS + index, CELLS * TESTS)
        factor = 1 - HORIZON * (1 - ALPHA_UP * p)
        good = good and 0 < factor < 1
        following = top * factor + SLACK
        own = HORIZON * p * top
        if following <= Fraction(1, 2):
            heads.append(1)
            sums.append(own)
        else:
            target = ceil_fraction((following - Fraction(1, 2)) * 2 * CLOCK_CELLS) - 1  # the cell (low, top] of it
            if not 0 <= target < cell:
                return numerators, heads, sums, False
            heads.append(1 + best_heads[target])
            sums.append(own + best_sums[target])
        numerators.append(FIRST * TESTS + index)
        best_heads.append(max(heads[-1], best_heads[-1] if best_heads else 0))
        best_sums.append(max(sums[-1], best_sums[-1] if best_sums else Fraction(0)))
    return numerators, heads, sums, good


def same_as_asset(name: str, lines: list[str]) -> bool:
    """Write the lines to the output folder and compare them with the retained file of that name."""
    OUTPUT.mkdir(exist_ok=True)
    text = ''.join(line + '\n' for line in lines)
    (OUTPUT / name).write_text(text)
    retained = ASSETS / name
    return retained.exists() and retained.read_text() == text


def check_rows(checker: Checker) -> dict[int, Counter[tuple[int, ...]]]:
    """Check 2: the correlation polynomials by transform against direct counts; return them by block length."""
    rng = random.Random(13537)
    rows: dict[int, Counter[tuple[int, ...]]] = {}
    good = True
    for bits in (8, *WIDE):
        counts = odd_counts(bits)
        size = 1 << bits
        table = transform_rows(counts, bits)
        differences = range(size) if bits == 8 else [0, 1, size // 2] + [rng.randrange(size) for _ in range(48)]
        good = good and all(tuple(table[d].tolist()) == direct_row(counts, bits, d) for d in differences)
        good = good and bool((table >= 0).all()) and bool((table[1:] == table[:0:-1]).all())
        sums = table.sum(axis=0).tolist()
        good = good and sums == [math.comb(2 * bits, m) for m in range(2 * bits + 1)]
        rows[bits] = Counter(map(tuple, table.tolist()))
    checker.check(
        'the correlation polynomials by a Fourier transform with exact rounding: equal to the direct count for'
        ' every difference at b = 8 and for 51 differences at b = 14 and 16; summing over d to'
        ' (1 + z)^(2b); and the same for d and -d',
        good,
        f'{len(rows[8])}, {len(rows[14])} and {len(rows[16])} distinct polynomials',
    )
    return rows


def check_lifting(checker: Checker, rows: dict[int, Counter[tuple[int, ...]]]) -> None:
    """Check 3: clause (b) of L13533 between the block lengths 8 and 16."""
    good = True
    for z in (Fraction(1), Fraction(4), Fraction(1, 4)):
        small = exact_moments(rows[8], 8, z)
        large = exact_moments(rows[16], 16, z)
        good = good and all(large[k] <= small[k] ** 2 for k in FINITE_ORDERS)
    checker.check(
        'clause (b) of L13533 in exact integers: A_(k,16)(z) <= A_(k,8)(z)^2 for every finite order at'
        ' z = 1, 4 and 1/4',
        good,
    )


def check_certificate(checker: Checker, rows: dict[int, Counter[tuple[int, ...]]]) -> None:
    """Checks 4 to 10: the moments on the menus, the table of rates, and the clock."""
    tilts = menu_small()
    rates = moment_rates(rows[8], 8, tilts)
    wide = menu_wide()
    good = len(tilts) == 329 and len(wide) == 61
    for bits in WIDE:
        block = moment_rates(rows[bits], bits, wide)
        lines = [f'{z.numerator}/{z.denominator} {k} {block[k][index]}'
                 for index, z in enumerate(wide) for k in FINITE_ORDERS]
        same = same_as_asset(f'moment_rates_{bits}.txt', lines)
        good = good and same
        tilts = tilts + wide
        for k in FINITE_ORDERS:
            rates[k] = rates[k] + block[k]
    checker.check(
        'the upper bounds of F_(k,14) and F_(k,16) on the 61 tilts equal the retained assets/moment_rates_14.txt'
        ' and assets/moment_rates_16.txt (610 lines each)',
        good,
    )
    costs, widths = cell_tables(rates, tilts)
    table = local_rates(costs, widths)
    checker.check(
        'at L = 171/100 the table of rates equals the retained assets/rates_171_100.txt and does not increase',
        same_as_asset('rates_171_100.txt', [f'{i} {rate}' for i, rate in enumerate(table)])
        and all(first >= second for first, second in pairwise(table)),
    )
    stated = {1260: 54356719, 1261: 54336675, 1262: 54317184}
    checker.check(
        'with the reserve, the rates at the thresholds 1260, 1261 and 1262 of 2000 are below 0.54356719,'
        ' 0.54336675 and 0.54317184',
        all(Fraction(table[i], UNIT) + RESERVE < Fraction(value, 10**8) for i, value in stated.items()),
        ', '.join(f'{float(Fraction(table[i], UNIT) + RESERVE):.10f}' for i in stated),
    )
    numerators, heads, sums, good = clock(table)
    checker.check(
        'the clock: each threshold is the least tested density that satisfies (2.1), (2.2) holds, and every cell'
        ' that is not last leads to a lower cell',
        good and len(numerators) == CLOCK_CELLS,
    )
    largest = max(sums) if sums else Fraction(0)
    checker.check(
        'the clock: a descent has at most 25 heads and at most (611350912827/40000000000) H < 15.29 H odd terms;'
        ' thresholds 63086/100000 at v = 1/2 and 58634/100000 at v = 1',
        good and max(heads) == 25 and largest == Fraction(611350912827, 40000000000) and largest < Fraction(1529, 100)
        and numerators[0] == 63086 and numerators[-1] == 58634
        and all(first >= second for first, second in pairwise(numerators)),
        f'largest sum {float(largest):.9f}',
    )
    checker.check(
        'the table of the clock equals the retained assets/clock_171_100.txt',
        same_as_asset('clock_171_100.txt',
                      [f'{cell} {p} {n}' for cell, (p, n) in enumerate(zip(numerators, heads, strict=True))])
        and good,
    )
    checker.check(
        'the exponent: 1 - 1777/50000 = 48223/50000 = 0.96446 < 0.9654',
        1 - SIGMA == Fraction(48223, 50000) == Fraction(96446, 10**5) < Fraction(9654, 10**4),
    )


def main() -> int:
    """Run every check and return the exit status."""
    evidence_parser(__doc__.split('\n')[0]).parse_args()
    ctx.prec = 300
    checker = Checker()
    checker.check(
        'log2 3 lies between 1.584962500721 and 1.584962500722',
        bool(log2_ball(arb(3)) > arb(ALPHA_LOW.numerator) / ALPHA_LOW.denominator)
        and bool(log2_ball(arb(3)) < arb(ALPHA_UP.numerator) / ALPHA_UP.denominator),
    )
    rows = check_rows(checker)
    check_lifting(checker, rows)
    check_certificate(checker, rows)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
