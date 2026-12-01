#!/usr/bin/env python3
"""Checks for the census of the count E_(A,L) of L13523 and for its model.

For an odd start y, the odd terms of its orbit are y_0 = y, y_1, ..., with
y_(i+1) = (3 y_i + 1) / 2^(e_i), e_i the exponent of 2 in 3 y_i + 1, and G_i
is the number of k < i with e_k > 1. With b the bit length of y, the start
is counted at (A, L) when some q with L b <= q <= L (b + 1) has its first q
odd terms consumed before any state of the shortcut orbit repeats and
q - i > A (G_(q-1) - G_i) for every 0 <= i < q. A prefix q with these two
properties is a passing prefix. The slopes are A = a/20 for a = 40, ..., 45,
and the tests are done in integers: 20 (q - i) > a (G_(q-1) - G_i).

Checks:

1. The definition, replayed. For every odd y below 2^16 the shortcut orbit
   is followed state by state, with the set of states seen, to the first
   repeated state. The passing prefixes are found at every slope; for
   y < 2^11 the test is evaluated for every pair (i, q) as the definition
   states it, and it agrees with the running-maximum form used above that.
   The counts at the horizons 2 to 12 and 16 to 32, the least counted
   start, the longest passing prefix and the largest number of odd terms
   are formed by bit length and compared with every row of the two
   retained tables up to 16 bits.
2. The program. util/census.c is compiled and run on every odd start below
   2^30 (the horizons from 8) and below 2^27 (the horizons from 2), and
   every row it writes is compared with the retained tables. The rows of
   the retained tables above these bounds, up to 40 and 35 bits, come from
   the same program and are not recomputed here.
3. The figures quoted on the page, recomputed from the retained tables:
   the counts below 2^B at the horizon 8 and at the horizons 2 to 12, the
   starts counted at the horizon 12, the absence of any counted start at a
   horizon of 16 or more, the largest number of odd terms, and the largest
   ratio of a passing prefix to the bit length. The two tables agree on
   every row they share.
4. The model, in ball arithmetic. The exponent 1 - L D(A, L), with D the
   least relative entropy of a law of one letter with mean at most
   log2 3 + 1/L and with the letters above 1 of frequency at most 1/A,
   against the law P(e = k) = 2^(-k): its values to four decimals, its
   zero between 17.5957 and 17.5959, and the agreement of that zero with
   the constant 41.677647 of the random-walk model of Lagarias and Weiss,
   which is (17.5958 log2 3 + 1) / log 2.
5. The measured exponents of growth, from the retained tables, against the
   model: within 0.04 of it at the horizon 8 on the last two steps of five
   bits, at every slope; within 0.035 at the slope 2 and the horizons 2 to
   8 from 30 to 35 bits; below it by less than 0.065 at the slope 9/4
   there. These are statements about the retained data, with floating
   point logarithms. And the model at finite size: util/model_counts.py
   computes the model's expected count of the starts of one bit length by
   dynamic programming, in floating point; at 25 and 30 bits the census is
   1.0 to 1.15 times it at the horizons 2 and 3, and 0.15 to 0.20 times it
   at the horizon 8, at the slope 2.
6. The delay records. assets/delay_figures.txt holds 26 figures cited from
   a table of confirmed delay records: for each b from 41 to 65 the last
   record below 2^b, and the last record of the table. Their delays under
   the ordinary map are recomputed. If every number below 2^b has a delay
   at most that of the cited record, which is what the table asserts, then
   a start of b bits below the last record has at most F(b) odd terms,
   where F(b) is computed with integers from that delay. F(b) < 15 b for
   every b from 41 to 66, the largest F(b) is 926, and the largest ratio
   is 851/57. Up to 40 bits the census itself gives at most 507 odd terms
   and fewer than 14 b.

What the run cannot show. The counts are data up to 40 bits; they prove no
bound for the count. The model is a heuristic and is not a theorem. Check 6
does not test that the cited numbers are records, nor that no number below
one of them has a larger delay: that rests on the table they were read
from, which is not held.

The run needs a C compiler with unsigned __int128. Compiled programs and
their outputs go to the ignored folder output/. With --quick the replay
stops at 2^13 and the program runs below 2^22.

Run from the repository root:

    uv run --no-sync python \
        wiki/research/g1_tower/power_saving_count_l13523/evidence/main.py

Runtime: under a minute; with --quick, a few seconds.
"""

