"""Replay complete affine-band witnesses, literal compilers and exact fibres.

Default: all 305 small primitive words over {1,2,3} of lengths 2..5,
native 3x-1/5x+1 cycles and terminal repetitions, dilute words 2..120,
two complete 306-letter germs, two complete 15601-letter germs, the
full native mass-three barrier on the original 15601-letter source,
its two-fibre count, and two streamed 190537-letter binary certificates.
--quick omits only the full 24646-coordinate odd mass-three scan.

Arithmetic: GMP integers/rationals; the mass-three candidate filter uses
exact-verified outward binary64 enclosures. Final comparisons are exact.
Dependencies: repository environment, gmpy2, numpy, and documented source
arrays in the surrounding evidence folders. No success output is an input.
Expected full runtime: several minutes, single threaded, below 4 GiB.
The analytic strip theorem is proved in prose; these checks only test its
small exact arithmetic. No finite calculation proves a universal supplier.
Run from the repository root: uv run --no-sync python <this file's path>.
"""

import itertools
import json
import os
import sys

for variable in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS'):
    os.environ[variable] = '1'

import gmpy2
from gmpy2 import mpq, mpz

from tools import Checker, evidence_parser
from util import fibres, literal, mass_three, mismatch, pairs
from util.source import (
    ASSETS,
    GUARDED,
    SPARSE,
    check_germ,
    coordinates,
    full_B,
    load,
    need,
    numerators,
    primitive,
    smooth,
)


CONTROLS = [
    ('minus5', [1, 2], 3, -1),
    ('minus17', [1, 1, 1, 2, 1, 1, 4], 3, -1),
    ('five13', [1, 1, 5], 5, 1),
    ('five17', [1, 3, 3], 5, 1),
    ('terminal', [2], 3, 1),
]


def mismatch_transport_counterexample():
    w = [1, 1, 1, 2, 3]
    d, rho = numerators(w)
    need(d == 13 and rho == [227, 347, 527, 797, 601], 'complete mismatch source')
    need(primitive(w) and min(rho) > 17 * d, 'primitive positive source')
    v = [11, 1, -14, 17, -15]
    shifted = v[-1:] + v[:-1]
    need(sum(v) == sum(shifted) == 0, 'balanced original and shifted vectors')
    need(sum(abs(c) for c in v) == 58 and max(map(abs, v)) == 17, 'literal cost')
    need(sum(c * n for c, n in zip(v, rho, strict=True)) == 0, 'original zero fibre')
    need(
        sum(c * n for c, n in zip(shifted, rho, strict=True)) == -2,
        'shifted nonzero strict even band',
    )
    rows = [-1, -1, 4, -3, 1]
    reconstructed = [0] * len(w)
    for i, c in enumerate(rows):
        reconstructed[i] -= 3 * c
        reconstructed[(i + 1) % len(w)] += (1 << w[i]) * c
    need(sum(rows) == 0 and reconstructed == v, 'actual recurrence-row zero')
    need(
        sum(
            c * ((1 << w[i]) - (1 << w[(i + 1) % len(w)])) * rho[(i + 2) % len(w)]
            for i, c in enumerate(rows)
        )
        == -2,
        'mismatch-flux identity on the complete source',
    )


def strip_arithmetic():
    need(mpz(3) ** 41 < mpz(2) ** 65, 'upper phase bound')
    need(mpz(3) ** 6560 > mpz(2) ** 10397, 'lower phase bound')
    need(mpz(3) ** 12 > mpz(2) ** 19, 'growth comparison')
    need(mpz(2) ** 187 < mpz(3) ** 123, 'entropy comparison')
    points = sorted(
        mpq(mpz(3) ** j, mpz(1) << (int((mpz(3) ** j).bit_length()) - 1))
        for j in range(41)
    )
    counts = []
    for i, start in enumerate(points):
        counts.append(
            sum(
                (points[(i + t) % 41] * (2 if i + t >= 41 else 1) / start) ** 4 <= 2
                for t in range(41)
            )
        )
    need(max(counts) == 11, 'quarter arc occupancy')


