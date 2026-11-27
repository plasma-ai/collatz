"""Replay isolated-zero carries, finite-letter returns and cyclic minima.

Run from the repository root:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/cyclic_selection/evidence/main.py

Full domain: all 99 suffix cases of the bounded-zero carry reduction;
an independent exponent-at-most-five check; the seven H/M identities;
the explicit 61-letter component word and 183-letter slope counterexample;
all seven neighboring retained source words; literal integer paths of
depth 1..12; 234 exact positive sample words; fourteen native controls.
Uses exact Python integers/Fractions, standard library and tools.Checker.
Imports the declared neighboring chart_components/evidence/util/core.py
and its retained source-word assets. No private files or cached outputs.
Expected runtime: under two minutes, one process, under 4 GiB.
Every failed check, including carry-state exhaustion, exits nonzero under -O.
The infinite claims additionally require the arguments on the owning pages.
This author replay does not prove a uniform source exclusion or L526.
"""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import gcd
import random

from tools import Checker, evidence_parser
from util.basin import ORDER, search
from util.core import (
    CHARTS,
    compose,
    inputs,
    need,
    numerator,
    physical,
    source,
    trace,
    transport,
)
from util.minima import verify_minimum
from util.paths import finite_path, slope_candidates
from util.selection import ceil, first_lattice_point, minimum_window, section

CHECKER = Checker()
H = F(15709, 19683), F(-10118, 19683)
M = F(15709, 2187), F(5434, 2187)


def check(label, condition):
    need(CHECKER.check(label, bool(condition)), label)


def basins():
    check('multiplicative order of 2/3 modulo 43', ORDER == 21)
    rows = []
    for z in range(5):
        for zeros in combinations(range(7), 4 - z):
            suffix = [0 if i in zeros else 1 for i in range(7)]
            row = search(z, suffix)
            need(row.get('none'), f'unit inverse-basin solution: {row}')
            rows.append(row)
    check('all 99 unbounded-exponent carry cases exclude unit charts', len(rows) == 99)
    check(
        'complete carry coverage and memo-state totals',
        sum(row['calls'] for row in rows) == 293357
        and max(row['calls'] for row in rows) == 186901,
    )
    control = search(0, [1, 1, 1, 0, 0, 0, 0], require_unit=False)
    check(
        'removing exactly the unit filter recovers the missing-43 chart',
        control['alpha'] == '40/43'
        and control['beta'] == '-3/43'
        and control['loops'] == list(range(2, 81))
        and control['cross'] == list(range(2, 81)),
    )
    # Direct fraction enumeration shares neither carry transitions nor pruning.
    left = {
        sum((F(2) ** j * F(2, 3) ** e for j, e in enumerate(exps)), F(0))
        for count in range(9)
        for exps in combinations_with_replacement(range(6), count)
    }
    tested = found = unit = 0
    for z in range(5):
        right = {
            sum((F(2) ** j * F(2, 3) ** e for j, e in enumerate(exps)), F(0))
            for exps in combinations_with_replacement(range(6), z)
        }
        for zeros in combinations(range(7), 4 - z):
            suffix = [0 if j in zeros else 1 for j in range(7)]
            s = numerator(suffix) - 3 ** sum(suffix)
            for a in right:
                tested += 1
                if (337 * a + 256 + 2 * s) / 81 not in left:
                    continue
                found += 1
                alpha = (F(s) + 128 * (1 + a)) / 129
                unit += int(alpha.denominator % 43 != 0)
    check(
        'independent finite-exponent comparison',
        (tested, found, unit) == (1204, 162, 0),
    )
    h = F(59, 27), F(20, 27)
    k, e, c = compose([1, 1])
    t = h[0] * F(-(2**e) - c, 3**k) + h[1]
    values, bits = trace(t, 100)
    first = values.index(F(-1))
    check(
        'grouped 11 control has a nine-zero inverse basin',
        t == F(-8429377, 531441) and first == 21 and bits[:first].count(0) == 9,
    )
    for a in range(2, 81):
        out = transport(transport(transport(h, 1)[0], 1)[0], a)[0]
        need(out == h, '11a return control')
    check('grouped 11a control returns for a=2..80', True)