from __future__ import annotations

import math
import shutil
import subprocess
import sys
from pathlib import Path

from flint import arb, ctx
from util import model_counts

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ASSETS = HERE / 'assets'
OUTPUT = HERE / 'output'
SOURCE = HERE / 'util' / 'census.c'

SLOPES = (40, 41, 42, 43, 44, 45)
FIRST_GRID = (8, 12, 16, 20, 24, 28, 32)
SMALL_GRID = (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 16, 20, 24, 28, 32)

Census = tuple[dict, dict, dict]


def read_census(path: Path, bits: int | None = None) -> tuple[int, Census]:
    """Return the bound of a table and its rows, up to a bit length if one is given."""
    terms, best, count = {}, {}, {}
    bound = 0
    with path.open() as handle:
        for line in handle:
            words = line.split()
            if words[0] in ('bound', 'processed'):
                bound = int(words[1]) if words[0] == 'bound' else int(words[5])
                continue
            b = int(words[1])
            if bits is not None and b > bits:
                continue
            if words[0] == 'terms':
                terms[b] = (int(words[2]), int(words[3]))
            elif words[0] == 'best':
                best[(b, int(words[2]))] = (int(words[3]), int(words[4]))
            elif words[0] == 'count':
                count[(b, int(words[2]), int(words[3]))] = (
                    int(words[4]),
                    int(words[5]),
                )
    return bound, (terms, best, count)


def odd_states(y: int) -> list[int]:
    """Return the odd states of the shortcut orbit of y before its first repeated state."""
    seen = set()
    odd = []
    x = y
    while x not in seen:
        seen.add(x)
        if x % 2:
            odd.append(x)
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return odd


def passing_prefixes(gaps: list[int], a: int, direct: bool) -> list[int]:
    """Return the passing prefixes q at the slope a/20, for the gap counts G_0, ..., G_F."""
    terms = len(gaps) - 1
    if direct:
        return [
            q
            for q in range(1, terms + 1)
            if all(20 * (q - i) > a * (gaps[q - 1] - gaps[i]) for i in range(q))
        ]
    passing = []
    largest = None
    for q in range(1, terms + 1):
        value = 20 * (q - 1) - a * gaps[q - 1]
        if largest is None or value > largest:
            largest = value
        if 20 * q - a * gaps[q - 1] > largest:
            passing.append(q)
    return passing


def replay(bits: int, direct_bits: int) -> tuple[Census, bool]:
    """Form the census of the odd starts below 2^bits from the definition."""
    terms, best, count = {}, {}, {}
    forms_agree = True
    for y in range(1, 2**bits, 2):
        odd = odd_states(y)
        b = y.bit_length()
        if b not in terms or len(odd) > terms[b][0]:
            terms[b] = (len(odd), y)
        gaps = [0]
        for x in odd:
            z = 3 * x + 1
            gaps.append(gaps[-1] + (1 if z % 4 == 0 else 0))
        for a in SLOPES:
            passing = passing_prefixes(gaps, a, direct=False)
            if b <= direct_bits:
                forms_agree = forms_agree and passing == passing_prefixes(
                    gaps, a, direct=True
                )
            longest = passing[-1] if passing else 0
            if (b, a) not in best or longest > best[(b, a)][0]:
                best[(b, a)] = (longest, y if longest else 0)
            marks = set(passing)
            for horizon in SMALL_GRID:
                if any(q in marks for q in range(horizon * b, horizon * (b + 1) + 1)):
                    key = (b, a, horizon)
                    count[key] = (
                        count.get(key, (0, y))[0] + 1,
                        count.get(key, (0, y))[1],
                    )
    return (terms, best, count), forms_agree


