#!/usr/bin/env python3
"""Checks for the research page on the mixed mass past the bit length.

T is the shortcut map on all integers: x/2 for even x and (3x + 1)/2 for odd
x. For an integer n and q >= 0, a_q(n) is the number of odd terms among
n, T(n), ..., T^(q-1)(n). For a rational z > 1, a bit length h and a horizon
L, the mixed mass of an interval of 2^h consecutive integers is the sum of
z^(a_(L h)(n)) over its integers n, and the free-letter value is
2^h ((1 + z)/2)^(L h). The intervals are [0, 2^h) and its mirror [-2^h, -1];
the tilts are 8/5 and 3419/2000; the horizons are 1, 2, 3, 4, 5, 8, 12, 21.
A retained file assets/mixed_<h>_<m>.txt holds, for one interval (m = 1 is
the mirror) and each horizon, the number of starts with each value of
a_(L h)(n).

Checks:

1. The definition, replayed. For every start of both intervals at 16 bits
   the map is applied one step at a time with Python integers and the odd
   terms are counted at each horizon. The histograms agree with those that
   util/mixed.c writes at that size, which check 2 compares with the
   retained files.
2. The program. util/mixed.c is compiled and run on both intervals at 16, 20
   and 24 bits, and its output agrees byte for byte with the retained files.
   The retained files from 28 to 36 bits come from the same program and are
   not recomputed here.
3. The retained files. Each horizon of each file counts 2^h starts, and at
   the horizon 1 the mass is exactly 2^h ((1 + z)/2)^h on both intervals
   and at both tilts: the parities of the first h terms run over every word
   once.
4. The tables of the page. Each entry, log2 of the mass over the free-letter
   value, is formed from the exact integer sum of count[a] p^a q^(L h - a)
   for z = p/q, with the two logarithms in ball arithmetic, and compared
   with the page to three decimals.
5. The interval [0, 2^h). By exact integer comparison, the mass is below the
   free-letter value at every horizon and both tilts from 20 bits on; at 16
   bits it is above it at the horizons 3, 4 and 5, and at the horizon 3 it
   is below 2^(h/100) times it. At the horizon 3 and the tilt 8/5, by a
   step-by-step count of every start, it is above 2^(h/100) times it for
   7 <= h <= 14 and not at h = 15, and the entry is largest at h = 9: 0.422.
6. The mirror interval. Exactly one start has every letter odd at every
   horizon, the start -1, so the mass is at least z^(L h). The thresholds
   1/log2(2z/(1+z)) are 3.3382... and 2.9802.... From the horizon 4 on, the
   growth of the entry per bit between the last two sizes exceeds
   L log2(2z/(1+z)) - 1 by less than 0.007, and at the horizon 3 it is
   negative at 8/5 and between 0.006 and 0.007 at 3419/2000. The mass
   divided by z^(L h) is the same at the horizons 8, 12 and 21 to five
   decimals at each size, larger by less than 0.002 at the horizon 5, and
   its values agree with the page.
7. The horizon 21 on [0, 2^h). At 28 bits the nine starts with 356 odd terms
   carry more than 77% of the mass at 8/5; at 34 bits one start, with 440
   odd terms, carries more than 63% of it; at 36 bits the sixty starts with
   453 to 457 odd terms carry more than 67% of it, none above 4%.
8. The consequence. With theta = 1/log2 3: the tilt theta/(1 - theta) is
   1.70951..., within 10^-4 of 3419/2000; eta* = 1 - H_2(theta) =
   0.0500444...; ((1 + z)/2) z^(-theta) is 2^(-eta*) at that tilt, and
   2^(-eta) with eta* - eta < 10^-10 at 3419/2000; 21 eta* - 1 = 0.0509...; and
   20 eta* - 1 = 0.0008.... For every 2 <= n < 2^12 and every j <= 300 such
   that n, T(n), ..., T^j(n) are all at least n, (3n + 1)^a >= 2^j n^a with
   a = a_j(n). At the horizon 3 and p = 8/13: 3 H_2(p) - 2 = 0.88370...;
   3 beta p - 2 = 0.92608..., whose tenth power is below 1/2;
   p/(2 (1 - beta p)) + 3 p = 14.33... < 16; and
   1 - (3 (1 - H_2(p)) - 1/100)/2 = 0.94685..., below
   H_2(theta) = 0.94995..., as for every eps < 0.0162. The cycles of -5 and
   -17 have 2 odd terms in 3 and 7 in 11.
9. The two limits. With kappa = 1/(2 - log2 3) and p* = 1/log2 3:
   kappa/(1 - p*) = 6.52835... and kappa log2(4/3) = 1. At each of the two
   tilts, 1/((1 - p*) log2 z) is 3.995... and 3.502..., and it is the
   horizon at which the loss L g(z) - 1 forced by the start -1 equals the
   critical saving L (p* log2 z - D(z)); the loss
   L g(z) - kappa log2 z forced by the merging starts equals it at
   kappa/(1 - p*). The critical saving per step at 8/5 is 0.0493...;
   at the horizons 133/100 and 181/100 it is 0.0655... and 0.0892...,
   above the losses of the two bounds of clause (e) of L13533.
10. The endpoint and the starts that end high. For h <= 10, every
   0 <= r < 2^h and -3 <= k <= 3: k 3^a <= T^h(r + 2^h k) < (k + 1) 3^a
   with a = a_h(r). For 1 <= n < 2^12 and q <= 60:
   3^(a_q(n)) n <= 2^q T^q(n). The cutoff
   v_0 = (3 D(8/5) + 1/100)/log_3(8/5) - 2 = 0.67763.... The retained
   files assets/high_end_<h>.txt, h = 16, 20, 22, 24, 26, 28, 30, written
   by util/high_end.c, hold for the horizon 3 the histogram of the odd
   count over [0, 2^h) and over the starts whose endpoint is above
   floor(2^(v_0 h)): the thresholds are right, the shares of the mass and
   the numbers of starts agree with the page, the first histogram is that
   of the first program wherever both exist, the split at 16 bits agrees
   with the map applied step by step, and the program, compiled and run
   again at 16, 20 and 22 bits, writes the retained files byte for byte.

What the run cannot show. The tables are data up to 36 bits. They bound the
mass at no other size, and no estimate for it is proved here beyond the
horizon 1 and the lower bounds from the start -1 and from the merging
starts, whose proof is on the page.

The run needs a C compiler with __int128 and POSIX threads. The compiled
program and its outputs go to the ignored folder output/. With --quick the
replay is at 10 bits and the program runs at 16 bits only.

Run from the repository root:

    uv run --no-sync python \
        wiki/research/g1_tower/mixed_mass_past_bit_length/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ASSETS = HERE / 'assets'
OUTPUT = HERE / 'output'
SOURCE = HERE / 'util' / 'mixed.c'

HORIZONS = (1, 2, 3, 4, 5, 8, 12, 21)
COLUMNS = (2, 3, 4, 5, 8, 12, 21)
SIZES = (16, 20, 24, 28, 30, 32, 34, 36)
TILTS = {'8/5': Fraction(8, 5), '3419/2000': Fraction(3419, 2000)}

Histograms = dict[int, dict[int, int]]

TABLES: dict[tuple[str, int], dict[int, tuple[str, ...]]] = {
    ('8/5', 0): {
        16: ('-0.021', '0.073', '0.258', '0.209', '-1.409', '-4.463', '-10.333'),
        20: ('-0.021', '-0.053', '-0.019', '-0.128', '-1.269', '-4.286', '-11.614'),
        24: ('-0.017', '-0.040', '-0.051', '-0.110', '-0.960', '-3.105', '-11.128'),
        28: ('-0.006', '-0.018', '-0.030', '-0.090', '-0.519', '-1.585', '-5.626'),
        30: ('-0.003', '-0.010', '-0.022', '-0.068', '-0.379', '-1.519', '-7.635'),
        32: ('-0.002', '-0.006', '-0.021', '-0.050', '-0.284', '-1.295', '-8.794'),
        34: ('-0.001', '-0.004', '-0.018', '-0.037', '-0.259', '-1.150', '-5.252'),
        36: ('-0.000', '-0.003', '-0.014', '-0.028', '-0.217', '-1.043', '-7.396'),
    },
    ('8/5', 1): {
        16: ('0.068', '1.682', '6.044', '10.817', '25.195', '44.367', '87.504'),
        20: ('0.037', '1.527', '6.945', '12.925', '30.898', '54.863', '108.784'),
        24: ('0.024', '1.339', '7.809', '14.992', '36.560', '65.318', '130.023'),
        28: ('0.006', '1.134', '8.650', '17.034', '42.197', '75.748', '151.237'),
        30: ('0.003', '1.037', '9.065', '18.049', '45.009', '80.957', '161.838'),
        32: ('0.002', '0.945', '9.476', '19.060', '47.818', '86.162', '172.435'),
        34: ('0.001', '0.857', '9.885', '20.069', '50.624', '91.364', '183.030'),
        36: ('0.001', '0.775', '10.292', '21.075', '53.428', '96.564', '193.622'),
    },
    ('3419/2000', 0): {
        16: ('-0.030', '0.043', '0.169', '0.042', '-1.797', '-5.628', '-13.367'),
        20: ('-0.020', '-0.090', '-0.120', '-0.305', '-1.635', '-5.135', '-14.587'),
        24: ('-0.021', '-0.057', '-0.102', '-0.186', '-1.083', '-3.466', '-13.604'),
        28: ('-0.006', '-0.021', '-0.045', '-0.130', '-0.386', '-1.281', '-6.670'),
        30: ('-0.003', '-0.006', '-0.028', '-0.084', '-0.225', '-1.539', '-9.366'),
        32: ('-0.002', '-0.002', '-0.029', '-0.053', '-0.106', '-1.227', '-10.950'),
        34: ('-0.001', '-0.002', '-0.025', '-0.035', '-0.145', '-1.105', '-5.909'),
        36: ('-0.000', '-0.001', '-0.019', '-0.024', '-0.133', '-0.987', '-9.122'),
    },
    ('3419/2000', 1): {
        16: ('0.112', '2.613', '7.783', '13.146', '29.252', '50.727', '99.046'),
        20: ('0.070', '2.701', '9.186', '15.895', '36.027', '62.871', '123.270'),
        24: ('0.043', '2.751', '10.572', '18.624', '42.783', '74.996', '147.474'),
        28: ('0.013', '2.779', '11.949', '21.344', '49.530', '87.111', '171.669'),
        30: ('0.007', '2.793', '12.635', '22.702', '52.901', '93.167', '183.765'),
        32: ('0.005', '2.806', '13.321', '24.059', '56.271', '99.222', '195.859'),
        34: ('0.003', '2.819', '14.007', '25.416', '59.641', '105.276', '207.954'),
        36: ('0.002', '2.831', '14.692', '26.772', '63.011', '111.330', '220.047'),
    },
}

FACTORS: dict[str, tuple[str, ...]] = {
    '8/5': ('2.852', '2.968', '3.045', '3.096', '3.115', '3.131', '3.143', '3.154'),
    '3419/2000': ('2.302', '2.340', '2.358', '2.367', '2.369', '2.371', '2.372', '2.373'),
}


def read_histograms(path: Path) -> tuple[int, int, Histograms]:
    """Return the bit length, the interval and the histograms of one output of the program."""
    histograms: Histograms = {}
    with path.open() as handle:
        words = handle.readline().split()
        bits, mirror = int(words[1]), int(words[3])
        if int(words[5]) != 1 << bits or int(words[7]) != 0:
            raise ValueError(f'{path.name}: the run is not complete')
        current: dict[int, int] = {}
        for line in handle:
            words = line.split()
            if words[0] == 'L':
                current = histograms.setdefault(int(words[1]), {})
            else:
                current[int(words[0])] = int(words[1])
    return bits, mirror, histograms


def retained(bits: int, mirror: int) -> Histograms:
    """Return the retained histograms of one interval at one size."""
    return read_histograms(ASSETS / f'mixed_{bits}_{mirror}.txt')[2]


def replay(bits: int, mirror: int) -> Histograms:
    """Return the histograms of one interval, one step of the map at a time."""
    starts = range(-(1 << bits), 0) if mirror else range(1 << bits)
    counts: dict[int, Counter[int]] = {horizon: Counter() for horizon in HORIZONS}
    for n in starts:
        x, odd, step = n, 0, 0
        for horizon in HORIZONS:
            while step < horizon * bits:
                if x % 2:
                    odd += 1
                    x = (3 * x + 1) // 2
                else:
                    x //= 2
                step += 1
            counts[horizon][odd] += 1
    return {horizon: dict(counts[horizon]) for horizon in HORIZONS}


def build(checker: Checker) -> Path | None:
    """Compile the program and return its path, or None without a compiler."""
    compiler = shutil.which('cc')
    checker.check('a C compiler is available', compiler is not None)
    if compiler is None:
        return None
    OUTPUT.mkdir(exist_ok=True)
    binary = OUTPUT / 'mixed'
    subprocess.run(  # noqa: S603 -- the compiler on this folder's own source, no shell
        [compiler, '-O2', '-o', str(binary), str(SOURCE), '-lpthread'], check=True
    )
    return binary


def run(binary: Path, bits: int, mirror: int) -> Path:
    """Run the program on one interval and return the path of its output."""
    out = OUTPUT / f'mixed_{bits}_{mirror}.txt'
    with out.open('w') as handle:
        subprocess.run(  # noqa: S603 -- the program just compiled, no shell
            [str(binary), str(bits), str(mirror), '4'], check=True, stdout=handle
        )
    return out


def check_program(checker: Checker, binary: Path, replay_bits: int, sizes: tuple[int, ...]) -> None:
    """Check the program against the definition, and the retained files against the program."""
    for mirror in (0, 1):
        computed = read_histograms(run(binary, replay_bits, mirror))[2]
        checker.check(
            f'the program agrees with the map applied step by step, {replay_bits} bits, interval {mirror}',
            computed == replay(replay_bits, mirror),
        )
    for bits in sizes:
        for mirror in (0, 1):
            name = f'mixed_{bits}_{mirror}.txt'
            checker.check(
                f'the program, run again, writes {name} byte for byte',
                run(binary, bits, mirror).read_bytes() == (ASSETS / name).read_bytes(),
            )


def numerator(length: int, counts: dict[int, int], z: Fraction) -> int:
    """Return the sum of count[a] p^a q^(length - a) for z = p/q."""
    p, q = z.numerator, z.denominator
    return sum(count * p**odd * q ** (length - odd) for odd, count in counts.items())


def log2_ball(x: arb) -> arb:
    """Return log2 of a positive ball."""
    return x.log() / arb(2).log()


def entry(bits: int, horizon: int, counts: dict[int, int], z: Fraction) -> arb:
    """Return log2 of the mass over the free-letter value."""
    length = horizon * bits
    total = arb(numerator(length, counts, z))
    return log2_ball(total) + length - bits - length * log2_ball(arb(z.numerator + z.denominator))


def factor(bits: int, horizon: int, counts: dict[int, int], z: Fraction) -> arb:
    """Return log2 of the mass over z^(L h)."""
    length = horizon * bits
    return log2_ball(arb(numerator(length, counts, z))) - length * log2_ball(arb(z.numerator))


def check_files(checker: Checker) -> None:
    """Check the totals of the retained files and the exact value at the horizon 1."""
    complete = True
    free = True
    for bits in SIZES:
        for mirror in (0, 1):
            size, flag, histograms = read_histograms(ASSETS / f'mixed_{bits}_{mirror}.txt')
            complete = complete and (size, flag) == (bits, mirror) and tuple(histograms) == HORIZONS
            complete = complete and all(sum(counts.values()) == 1 << bits for counts in histograms.values())
            for z in TILTS.values():
                free = free and numerator(bits, histograms[1], z) == (z.numerator + z.denominator) ** bits
    checker.check('each horizon of each retained file counts 2^h starts', complete)
    checker.check('at the horizon 1 the mass is exactly 2^h ((1 + z)/2)^h, both intervals, both tilts', free)


def check_tables(checker: Checker) -> None:
    """Check every entry of the four tables of the page to three decimals."""
    for (name, mirror), rows in TABLES.items():
        z = TILTS[name]
        good = tuple(rows) == SIZES
        for bits, cells in rows.items():
            histograms = retained(bits, mirror)
            for horizon, cell in zip(COLUMNS, cells, strict=True):
                value = entry(bits, horizon, histograms[horizon], z)
                good = good and bool(abs(value - arb(cell)) < arb('0.00051'))
        interval = 'the mirror interval' if mirror else 'the interval [0, 2^h)'
        checker.check(f'the table of the page at z = {name} on {interval}, to three decimals', good)


def small_masses(bits: int, z: Fraction) -> tuple[int, int]:
    """Return the mass and the free-letter value at the horizon 3 on [0, 2^h), on one denominator."""
    length = 3 * bits
    counts: Counter[int] = Counter()
    for n in range(1 << bits):
        x, odd = n, 0
        for _ in range(length):
            odd += x % 2
            x = (3 * x + 1) // 2 if x % 2 else x // 2
        counts[odd] += 1
    return numerator(length, counts, z) << length, (z.numerator + z.denominator) ** length << bits


def check_positive(checker: Checker) -> None:
    """Check the signs of the entries on [0, 2^h) by integer comparison."""
    below = True
    for z in TILTS.values():
        for bits in SIZES[1:]:
            histograms = retained(bits, 0)
            for horizon in COLUMNS:
                length = horizon * bits
                mass = numerator(length, histograms[horizon], z) << length
                below = below and mass < (z.numerator + z.denominator) ** length << bits
    checker.check('on [0, 2^h) the mass is below the free-letter value from 20 bits on', below)
    above = True
    slack = True
    histograms = retained(16, 0)
    for z in TILTS.values():
        for horizon in (3, 4, 5):
            length = horizon * 16
            mass = numerator(length, histograms[horizon], z) << length
            free = (z.numerator + z.denominator) ** length << 16
            above = above and mass > free
            if horizon == 3:
                slack = slack and mass**100 < free**100 << 16
    checker.check('at 16 bits it is above it at the horizons 3, 4 and 5', above)
    checker.check('at 16 bits and the horizon 3 it is below 2^(h/100) times it', slack)
    z = TILTS['8/5']
    small = {bits: small_masses(bits, z) for bits in range(7, 16)}
    checker.check(
        'at the horizon 3 and z = 8/5 it is above 2^(h/100) times it for 7 <= h <= 14, and not at h = 15',
        all(mass**100 > free**100 << bits for bits, (mass, free) in small.items() if bits <= 14)
        and small[15][0] ** 100 < small[15][1] ** 100 << 15,
    )
    entries = {bits: log2_ball(arb(mass) / arb(free)) for bits, (mass, free) in small.items()}
    checker.check(
        'the entry there is largest at h = 9, where it is 0.422',
        all(bool(entries[9] > entries[bits]) for bits in entries if bits != 9)
        and bool(abs(entries[9] - arb('0.422')) < arb('0.00051')),
    )


def check_mirror(checker: Checker) -> None:
    """Check the lower bound from the start -1, the slopes and the factor on the mirror interval."""
    alone = True
    for bits in SIZES:
        histograms = retained(bits, 1)
        for horizon in HORIZONS:
            alone = alone and histograms[horizon].get(horizon * bits) == 1
            alone = alone and max(histograms[horizon]) == horizon * bits
    checker.check('on the mirror interval exactly one start has every letter odd, at every horizon', alone)
    gains = {name: log2_ball(arb(2 * z.numerator) / (z.numerator + z.denominator)) for name, z in TILTS.items()}
    checker.check(
        'the thresholds 1/log2(2z/(1+z)) are 3.3382... and 2.9802...',
        bool(abs(1 / gains['8/5'] - arb('3.33823')) < arb('1e-5'))
        and bool(abs(1 / gains['3419/2000'] - arb('2.98020')) < arb('1e-5')),
    )
    low, high = SIZES[-2], SIZES[-1]
    slopes = {
        (name, horizon): (
            entry(high, horizon, retained(high, 1)[horizon], z) - entry(low, horizon, retained(low, 1)[horizon], z)
        )
        / (high - low)
        for name, z in TILTS.items()
        for horizon in COLUMNS
    }
    checker.check(
        f'from the horizon 4 on, the growth per bit from {low} to {high} bits is above L log2(2z/(1+z)) - 1 by less'
        ' than 0.007',
        all(
            bool(slopes[name, horizon] > horizon * gains[name] - 1)
            and bool(slopes[name, horizon] < horizon * gains[name] - 1 + arb('0.007'))
            for name in TILTS
            for horizon in COLUMNS
            if horizon >= 4
        ),
    )
    checker.check(
        'at the horizon 3 it is negative at 8/5 and between 0.006 and 0.007 at 3419/2000',
        bool(slopes['8/5', 3] < 0)
        and bool(slopes['3419/2000', 3] > arb('0.006'))
        and bool(slopes['3419/2000', 3] < arb('0.007')),
    )
    same = True
    near = True
    pinned = True
    for name, z in TILTS.items():
        for bits, cell in zip(SIZES, FACTORS[name], strict=True):
            histograms = retained(bits, 1)
            fifth, eighth, twelfth, last = (
                factor(bits, horizon, histograms[horizon], z) for horizon in (5, 8, 12, 21)
            )
            same = same and bool(abs(twelfth - eighth) < arb('1e-5')) and bool(abs(last - eighth) < arb('1e-5'))
            near = near and bool(fifth > eighth) and bool(fifth < eighth + arb('0.002'))
            pinned = pinned and bool(abs(eighth - arb(cell)) < arb('0.00051'))
    checker.check('the mass over z^(L h) is the same at the horizons 8, 12 and 21 to five decimals', same)
    checker.check('at the horizon 5 it is larger by less than 0.002', near)
    checker.check('its values at the horizon 8 agree with the page to three decimals', pinned)


def share(bits: int, odd: int, z: Fraction) -> tuple[int, Fraction]:
    """Return the number of starts of [0, 2^h) with that odd count at the horizon 21, and their share."""
    counts = retained(bits, 0)[21]
    length = 21 * bits
    part = numerator(length, {odd: counts[odd]}, z)
    return counts[odd], Fraction(part, numerator(length, counts, z))


def check_long_horizon(checker: Checker) -> None:
    """Check that a few starts carry the mass at the horizon 21 on [0, 2^h)."""
    z = TILTS['8/5']
    starts, part = share(28, 356, z)
    checker.check(
        'at 28 bits nine starts with 356 odd terms carry more than 77% of the mass at the horizon 21',
        starts == 9 and part > Fraction(77, 100) and max(retained(28, 0)[21]) == 356,
    )
    starts, part = share(34, 440, z)
    checker.check(
        'at 34 bits one start with 440 odd terms carries more than 63% of it',
        starts == 1 and part > Fraction(63, 100) and max(retained(34, 0)[21]) == 440,
    )
    shares = [share(36, odd, z) for odd in range(453, 458)]
    checker.check(
        'at 36 bits the sixty starts with 453 to 457 odd terms carry more than 67% of it, none above 4%',
        sum(starts for starts, _ in shares) == 60
        and sum(part for _, part in shares) > Fraction(67, 100)
        and all(part < Fraction(4, 100) * starts for starts, part in shares)
        and max(retained(36, 0)[21]) == 457,
    )


def shortcut(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def stays_above(bound: int, steps: int) -> bool:
    """Check (3n + 1)^a >= 2^j n^a whenever the first j + 1 terms of n are at least n."""
    for n in range(2, bound):
        x, odd = n, 0
        for j in range(1, steps + 1):
            odd += x % 2
            x = shortcut(x)
            if x < n:
                break
            if (3 * n + 1) ** odd < 2**j * n**odd:
                return False
    return True


def cycle(start: int) -> tuple[int, int]:
    """Return the length of the cycle through a periodic point and its number of odd terms."""
    x, length, odd = start, 0, 0
    while True:
        odd += x % 2
        x = shortcut(x)
        length += 1
        if x == start:
            return length, odd


def check_consequence(checker: Checker) -> None:
    """Check the constants of the consequence and its deterministic step."""
    theta = 1 / log2_ball(arb(3))
    tilt = theta / (1 - theta)
    eta = 1 + theta * log2_ball(theta) + (1 - theta) * log2_ball(1 - theta)
    checker.check(
        'theta/(1 - theta) = 1.70951..., within 10^-4 of 3419/2000',
        bool(abs(tilt - arb('1.70951')) < arb('1e-5')) and bool(abs(tilt - arb(3419) / 2000) < arb('1e-4')),
    )
    checker.check('eta* = 1 - H_2(theta) = 0.0500444...', bool(abs(eta - arb('0.0500444')) < arb('1e-7')))
    rational = arb(3419) / 2000
    checker.check(
        '((1 + z)/2) z^(-theta) is 2^(-eta*) at that tilt, and 2^(-eta) with eta* - eta < 10^-10 at 3419/2000',
        bool(abs(log2_ball((1 + tilt) / 2) - theta * log2_ball(tilt) + eta) < arb('1e-40'))
        and bool(abs(log2_ball((1 + rational) / 2) - theta * log2_ball(rational) + eta) < arb('1e-10')),
    )
    checker.check(
        '21 eta* - 1 = 0.0509... and 20 eta* - 1 = 0.0008...',
        bool(abs(21 * eta - 1 - arb('0.05093')) < arb('1e-5')) and bool(abs(20 * eta - 1 - arb('0.00089')) < arb('1e-5')),
    )
    checker.check(
        'a start below 2^12 whose first j + 1 terms are at least itself has (3n + 1)^a >= 2^j n^a, j <= 300',
        stays_above(1 << 12, 300),
    )
    beta = log2_ball(arb(3))
    odds = arb(8) / 13
    entropy = -odds * log2_ball(odds) - (1 - odds) * log2_ball(1 - odds)
    drop = 3 * beta * odds - 2
    terms = odds / (2 * (1 - beta * odds)) + 3 * odds
    exponent = 1 - (3 * (1 - entropy) - arb(1) / 100) / 2
    checker.check(
        'at the horizon 3: 3 H_2(8/13) - 2 = 0.88370..., 3 beta p - 2 = 0.92608..., and ten tests reach H/2',
        bool(abs(3 * entropy - 2 - arb('0.883709')) < arb('1e-6'))
        and bool(abs(drop - arb('0.926084')) < arb('1e-6'))
        and bool(drop**10 < arb(1) / 2),
    )
    checker.check(
        'the tests read at most 14.33... H odd terms, below 16 H',
        bool(abs(terms - arb('14.33444')) < arb('1e-5')) and bool(terms < 16),
    )
    checker.check(
        'theta = 0.94685... at eps = 1/100, below H_2(theta) = 0.94995..., and below it for eps < 0.0162',
        bool(abs(exponent - arb('0.946854')) < arb('1e-6'))
        and bool(abs(1 - eta - arb('0.949955')) < arb('1e-6'))
        and bool(3 * (1 - entropy) - 2 * eta > arb('0.0162'))
        and bool(3 * (1 - entropy) - 2 * eta < arb('0.0163')),
    )
    checker.check(
        'the cycles of -5 and -17 have 2 odd terms in 3 and 7 in 11',
        cycle(-5) == (3, 2) and cycle(-17) == (11, 7) and shortcut(-1) == -1,
    )


def check_limits(checker: Checker) -> None:
    """Check the constants of the two limits for a bound on every interval."""
    beta = log2_ball(arb(3))
    kappa = 1 / (2 - beta)
    crit = 1 / beta
    checker.check(
        'kappa/(1 - p*) = 6.52835..., and kappa log2(4/3) = 1',
        bool(abs(kappa / (1 - crit) - arb('6.528353')) < arb('1e-6'))
        and bool(abs(kappa * log2_ball(arb(4) / 3) - 1) < arb('1e-40')),
    )
    pins = {'8/5': '3.995905', '3419/2000': '3.502586'}
    good = True
    for name, z in TILTS.items():
        tilt = arb(z.numerator) / z.denominator
        horizon = 1 / ((1 - crit) * log2_ball(tilt))
        good = good and bool(abs(horizon - arb(pins[name])) < arb('1e-6'))
        gain = log2_ball(2 * tilt / (1 + tilt))
        saving = crit * log2_ball(tilt) - log2_ball((1 + tilt) / 2)
        # the loss forced by the start -1 meets the critical saving exactly at that horizon
        good = good and bool(abs(horizon * gain - 1 - horizon * saving) < arb('1e-40'))
        # and the loss forced by the merging starts meets it at kappa/(1 - p*)
        last = kappa / (1 - crit)
        good = good and bool(abs(last * gain - kappa * log2_ball(tilt) - last * saving) < arb('1e-40'))
    checker.check(
        'the start -1 stops a uniform bound at 3.995... (z = 8/5) and 3.502... (z = 3419/2000); the merging'
        ' starts at kappa/(1 - p*) for both',
        good,
    )
    tilt = arb(8) / 5
    step = crit * log2_ball(tilt) - log2_ball((1 + tilt) / 2)
    checker.check(
        'the critical saving per step at z = 8/5 is 0.0493...',
        bool(abs(step - arb('0.049304')) < arb('1e-6')),
    )
    checker.check(
        'at z = 8/5 the critical saving is 0.0655... at the horizon 133/100 and 0.0892... at 181/100, above the'
        ' losses 0.009701 and 0.069494 of clause (e) of L13533',
        bool(abs(arb(133) / 100 * step - arb('0.065574')) < arb('1e-6'))
        and bool(abs(arb(181) / 100 * step - arb('0.089240')) < arb('1e-6'))
        and bool(arb(133) / 100 * step > arb('0.009701'))
        and bool(arb(181) / 100 * step > arb('0.069494')),
    )


HIGH_SIZES = (16, 20, 22, 24, 26, 28, 30)
HIGH_SHARES = ('0.606', '0.672', '0.704', '0.737', '0.755', '0.777', '0.791')
HIGH_STARTS = (8317, 117464, 436329, 1711645, 6249277, 24360454, 92915323)


def read_high(path: Path) -> tuple[int, dict[int, int], dict[int, int]]:
    """Return the threshold and the two histograms of one output of util/high_end.c."""
    lines = path.read_text().split('\n')
    words = lines[0].split()
    if int(words[5]) != 0:
        raise ValueError(f'{path.name}: the run is not complete')
    rows = [tuple(int(word) for word in line.split()) for line in lines[1:] if line]
    return int(words[3]), {odd: count for odd, count, _ in rows}, {odd: count for odd, _, count in rows if count}


def check_endpoints(checker: Checker, replay_bits: int, sizes: tuple[int, ...]) -> None:
    """Check the endpoint of a start, the bound by size, and the starts that end high."""
    good = True
    for bits in range(1, 11):
        for r in range(1 << bits):
            x, odd = r, 0
            for _ in range(bits):
                odd += x % 2
                x = shortcut(x)
            for k in range(-3, 4):
                y = r + (k << bits)
                for _ in range(bits):
                    y = shortcut(y)
                good = good and k * 3**odd <= y < (k + 1) * 3**odd
    checker.check('k 3^a <= T^h(r + 2^h k) < (k + 1) 3^a for h <= 10, every r and -3 <= k <= 3', good)
    good = True
    for n in range(1, 1 << 12):
        x, odd = n, 0
        for q in range(1, 61):
            odd += x % 2
            x = shortcut(x)
            good = good and 3**odd * n <= 2**q * x
    checker.check('3^(a_q(n)) n <= 2^q T^q(n) for 1 <= n < 2^12 and q <= 60', good)
    z = TILTS['8/5']
    tilt = arb(8) / 5
    cutoff = (3 * log2_ball((1 + tilt) / 2) + arb(1) / 100) / (tilt.log() / arb(3).log()) - 2
    checker.check('v_0 = (3 D(8/5) + 1/100)/log_3(8/5) - 2 = 0.67763...', bool(abs(cutoff - arb('0.677636')) < arb('1e-6')))
    shares = True
    agree = True
    for bits, pin, starts in zip(HIGH_SIZES, HIGH_SHARES, HIGH_STARTS, strict=True):
        threshold, every, high = read_high(ASSETS / f'high_end_{bits}.txt')
        power = (arb(2).log() * cutoff * bits).exp()
        shares = shares and bool(power > threshold) and bool(power < threshold + 1)
        length = 3 * bits
        part = Fraction(numerator(length, high, z), numerator(length, every, z))
        shares = shares and sum(high.values()) == starts
        shares = shares and abs(part - Fraction(pin)) < Fraction(51, 100000)
        if bits in SIZES:
            agree = agree and every == retained(bits, 0)[3]
    checker.check('the thresholds, shares and numbers of the starts that end above 2^(v_0 h) agree with the page', shares)
    checker.check('the second program and the first give one histogram at the horizon 3, 16 to 30 bits', agree)
    threshold, every, high = read_high(ASSETS / f'high_end_{replay_bits}.txt')
    counts: Counter[int] = Counter()
    above: Counter[int] = Counter()
    for n in range(1 << replay_bits):
        x, odd = n, 0
        for _ in range(3 * replay_bits):
            odd += x % 2
            x = shortcut(x)
        counts[odd] += 1
        if x > threshold:
            above[odd] += 1
    checker.check(
        f'the map applied step by step gives the retained split at {replay_bits} bits',
        dict(counts) == every and dict(above) == high,
    )
    compiler = shutil.which('cc')
    if compiler is not None:
        OUTPUT.mkdir(exist_ok=True)
        binary = OUTPUT / 'high_end'
        subprocess.run(  # noqa: S603 -- the compiler on this folder's own source, no shell
            [compiler, '-O2', '-o', str(binary), str(HERE / 'util' / 'high_end.c'), '-lpthread'], check=True
        )
        same = True
        for bits in sizes:
            name = f'high_end_{bits}.txt'
            limit = read_high(ASSETS / name)[0]
            done = subprocess.run(  # noqa: S603 -- the program just compiled, no shell
                [str(binary), str(bits), str(limit), '4'], check=True, capture_output=True
            )
            same = same and done.stdout == (ASSETS / name).read_bytes()
        checker.check(f'util/high_end.c, run again at {sizes}, writes the retained files byte for byte', same)


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    ctx.prec = 200
    binary = build(checker)
    if binary is not None:
        check_program(checker, binary, 10 if args.quick else 16, (16,) if args.quick else (16, 20, 24))
    check_files(checker)
    check_tables(checker)
    check_positive(checker)
    check_mirror(checker)
    check_long_horizon(checker)
    check_consequence(checker)
    check_limits(checker)
    check_endpoints(checker, 16, (16,) if args.quick else (16, 20, 22))
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