def small_filters_and_compilers():
    count = 0
    for k in range(2, 6):
        for wt in itertools.product((1, 2, 3), repeat=k):
            w = list(wt)
            if (1 << sum(w)) <= 3**k or not primitive(w):
                continue
            d, rows = coordinates(w)
            _, fast, _ = mass_three.scan_rows(d, rows, return_fires=True)
            need(fast == mass_three.brute_rows(d, rows, 3), 'complete odd-form filter')
            for sign, routine in ((-1, pairs.differences), (1, pairs.sums)):
                expected = set()
                iterator = (
                    itertools.combinations(rows, 2)
                    if sign == -1
                    else itertools.combinations_with_replacement(rows, 2)
                )
                for (ka, na), (kb, nb) in iterator:
                    z = na + sign * nb
                    if z and smooth(z)[0] < d:
                        expected.add(tuple(sorted((ka, kb))))
                result = routine(w)
                actual = {
                    tuple(sorted((tuple(a), tuple(b))))
                    for a, b, _, _ in result['witnesses']
                }
                need(expected == actual, 'complete signed-pair filter')
            if 1 in w:
                vals = dict(rows)
                forms = []
                for a, b in itertools.combinations(range(k), 2):
                    forms.append({('x', a): 1, ('x', b): -1})
                for j in range(k):
                    v = {}
                    for c, at in ((1, j), (1, (j + 1) % k), (-1, (j + 2) % k)):
                        literal.plus(v, ('x', at), c)
                    forms.append(v)
                for v in forms:
                    n = sum(c * vals[key] for key, c in v.items())
                    need(n != 0, 'selected form nonzero')
                    _, t2, t3 = smooth(n)
                    out = literal.divide(w, literal.divide(w, v, 2, t2), 3, t3)
                    need(
                        sum(c * vals[key] for key, c in out.items())
                        * (mpz(1) << t2)
                        * mpz(3) ** t3
                        == n,
                        'literal division identity',
                    )
                    need(sum(out.values()) % 2, 'compiled odd parity')
            count += 1
    need(count == 305, 'complete small-word domain')