def same_rows(table: Census, other: Census, bits: int, grid: tuple[int, ...]) -> bool:
    """Return whether two censuses agree on every row up to a bit length, on a grid."""
    for b in range(1, bits + 1):
        if table[0].get(b) != other[0].get(b):
            return False
        for a in SLOPES:
            if table[1].get((b, a)) != other[1].get((b, a)):
                return False
            for horizon in grid:
                if table[2].get((b, a, horizon)) != other[2].get((b, a, horizon)):
                    return False
    return True


def check_replay(checker: Checker, bits: int) -> None:
    """Check the retained tables against the definition, on the small starts."""
    direct_bits = 11
    census, forms_agree = replay(bits, direct_bits)
    checker.check(
        f'the suffix test for every pair (i, q) agrees with its running-maximum form, y < 2^{direct_bits}',
        forms_agree,
    )
    _, first = read_census(ASSETS / 'census_40.txt', bits)
    _, small = read_census(ASSETS / 'census_small_35.txt', bits)
    checker.check(
        f'the table of the horizons from 8 agrees with the replay up to {bits} bits',
        same_rows(first, census, bits, FIRST_GRID),
    )
    checker.check(
        f'the table of the horizons from 2 agrees with the replay up to {bits} bits',
        same_rows(small, census, bits, SMALL_GRID),
    )


def check_program(checker: Checker, first_bits: int, small_bits: int) -> None:
    """Compile the census program, run it, and compare its rows with the retained tables."""
    compiler = shutil.which('cc')
    checker.check('a C compiler is available', compiler is not None)
    if compiler is None:
        return
    OUTPUT.mkdir(exist_ok=True)
    runs = (
        ('census', [], first_bits, 'census_40.txt', FIRST_GRID),
        ('census_small', ['-DSMALL'], small_bits, 'census_small_35.txt', SMALL_GRID),
    )
    for name, flags, bits, asset, grid in runs:
        binary = OUTPUT / name
        subprocess.run(  # noqa: S603 -- the compiler on this folder's own source, no shell
            [compiler, '-O2', *flags, '-o', str(binary), str(SOURCE)], check=True
        )
        out = OUTPUT / f'{name}_{bits}.txt'
        subprocess.run(  # noqa: S603 -- the program just compiled, no shell
            [str(binary), str(bits), '0', '1', str(out)], check=True
        )
        _, computed = read_census(out)
        _, retained = read_census(ASSETS / asset, bits)
        checker.check(
            f'the program, run below 2^{bits}, reproduces the rows of {asset} up to {bits} bits',
            same_rows(retained, computed, bits, grid),
        )


def total(count: dict, a: int, horizon: int, bound: int) -> int:
    """Return the number of counted odd starts below 2^bound at one slope and horizon."""
    return sum(count.get((b, a, horizon), (0, 0))[0] for b in range(1, bound + 1))


def log2_ball(x: arb) -> arb:
    """Return the base-2 logarithm of a ball."""
    return x.log() / arb(2).log()