def finite_component():
    charts = {'H': H, 'M': M}
    edges = [
        ('H', 0, 'M', '10101111'),
        ('H', 5, 'H', '1111110101100'),
        ('H', 6, 'H', '11111110101001'),
        ('H', 7, 'H', '111111110100011'),
        ('M', 5, 'H', '1110010101100'),
        ('M', 6, 'H', '11100110101001'),
        ('M', 7, 'H', '111001110100011'),
    ]
    for left, a, right, text in edges:
        bits = list(map(int, text))
        alpha, beta = charts[left]
        ap, bp = charts[right]
        k, e, c = compose([a])
        check(
            f'exact finite-letter identity {left}-{a}-{right}',
            transport(charts[left], a) == (charts[right], bits)
            and len(bits) == e
            and ap * 3**k == 3 ** sum(bits) * alpha
            and ap * c + 2**e * bp == 3 ** sum(bits) * beta + numerator(bits),
        )
    check(
        'both charts are positive and exceed two on X>=131',
        all(a > 0 and 131 * a + b > 2 for a, b in charts.values()),
    )
    for h, a in ((H, 1), (H, 4), (H, 8), (M, 0)):
        need(transport(h, a)[0] not in (H, M), 'explicit component exit')
    values, _ = trace(H[1] - H[0], 24)
    check(
        'the finite-letter chart enters the negative five cycle',
        values[-3:] == [F(-5), F(-7), F(-10)]
        or set(values[-3:]) == {F(-5), F(-7), F(-10)},
    )
    word = []
    for i in range(31):
        if i:
            word.append(0)
        word.append(6 if 18 * (i + 1) // 31 > 18 * i // 31 else 5)
    row = physical(word)
    check(
        'new complete missing-43 calibration',
        (len(word), word.count(0), word.count(5), word.count(6)) == (61, 30, 13, 18)
        and (row['K'], row['E'], gcd(row['C'], row['D'])) == (417, 661, 43)
        and row['valuations43'] == (1, 1, 0)
        and row['q'].bit_length() == 652
        and len(set(row['values'])) == len(row['values']) == 834
        and min(row['values']) // row['q'] == 460,
    )
    chart, target = H, []
    for a in word:
        chart, bits = transport(chart, a)
        target.extend(bits)
    y = H[0] * row['anchors'][0] + H[1]
    values, bits = trace(y, row['E'])
    check(
        'new literal target retains the source denominator and closes',
        chart == H
        and values[-1] == y
        and bits == target
        and sum(bits) == 417
        and len(set(values[:-1])) == 661
        and int(min(values)) == 653
        and y.denominator == row['q'],
    )
    for name, seed in CHARTS.items():
        for phase in range(len(word)):
            state = seed
            for a in word[phase:] + word[:phase]:
                state = transport(state, a)[0]
            need(state != seed, f'old chart {name} unexpectedly returns')
    check('all nine old charts fail every one-lap phase on the new word', True)
    for name, word in inputs().items():
        for phase in range(len(word)):
            state = H
            for a in word[phase:] + word[:phase]:
                state = transport(state, a)[0]
            need(state != H, f'H unexpectedly returns on {name}')
    check('the new fixed chart fails all phases of the seven old words', True)


def chart_scope():
    chart = CHARTS['U']
    values, bits = trace(chart[1] - chart[0], 8)
    check(
        'the U chart has an exact eight-step tail to zero',
        values
        == list(
            map(
                F,
                [
                    '-149/27',
                    '-70/9',
                    '-35/9',
                    '-16/3',
                    '-8/3',
                    '-4/3',
                    '-2/3',
                    '-1/3',
                    '0',
                ],
            )
        )
        and bits == list(map(int, '10100001')),
    )
    check(
        'U self-loop letters in the explicit finite boundary check',
        [a for a in range(81) if transport(chart, a)[0] == chart] == [2, 3, 4],
    )

    # Independent rational orbit detection; a cap is an incomplete check.
    def orbit_ratio(y):
        n, q = y.numerator, y.denominator
        seen, bits = {}, []
        while n not in seen:
            need(len(bits) < 100000, 'rational-orbit detection exhausted')
            seen[n] = len(bits)
            bit = n & 1
            bits.append(bit)
            n = (3 * n + q) // 2 if bit else n // 2
        pre = seen[n]
        return pre, len(bits) - pre, sum(bits[pre:])

    seeds = [
        ('472/81', '52/81'),
        ('236/81', '26/81'),
        ('59/27', '20/27'),
        ('118/81', '13/81'),
        ('290/81', '80/81'),
        ('145/81', '40/81'),
        ('371/81', '161/81'),
        ('227/27', '125/27'),
        ('454/81', '223/81'),
    ]
    words = [[0, 1], [0, 0, 1], [0, 1, 1], [0, 2], [0, 0, 2], [0, 1, 2], [0, 0, 0, 1]]
    for word in words:
        k, e, c = compose(word)
        x = F(c, 2**e - 3**k)
        for alpha, beta in seeds:
            _, period, ones = orbit_ratio(F(alpha) * x + F(beta))
            need(e * ones == k * period, 'sample ratio mismatch')
    check('63 specified seed/word tests have the matching eventual ratio', True)
    k, e, c = compose([5])
    y = chart[0] * F(c, 2**e - 3**k) + chart[1]
    _, period, ones = orbit_ratio(y)
    check(
        'U repeated on letter five has nonzero eventual slope drift',
        (period, ones) == (4531, 2253) and e * ones != k * period,
    )


def minimum_calibrations():
    words = inputs()
    word = words['coprime_contents_61'] * 3
    word[0], word[1] = word[1], word[0]
    row = physical(word)
    check(
        'primitive 183-letter slope-only counterexample',
        (row['K'], row['E'], gcd(row['C'], row['D'])) == (1251, 1983, 43)
        and row['valuations43'] == (1, 1, 0)
        and row['q'].bit_length() == 1975
        and len(set(row['values'])) == len(row['values']) == 2502
        and min(row['values']) // row['q'] == 159
        and slope_candidates(word) == [57, 118, 179],
    )
    words['primitive_183'] = word
    expected = {
        'coprime_contents_61': (57, 131, 1285, 79160783),
        'square_free_179': (92, 226, 44207, 201061247),
        'known_grouped_61': (5, 131, 1285, 32236511),
        'late_defect': (0, 131, 1285, 40199135),
        'reset_179': (11, 236, 44207, 228459983),
        'negative_offset_179': (10, 236, 44207, 228459983),
        'primitive_183': (57, 159, 160, 79160783),
    }
    for name, word in words.items():
        row = source(word)
        kept = []
        for i in range(len(word)):
            window, _ = minimum_window(word, i)
            if window is None:
                continue
            lo, hi = window
            r, modulus = section(word, i, 1)
            candidate = first_lattice_point(r, modulus, lo)
            need(candidate > hi, f'ordinary minimum section survives on {name}')
            need(
                row['anchors'][i] == min(row['anchors']),
                'selected phase is an actual minimum',
            )
            need(
                lo <= row['anchors'][i] <= hi, 'actual rational minimum in real window'
            )
            kept.append((i, ceil(lo), hi.numerator // hi.denominator, r))
        check(
            f'exact selected minimum and endpoint section: {name}',
            kept == ([expected[name]] if name in expected else []),
        )
    for name, maximum, actual in [
        ('coprime_contents_61', 13, 2),
        ('square_free_179', 15, 0),
    ]:
        word = words[name]
        n = len(word)
        row = source(word)
        phase = min(range(n), key=lambda i: row['anchors'][i])
        bound = F(129 * n, 128) * (1 + (11 * n) ** 14) - 1
        run = 0
        while 2 ** (11 * (run + 1) + 1) <= 139 * bound + 2203:
            run += 1
        present = 0
        while present < n and word[(phase + present) % n] == 3:
            present += 1
        check(
            f'conditional run-height bound does not reject {name}',
            (run, present) == (maximum, actual),
        )


def paths_and_controls():
    paths = [finite_path(d) for d in range(1, 13)]
    check(
        'literal positive unit minimum paths at every tested depth 1..12',
        [p['minimum'] for p in paths[:3]]
        == ['6501839', '3669147809231', '127227506443974095']
        and paths[-1]['minimum']
        == '23671670026189715463901746383294692459168229547730748900183668175',
    )
    rng, tested = random.Random(386303), 0
    for _ in range(500):
        word = [rng.randrange(7) for _ in range(rng.randrange(1, 10))]
        k, e, _ = compose(word)
        if 3**k >= 2**e:
            continue
        rows = [
            (
                F(3 ** (a + 4), 2 ** (a + 8)),
                F(3 ** (a + 4) + 2 ** (a + 1), 2 ** (a + 8)),
            )
            for a in word
        ]
        verify_minimum(rows)
        tested += 1
    check(
        'affine selector and complementary-pair identity on exact samples',
        tested == 234,
    )
    controls = [
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 13),
        (5, 1, 17),
        (3, 5, 19),
        (3, 5, 23),
        (3, 5, 187),
        (3, 59, 133),
        (3, 59, 217),
        (3, 47, 65),
        (3, 1, -1),
        (3, 1, -5),
        (3, 1, -17),
        (3, 1, 1),
    ]
    for multiplier, forcing, start in controls:
        x, values, exponents = start, [], []
        while x not in values:
            need(len(values) < 100, 'native control did not close')
            values.append(x)
            z, e = multiplier * x + forcing, 0
            need(z != 0, 'zero native numerator')
            while z % 2 == 0:
                z //= 2
                e += 1
            need(e > 0, 'odd-to-odd native step')
            exponents.append(e)
            x = z
        need(x == start, 'native control closes at original phase')
        if forcing > 0 and start > 0:
            rows = [(F(multiplier, 2**e), F(forcing, 2**e)) for e in exponents]
            need(verify_minimum(rows) == values, 'native minimum selector')
            phase = values.index(min(values))
            for depth in range(1, len(values) + 1):

                def row_at(index):
                    k = e = c = 0
                    for j in range(depth):
                        ee = exponents[(index + j) % len(values)]
                        c = multiplier * c + forcing * 2**e
                        k += 1
                        e += ee
                    return k, e, c

                kf, ef, cf = row_at(phase)
                kb, eb, cb = row_at(phase - depth)
                m2, mp = 2 ** (ef + 1), multiplier**kb
                rf = (2**ef - cf) * pow(multiplier**kf, -1, m2) % m2
                rb = cb * pow(2**eb, -1, mp) % mp
                need(
                    values[phase] % m2 == rf and values[phase] % mp == rb,
                    'native endpoint sections',
                )
        check(f'literal control ({multiplier}, {forcing}) through {start}', True)
    values, _ = trace(F(27), 70)
    check(
        'ordinary 27 transient is not a closed source',
        values[-1] == 1 and len(set(values)) == 71,
    )
    values, bits = trace(F(1), 11, 3, 43)
    check(
        'known forcing-43 cycle retained without claiming classification',
        values[-1] == 1 and sum(bits) == 3 and len(set(values[:-1])) == 11,
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    basins()
    finite_component()
    chart_scope()
    minimum_calibrations()
    paths_and_controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