def native_rows(w, p, c):
    d, ns = numerators(w, p, c)
    if d < 0:
        d, ns = -d, [-n for n in ns]
    rows = [(('x', j), n) for j, n in enumerate(ns)]
    for j, n in enumerate(ns):
        if w[j - 1] != 1:
            k = 1
            while w[(j + k - 1) % len(w)] == 1:
                k += 1
            q, remainder = divmod((p - 2) * n + c * d, 1 << k)
            need(remainder == 0, 'native block numerator')
            rows.append((('q', j), q))
    need(
        all(n > 0 and n % d == 0 and (n // d) % 2 for _, n in rows),
        'ordinary odd positive native list',
    )
    return d, rows


def controls_and_dilute():
    total_zero = 0
    fibre_cases = 0
    for _, base, p, c in CONTROLS:
        for repetition in (1, 2, 3, 5):
            d, rows = native_rows(base * repetition, p, c)
            _, found, _ = mass_three.scan_rows(d, rows, p, return_fires=True)
            need(
                not found and not mass_three.brute_rows(d, rows, p),
                'native odd-form control',
            )
            for (ka, a), (kb, b) in itertools.combinations_with_replacement(rows, 2):
                for sign in (-1, 1):
                    n = a + sign * b
                    if n:
                        z = gmpy2.remove(gmpy2.remove(abs(n), 2)[0], p)[0]
                        need(z >= d, 'native smooth signed pair')
                        need(abs(n) >= 2 * d, 'native even gap')
            if repetition in (1, 2, 5):
                for modulus in (2 * p, 2 * p**3, 2 * p**7):
                    result = fibres.count(d, rows, modulus)
                    need(result['nonzero_band'] == 0, 'zero-subtracted control')
                    total_zero += result['exact_zero_fibre']
                    fibre_cases += 1
    need(fibre_cases == 45 and total_zero == 167133, 'native fibre coverage')
    for k in range(2, 121):
        a = int((mpz(3) ** k).bit_length())
        w = [1] * (k - 1) + [a - k + 1]
        d, rows = coordinates(w)
        q = dict(rows)[('q', 0)]
        need(q == (mpz(1) << (a - k)) - 1 and 0 < q < d, 'dilute quotient')


def verify_germs():
    data = json.loads((ASSETS / 'minimum_germs.json').read_text())
    need([r['anchor'] for r in data] == [179711, 239387], 'two specified germs')
    forms = [
        [(1, ('x', 5)), (1, ('x', 61)), (-1, ('q', 55))],
        [(1, ('x', 60)), (1, ('x', 41)), (-1, ('x', 66))],
    ]
    costs = [(25883309058944, 15088946634348, 8), (108, 36, 8)]
    for data_row, terms, cost, size, counts in zip(
        data,
        forms,
        costs,
        (22079, 22119),
        ((27064, 18580), (27422, 17834)),
        strict=True,
    ):
        w, n = data_row['word'], data_row['anchor']
        need(
            len(w) == 15601 and sum(w) == 24727 and primitive(w),
            'complete primitive word',
        )
        germ = check_germ(w, n, 24)
        need(
            germ['minimum'] == 0
            and germ['n_inside']
            and germ['minimum_anchor']
            and germ['positive_anchor']
            and germ['distinct_anchor']
            and not germ['bad_anchor_positions'],
            'genuine minimum germ',
        )
        minus, plus = pairs.differences(w), pairs.sums(w)
        need(
            minus['complete'] and minus['fires'] == plus['fires'] == 0,
            'all smooth signed pairs fail',
        )
        need(minus['zeros'] == 0 and minus['coordinates'] == size, 'full native list')
        need(
            (minus['candidate_pairs'], plus['candidates']) == counts,
            'candidate coverage',
        )
        result = literal.replay(w, terms, f'anchor {n}')
        need(
            result['levels'] == ([0, 12] if n == 179711 else [0, 3]),
            'exact selected form levels',
        )
        need(
            (result['even_mass'], result['even_height'], result['even_support'])
            == cost,
            'literal repair cost',
        )
        endpoint = mpq(result['exact_endpoint'])
        need(
            endpoint < (mpq(849154, 1000000) if n == 179711 else mpq(231652, 1000000)),
            'claimed rational endpoint bound',
        )
        if n == 179711:
            expected = {('q', 55): 95505}
            expected.update(
                {
                    ('x', j): c
                    for j, c in [
                        (0, 15088946634348),
                        (1, -10059297756232),
                        (5, 735064263407),
                        (43, -24202),
                        (49, 12101),
                        (61, -95505),
                        (15594, -177644),
                    ]
                }
            )
            need(
                {tuple(key): c for key, c in result['even_vector']} == expected,
                'displayed large literal vector',
            )
        else:
            expected = {
                ('x', j): c
                for j, c in [
                    (0, -36),
                    (1, 24),
                    (38, 8),
                    (41, -19),
                    (57, 5),
                    (60, -3),
                    (63, -10),
                    (66, 3),
                ]
            }
            need(
                {tuple(key): c for key, c in result['even_vector']} == expected,
                'displayed mass-108 vector',
            )
        print(
            json.dumps(
                {
                    'anchor': n,
                    'coordinates': size,
                    'even_mass': cost[0],
                    'endpoint_bound': float(endpoint),
                }
            ),
            flush=True,
        )


def smaller_repairs():
    for row, ab in zip(
        json.loads((ASSETS / 'small_germs.json').read_text()),
        ((39, 73), (68, 92)),
        strict=True,
    ):
        w, n = row['word'], row['anchor']
        need(len(w) == 306 and sum(w) == 485 and primitive(w), 'small complete word')
        germ = check_germ(w, n, 24)
        need(
            germ['minimum'] == 0
            and germ['n_inside']
            and not germ['bad_anchor_positions']
            and germ['minimum_anchor']
            and germ['distinct_anchor'],
            'small genuine germ',
        )
        need(full_B(w)['fires'] == 0, 'all context and height pairs fail')
        literal.replay(w, [(1, ('x', ab[0])), (-1, ('x', ab[1]))], f'anchor {n}')
    for name, w, terms, cost in [
        (
            'length 971',
            load(SPARSE / 'evidence/assets/mountain_word.json'),
            [(1, ('x', 3)), (1, ('x', 970)), (-1, ('x', 7))],
            (17274, 6474, 8),
        ),
        (
            'length 41',
            load(SPARSE / 'evidence/assets/local_word.json', 41),
            [(1, ('x', 13)), (1, ('x', 18)), (-1, ('x', 34))],
            (210248, 110232, 8),
        ),
    ]:
        result = literal.replay(w, terms, name)
        need(
            (result['even_mass'], result['even_height'], result['even_support'])
            == cost,
            'fixed short-source repair',
        )


def barrier_and_fibres(quick):
    w = load(GUARDED / 'evidence/assets/near_critical_word.json')
    need(len(w) == 15601 and sum(w) == 24727 and primitive(w), 'fixed barrier source')
    d, rows = coordinates(w)
    need(len(rows) == 24646, 'complete barrier coordinates')
    minus, plus = pairs.differences(w), pairs.sums(w)
    need(minus['complete'] and minus['fires'] == plus['fires'] == 0, 'mass-two barrier')
    need(plus['candidates'] == 16915, 'positive-pair coverage')
    values = dict(rows)
    need(
        2 * values[('q', 159)] - values[('x', 159)] == d,
        'attained normalized minimum one',
    )
    if not quick:
        result = mass_three.scan_rows(d, rows)
        need(
            result['threshold'] == 16
            and result['candidates'] == 307643
            and result['fires'] == 0,
            'full odd mass-three barrier',
        )
    else:
        print('QUICK: full odd mass-three barrier omitted.', flush=True)
    terms = [(1, ('x', 161)), (1, ('q', 181)), (-1, ('x', 159)), (-1, ('x', 167))]
    repair = literal.replay(w, terms, 'mass four')
    need(
        repair['levels'] == [1, 7]
        and repair['even_mass'] == 2134736
        and repair['even_height'] == 1542117
        and repair['even_support'] == 14,
        'mass-four literal repair',
    )
    result = fibres.count(d, sorted(rows, key=lambda row: row[1])[:128], 2 * 3**7)
    for key, value in [
        ('atoms', 8256),
        ('distinct_pair_sums', 8245),
        ('near_band_including_zero', 8280),
        ('exact_zero_fibre', 8278),
        ('nonzero_band', 2),
    ]:
        need(result[key] == value, 'exact two-fibre count: ' + key)
    extracted = {}
    for c, key in result['witness']:
        literal.plus(extracted, tuple(key), c)
    expected = {key: c for c, key in terms}
    need(
        extracted == expected or extracted == {key: -c for key, c in expected.items()},
        'unique nonzero fibre extracts the stated mass-four form',
    )
    print('Full-source fibres: 8280 - 8278 = 2.', flush=True)


def streamed_large_pairs():
    w = load(GUARDED / 'mixed_fibres/evidence/assets/complete_word.json')
    need(len(w) == 190537 and sum(w) == 301994, 'long complete source')
    d = (mpz(1) << sum(w)) - mpz(3) ** len(w)
    e_total, n = 0, mpz(0)
    for e in w:
        n = 3 * n + (mpz(1) << e_total)
        e_total += e
    initial = n
    certificates = []
    for (a, b), level, cost in zip(
        ((36, 40), (84, 504)),
        (49, 91),
        (3421319068276607, 115245844848961896902592577999),
        strict=True,
    ):
        vector, phi = literal.divide_pair_two(w, a, b)
        need(
            phi == level
            and len(vector) == 4
            and sum(abs(c) for c in vector.values()) == cost,
            'long binary compiler cost and level',
        )
        certificates.append((a, b, phi, vector))
    wanted = {j for a, b, _, v in certificates for j in [a, b, *v]}
    values = {}
    for j, e in enumerate(w):
        if j in wanted:
            values[j] = n
        n, remainder = divmod(3 * n + d, mpz(1) << e)
        need(remainder == 0, 'long exact source recurrence')
    need(n == initial, 'long cyclic closure')
    for a, b, phi, vector in certificates:
        value = sum(c * values[j] for j, c in vector.items())
        need(value * (mpz(1) << phi) == values[a] - values[b], 'long literal identity')
        need(sum(vector.values()) % 2 and 0 < abs(value) < d, 'long strict odd band')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    groups = [
        (
            'exact zero to strict-band mismatch counterexample',
            mismatch_transport_counterexample,
        ),
        ('original-source mismatch flux with literal mass 210', mismatch.verify),
        ('strip arithmetic', strip_arithmetic),
        ('complete small filters and literal compilers', small_filters_and_compilers),
        (
            'native cycles, exact zero fibres and dilute calibration',
            controls_and_dilute,
        ),
        ('complete signed-pair counterexamples and literal repairs', verify_germs),
        ('shorter affine repairs and exact context failures', smaller_repairs),
        (
            'original-source mass barrier and two fibres',
            lambda: barrier_and_fibres(args.quick),
        ),
        ('streamed large-source binary certificates', streamed_large_pairs),
    ]
    for label, check in groups:
        try:
            check()
        except Exception as error:
            checker.check(label, False, f'{type(error).__name__}: {error}')
            return checker.finish()
        checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