def model_cost(horizon: arb, slope: arb) -> arb:
    """Return the least relative entropy D(A, L) of the model, in bits per letter.

    The minimising law has P(1) = 1 - f and P(k) = f (1 - r) r^(k - 2) for
    k >= 2. Its mean is 1 + f / (1 - r), and its relative entropy is
    (1 - f) log2(2 (1 - f)) + f (log2(f (1 - r)) + 2 + (r / (1 - r)) (log2 r + 1)).
    Three cases: neither constraint binds (f = r = 1/2, cost 0); only the mean
    binds (f = r = 1 - 1/mean, the geometric law); the frequency binds
    (f = 1/A), with r = 1/2 when the mean is then slack and
    r = 1 - f / (mean - 1) otherwise.
    """
    half = arb(1) / 2
    mean = log2_ball(arb(3)) + 1 / horizon
    cap = 1 / slope
    ratio = half if bool(mean > 2) else 1 - 1 / mean
    if not (bool(mean > 2) or bool(mean < 2)):
        raise ValueError('the model cannot decide whether the mean constraint binds')
    if bool(ratio <= cap):
        frequency = tail = ratio
    elif bool(ratio > cap):
        frequency = cap
        slack = 1 - cap / (mean - 1)
        if bool(slack >= half):
            tail = half
        elif bool(slack < half):
            tail = slack
        else:
            raise ValueError('the model cannot decide whether the tail is tilted')
    else:
        raise ValueError('the model cannot decide whether the suffix constraint binds')
    return (1 - frequency) * log2_ball(2 * (1 - frequency)) + frequency * (
        log2_ball(frequency * (1 - tail))
        + 2
        + (tail / (1 - tail)) * (log2_ball(tail) + 1)
    )


def model_exponent(horizon: arb, slope: arb) -> arb:
    """Return the exponent 1 - L D(A, L) of the model."""
    return 1 - horizon * model_cost(horizon, slope)


MODEL = {
    (2, '2'): '1.0000',
    (3, '2'): '0.9925',
    (4, '2'): '0.9571',
    (5, '2'): '0.9063',
    (6, '2'): '0.8471',
    (7, '2'): '0.7826',
    (8, '2'): '0.7147',
    (12, '2'): '0.4253',
    (16, '2'): '0.1225',
    (32, '2'): '-1.1239',
    (2, '9/4'): '0.9822',
    (3, '9/4'): '0.9732',
    (4, '9/4'): '0.9542',
    (5, '9/4'): '0.9063',
    (8, '9/4'): '0.7147',
    (32, '9/4'): '-1.1239',
}


def slope_ball(name: str) -> arb:
    """Return a slope given as an integer or a fraction."""
    if '/' in name:
        top, bottom = name.split('/')
        return arb(int(top)) / int(bottom)
    return arb(int(name))


def check_model(checker: Checker) -> None:
    """Check the values of the model, its zero, and the published constant."""
    ctx.prec = 200
    good = True
    for (horizon, name), value in MODEL.items():
        exponent = model_exponent(arb(horizon), slope_ball(name))
        good = good and bool(abs(exponent - arb(value)) < arb('6e-5'))
    checker.check('the exponents 1 - L D(A, L) of the model, to four decimals', good)
    checker.check(
        'the exponent at slope 2 is positive at L = 17.5957 and negative at L = 17.5959',
        bool(model_exponent(arb('17.5957'), arb(2)) > 0)
        and bool(model_exponent(arb('17.5959'), arb(2)) < 0),
    )
    log3 = log2_ball(arb(3))
    ln2 = arb(2).log()
    low = (arb('41.677647') * ln2 - 1) / log3
    high = (arb('41.677648') * ln2 - 1) / log3
    checker.check(
        'the zero is (gamma log 2 - 1) / log2 3 for a gamma between 41.677647 and 41.677648',
        bool(model_exponent(low, arb(2)) > 0)
        and bool(model_exponent(high, arb(2)) < 0),
    )


def delay_counts(n: int) -> tuple[int, int]:
    """Return the even steps and the odd steps of the ordinary map from n to 1."""
    even = odd = 0
    while n != 1:
        if n % 2:
            n = 3 * n + 1
            odd += 1
        else:
            n //= 2
            even += 1
    return even, odd


def odd_terms_bound(delay: int, bits: int) -> int:
    """Return the largest number of odd terms of a start of that bit length and delay.

    A start N >= 2^(bits - 1) with E even steps and O odd steps to 1 has
    2^E > N 3^O, and E + O is its delay. The bound is 1 plus the largest O with
    2^(bits - 1) 3^O < 2^(delay - O): the first 1 is an odd term.
    """
    odd = 0
    while (3 ** (odd + 1)) << (bits - 1) < 1 << (delay - odd - 1):
        odd += 1
    return odd + 1


def check_records(checker: Checker, census_terms: dict) -> None:
    """Check the cited delay records and the bound they give on the odd terms."""
    figures = {}
    last = 0
    for line in (ASSETS / 'delay_figures.txt').read_text().splitlines():
        if not line or line.startswith('#'):
            continue
        key, value = line.split()
        if key == 'last':
            last = int(value)
        else:
            figures[int(key)] = int(value)
    delays = {b: sum(delay_counts(n)) for b, n in figures.items()}
    checker.check(
        'a cited record below 2^b for each b from 41 to 65; numbers and delays do not decrease',
        sorted(figures) == list(range(41, 66))
        and all(figures[b] < 1 << b for b in figures)
        and all(
            figures[b] <= figures[b + 1] and delays[b] <= delays[b + 1]
            for b in range(41, 65)
        ),
    )
    checker.check(
        'the last record is 46,645,791,847,966,786,687 with delay 2480, after delay 2456',
        last == 46645791847966786687
        and sum(delay_counts(last)) == 2480
        and delays[65] == 2456
        and figures[65] < last < 1 << 66,
    )
    # A start of b bits below the last record has a delay at most that of the
    # last record below 2^b; for b = 66 that record is the one of the line 65.
    bounds = {b: odd_terms_bound(delays[b], b) for b in figures}
    bounds[66] = odd_terms_bound(delays[65], 66)
    checker.check(
        'from the cited records: F(b) < 15 b for b from 41 to 66; the largest F(b) is 926, at 65 bits',
        all(bounds[b] < 15 * b for b in bounds)
        and max(bounds.values()) == bounds[65] == 926,
    )
    checker.check(
        'the largest ratio F(b) / b for b from 41 to 66 is 851 / 57',
        max(bounds, key=lambda b: bounds[b] / b) == 57 and bounds[57] == 851,
    )
    checker.check(
        'from the census: at most 507 odd terms, and fewer than 14 b, at every b up to 40',
        all(
            census_terms[b][0] <= 507 and census_terms[b][0] < 14 * b
            for b in range(1, 41)
        ),
    )


BOUNDS = (20, 25, 30, 35, 40)

# The counts of odd y < 2^B at the horizon 8, for B in BOUNDS, by slope.
HORIZON_8 = {
    40: (15, 793, 9846, 120765, 1578930),
    41: (14, 749, 9476, 115662, 1504647),
    42: (14, 615, 7928, 94371, 1259993),
    43: (14, 515, 6864, 79878, 1066580),
    44: (13, 446, 5939, 66295, 865217),
    45: (11, 320, 4259, 49233, 647331),
}

# Every row of the table at the horizon 12: (bits, slope) -> (count, least start).
HORIZON_12 = {
    (26, 40): (1, 63728127),
    (26, 41): (1, 63728127),
    (26, 42): (1, 63728127),
    (26, 43): (1, 63728127),
    (26, 44): (1, 63728127),
    (26, 45): (1, 63728127),
    (38, 40): (3, 202485402111),
    (38, 41): (2, 202485402111),
    (39, 40): (12, 303728103167),
    (39, 41): (12, 303728103167),
    (39, 42): (5, 303728103167),
    (39, 43): (5, 303728103167),
    (39, 44): (2, 455592154751),
    (40, 40): (21, 568847878633),
    (40, 41): (21, 568847878633),
    (40, 42): (21, 568847878633),
    (40, 43): (20, 568847878633),
    (40, 44): (20, 568847878633),
    (40, 45): (4, 649283563119),
}

# The largest number of odd terms by bit length, with the least start that attains it.
TERMS = {
    26: (358, 63728127),
    27: (358, 127456255),
    28: (360, 226588897),
    29: (363, 268549803),
    30: (371, 670617279),
    31: (379, 1674652263),
    32: (395, 2610744987),
    33: (426, 4890328815),
    34: (456, 13371194527),
    35: (459, 31694683323),
    36: (459, 63389366647),
    37: (464, 133561134663),
    38: (492, 202485402111),
    39: (497, 426635908975),
    40: (507, 989345275647),
}


def check_figures(checker: Checker, first: Census, small: Census) -> None:
    """Check the figures quoted on the page against the retained tables."""
    terms, best, count = first
    checker.check(
        'the counts at the horizon 8 below 2^20, ..., 2^40, at the six slopes',
        all(
            tuple(total(count, a, 8, bound) for bound in BOUNDS) == HORIZON_8[a]
            for a in SLOPES
        ),
    )
    twelve = {(b, a): row for (b, a, horizon), row in count.items() if horizon == 12}
    checker.check(
        'the starts counted at the horizon 12 below 2^40: 37 at the slope 2 and 5 at 9/4',
        twelve == HORIZON_12
        and total(count, 40, 12, 40) == 37
        and total(count, 45, 12, 40) == 5,
    )
    checker.check(
        'no start is counted at a horizon of 16 or more, in either table',
        all(key[2] < 16 for key in count) and all(key[2] < 16 for key in small[2]),
    )
    checker.check(
        'the largest number of odd terms at 26 to 40 bits; at most 507 below 2^40',
        all(terms[b] == TERMS[b] for b in TERMS)
        and max(row[0] for row in terms.values()) == 507,
    )

    def longest(a: int) -> tuple[int, int, int]:
        top = max(range(1, 41), key=lambda b: (best[(b, a)][0] * 1000000) // b)
        return top, best[(top, a)][0], best[(top, a)][1]

    checker.check(
        'the largest ratio of a passing prefix to the bit length: 322/26 at 9/4, 483/38 at 2',
        longest(45) == (26, 322, 63728127)
        and longest(40) == (38, 483, 202485402111)
        and all(best[(b, 45)][0] * 26 <= 322 * b for b in range(1, 41))
        and all(best[(b, 40)][0] * 38 <= 483 * b for b in range(1, 41)),
    )


SMALL_BOUNDS = (20, 25, 30, 35)

# The counts of odd y < 2^B for B in SMALL_BOUNDS, by (slope, horizon).
SMALL_HORIZONS = {
    (40, 2): (112459, 3209302, 92618659, 2718503834),
    (40, 3): (69963, 1719617, 46935455, 1327397715),
    (40, 4): (19604, 495188, 12420657, 310101604),
    (40, 5): (5020, 105158, 2268900, 51324062),
    (40, 6): (810, 18620, 370290, 7237439),
    (40, 7): (104, 3179, 63780, 1003055),
    (40, 8): (15, 793, 9846, 120765),
    (40, 9): (2, 87, 1210, 15962),
    (40, 10): (0, 11, 203, 2387),
    (40, 11): (0, 0, 38, 139),
    (40, 12): (0, 0, 1, 1),
    (45, 2): (63016, 1518967, 37306727, 958697435),
    (45, 3): (37923, 756562, 17324785, 421224732),
    (45, 4): (10591, 220710, 4893474, 108771799),
    (45, 5): (2808, 50889, 931232, 19190615),
    (45, 6): (555, 8297, 156808, 2826207),
    (45, 7): (35, 1565, 27083, 400977),
    (45, 8): (11, 320, 4259, 49233),
    (45, 9): (0, 38, 437, 7540),
    (45, 10): (0, 0, 106, 1161),
    (45, 11): (0, 0, 23, 72),
    (45, 12): (0, 0, 1, 1),
}


def check_small_figures(checker: Checker, first: Census, small: Census) -> None:
    """Check the table of the small horizons and its agreement with the other table."""
    count = small[2]
    checker.check(
        'the counts at the horizons 2 to 12 below 2^20, ..., 2^35, at the slopes 2 and 9/4',
        all(
            tuple(total(count, a, horizon, bound) for bound in SMALL_BOUNDS) == row
            for (a, horizon), row in SMALL_HORIZONS.items()
        ),
    )
    checker.check(
        'the two tables agree on every row they share: 35 bits, the horizons 8 to 32',
        same_rows(first, small, 35, FIRST_GRID),
    )


def growth(count: dict, a: int, horizon: int, low: int, high: int) -> float:
    """Return the exponent of growth of the count between 2^low and 2^high."""
    return math.log2(total(count, a, horizon, high) / total(count, a, horizon, low)) / (
        high - low
    )


def check_finite_model(checker: Checker, small: Census, quick: bool) -> None:
    """Compare the census with the model's count of the starts of one bit length."""
    count = small[2]

    def ratio(bits: int, a: int, horizon: int) -> float:
        return count[(bits, a, horizon)][0] / model_counts.expected(bits, a, horizon)

    checker.check(
        'at 25 bits and the slope 2, the census is 1.0 to 1.15 times the model at the horizons 2 and 3',
        1.0 < ratio(25, 40, 2) < 1.15 and 1.0 < ratio(25, 40, 3) < 1.15,
    )
    checker.check(
        'at 25 bits and the horizon 8, it is 0.15 to 0.20 times the model at the slope 2, 0.11 to 0.16 at 9/4',
        0.15 < ratio(25, 40, 8) < 0.20 and 0.11 < ratio(25, 45, 8) < 0.16,
    )
    if not quick:
        checker.check(
            'at 30 bits and the slope 2: 1.0 to 1.15 times at the horizon 2, 0.15 to 0.20 at the horizon 8',
            1.0 < ratio(30, 40, 2) < 1.15 and 0.15 < ratio(30, 40, 8) < 0.20,
        )


def check_exponents(checker: Checker, first: Census, small: Census) -> None:
    """Compare the measured exponents of growth with the exponents of the model."""
    ctx.prec = 200

    def model(a: int, horizon: int) -> float:
        return float(model_exponent(arb(horizon), arb(a) / 20))

    checker.check(
        'at the horizon 8 the exponents from 30 to 35 and 35 to 40 bits are within 0.04 of the model',
        all(
            abs(growth(first[2], a, 8, low, low + 5) - model(a, 8)) < 0.04
            for a in SLOPES
            for low in (30, 35)
        ),
    )
    checker.check(
        'at the slope 2 and the horizons 2 to 8, the exponent from 30 to 35 bits is within 0.035 of it',
        all(
            abs(growth(small[2], 40, horizon, 30, 35) - model(40, horizon)) < 0.035
            for horizon in range(2, 9)
        ),
    )
    checker.check(
        'at the slope 9/4 and the horizons 2 to 8, it is below the model by less than 0.065',
        all(
            0 < model(45, horizon) - growth(small[2], 45, horizon, 30, 35) < 0.065
            for horizon in range(2, 9)
        ),
    )
    checker.check(
        'at (2, 2), where no saving holds, the measured exponent is still below 0.98',
        growth(small[2], 40, 2, 30, 35) < 0.98 and model(40, 2) == 1.0,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_replay(checker, 13 if args.quick else 16)
    check_program(checker, 22 if args.quick else 30, 22 if args.quick else 27)
    _, first = read_census(ASSETS / 'census_40.txt')
    _, small = read_census(ASSETS / 'census_small_35.txt')
    check_figures(checker, first, small)
    check_small_figures(checker, first, small)
    check_exponents(checker, first, small)
    check_finite_model(checker, small, args.quick)
    check_model(checker)
    check_records(checker, first[0])
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
