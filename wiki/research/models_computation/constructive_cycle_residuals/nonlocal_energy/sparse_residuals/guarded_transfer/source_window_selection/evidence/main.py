"""Exact replay for record, window, repetition and integer-cap selection.

Default: all small fixtures, 30 complete native/repeated controls, the two
unchanged long sources and twelve specified rearrangements. The full run
streams original numerators, scans mixed windows 0<=f,b<=40 and repeated
blocks of period at most 16 inside one period. Only the 306-letter repeat
counterexample is exhaustively checked over the infinite periodic word.
--quick omits the fourteen long-source checks and five larger coupled
segment fixtures; it still verifies both complete 306-letter witnesses.
Arithmetic: Python/GMP integers and rationals. Floats are display only.
Dependencies: the repository environment, gmpy2 and the two documented
pre-existing exponent arrays. Typical full runtime: several minutes,
single threaded, below 4 GiB. No finite check proves a universal supplier.

Run from the repository root with uv run --no-sync python followed by this
file's path; the owning evidence page gives the complete command.
"""

import json
import sys

from gmpy2 import invert, mpq, mpz

from tools import Checker, evidence_parser
from util import caps, comparisons, finite_shadows, records, repeats, windows
from util.source import (
    ASSETS,
    NEW,
    OLD,
    OUT,
    blocks,
    exact_records,
    need,
    primitive,
    rearrangements,
    record_census,
    source_seed,
    stream,
)


def read_input(name):
    data = json.loads((ASSETS / name).read_text())
    word = data['word']
    need(bool(word) and all(type(e) is int and e >= 1 for e in word),
         'positive integer exponent array')
    return data


def source(word, p=3, c=1):
    signed_d, n = source_seed(word, p, c)
    need(signed_d != 0, 'nonzero original conductor')
    d = signed_d
    if d < 0:
        d, n = -d, -n
    numerators = [v for _, v in stream(word, d, n, p, c)]
    need(all(v > 0 and v % 2 for v in numerators), 'positive odd numerators')
    return d, numerators


def literal(numerators, d, coeff, mass, height, support):
    need(sum(coeff.values()) % 2 == 0, 'even coefficient sum')
    need(sum(abs(v) for v in coeff.values()) == mass, 'coefficient mass')
    need(max(abs(v) for v in coeff.values()) == height, 'coefficient height')
    need(len(coeff) == support, 'support')
    value = sum(v * numerators[i] for i, v in coeff.items())
    need(0 < abs(value) < 2 * d, 'strict literal band')
    return value


def small_record_checks():
    record_census()
    row = json.loads((OUT / 'records.json').read_text())
    need(row['tested'] == 295, 'record census coverage')
    w = [1, 1, 3, 1, 2, 2]
    d, ns = source(w)
    need(d == 295 and ns == [1249, 2021, 3179, 1229, 1991, 1567],
         'record counterexample original numerators')
    need(records.records(w) == exact_records(w) == [0, 3], 'two records')
    need(ns[0] * 5 < 23 * d and min(ns) == ns[3], 'invalid record lower cap')
    need(literal(ns, d, {0: 1, 3: -1}, 2, 1, 2) == 20, 'record pair')
    for r in (5, 8, 16, 32, 64, 128):
        word = [1, 2, 2] * (r - 1) + [1, 2, 3]
        records.analyse(f'bounded_count_{r}', word)
    comparisons.low_family()
    records.analyse('two_record_counterexample', w)


def small_mixed_checks():
    cases = [('calibration122', [1, 2, 2]), ('calibration113', [1, 1, 3]),
             ('elevated_cylinder', [1] * 5 + [5])]
    for k in (5, 12, 53, 306):
        a = int((mpz(3) ** k).bit_length())
        cases.append((f'dilute{k}', [1] * (k - 1) + [a - k + 1]))
    for name, word in cases:
        if len(word) <= 60:
            need(records.records(word) == exact_records(word), 'direct small record selector')
        result = windows.analyse(name, word)
        need(bool(result['selected']), 'small mixed certificate absent')
        records.analyse(name, word)
        repeats.analyse(name, word, 200)
    data = read_input('delayed_47.json')
    word = data['word']
    x = 47
    positions = []
    for j in range(54):
        if x % 2:
            positions.append(j)
            x = (3 * x + 1) // 2
        else:
            x //= 2
    reconstructed = [b - a for a, b in zip(positions, positions[1:] + [54])]
    need(x == 46 and reconstructed == word, '47 prefix reconstruction')
    d, ns = source(word)
    need(d == 1337216809815415 and ns[0] == min(ns) == 44834791551842521,
         'delay source data')
    for precision in range(1, 55):
        modulus = mpz(1) << precision
        need(ns[0] * invert(d, modulus) % modulus <= 47, 'delayed residue')
    modulus = mpz(1) << 55
    need(ns[0] * invert(d, modulus) % modulus == 47 + (mpz(1) << 54),
         'first residue escape')
    literal(ns, d, {4: 9, 32: 2, 0: 11, 1: -32}, 54, 32, 4)


def coupled_word_checks():
    data = read_input('coupled_4255.json')
    w, n, depth = data['word'], data['candidate'], data['depth']
    k = len(w)
    need(k == 306 and sum(w) == 485 and n == 4255 and depth == 17,
         'coupled witness parameters')
    d, ns = source(w)
    need(primitive(w) and records.records(w) == exact_records(w) == [0] and ns[0] == min(ns),
         'coupled primitive unique minimum')
    need(3 * d < ns[0] < n * d and min(blocks(w, ns, d, 3, 1)) > d,
         'coupled positive source and large quotients')
    x = n
    for e in w[:depth]:
        z = 3 * x + 1
        need(z % (1 << e) == 0 and (z >> e) % 2 == 1, 'forward ordinary segment')
        x = z >> e
        need(x >= n, 'forward ordinary minimum')
    x = n
    for e in reversed(w[-depth:]):
        z = (x << e) - 1
        need(z % 3 == 0 and (z // 3) % 2 == 1, 'backward ordinary segment')
        x = z // 3
        need(x >= n, 'backward ordinary minimum')
    theta = mpz(1)
    while 3 * d * theta <= k * (mpz(1) << sum(w)):
        theta *= 2
    need(theta == 131072, 'coupled height cap')
    fw, bw = windows.windows(w, 0, depth)
    eligible = 0
    for f, (e, cf) in enumerate(fw):
        for b, (h, cb) in enumerate(bw[:depth + 1 - f]):
            modulus = (mpz(1) << (e + 1)) * mpz(3) ** b
            if modulus < theta:
                continue
            r = windows.residue(e, cf, h, cb, f, b)
            need(r == n and (ns[0] - d * r) % modulus == 0,
                 'all eligible mixed windows retain the same candidate')
            eligible += 1
    need(eligible == 92, 'short horizon coverage')
    literal(ns, d, {20: -3900975, 298: -1964, 0: -31922495, 1: 43119260},
            78944694, 43119260, 4)
    literal(ns, d, {18: -13654, 28: 7577, 0: 91155, 1: -60770},
            173156, 91155, 4)
    rep = repeats.analyse('coupled_4255', w, 200)
    need(rep['strict_candidates'] > 0, 'repeated-block repair')
    trans = caps.transport(w, n)
    need(trans['first_itinerary_defect'] ==
         {'edge': 19, 'start': '18431', 'expected': 2, 'actual': 1},
         'complete transport versus actual itinerary')


def exhaustive_repeat_counterexample():
    data = read_input('repeat_counterexample.json')
    w = data['word']
    k = len(w)
    d, ns = source(w)
    need(k == 306 and sum(w) == 485 and primitive(w), 'repeat input domain')
    need(d == mpz(data['conductor']) and ns[0] == mpz(data['minimum_numerator']),
         'original unreduced source')
    need(records.records(w) == exact_records(w) == [0] and min(ns) == ns[0] > 3 * d,
         'repeat witness unique minimum')
    qs = blocks(w, ns, d, 3, 1)
    ordered = sorted(set(ns + qs))
    gap = min(b - a for a, b in zip(ordered, ordered[1:]))
    need(min(qs) == mpz(data['minimum_block_numerator']) and min(qs) > d,
         'no small block quotient')
    need(gap == mpz(data['minimum_pair_gap_numerator']) and gap > 2 * d,
         'no strict distinct full-list pair')
    lcp = repeats.candidates(w, k - 1, full_periodic=True)
    expected = {(i, h, a, r) for i, rows in lcp.items() for h, a, r, _, _, _ in rows}
    direct = set()
    best = None
    for h in range(1, k):
        for i in range(k):
            matching = 0
            while matching < k and w[(i + matching) % k] == w[(i + h + matching) % k]:
                matching += 1
            need(matching < k, 'no proper global period')
            r = 1 + matching // h
            if r < 2:
                continue
            block = [w[(i + j) % k] for j in range(h)]
            a = sum(block)
            p, q = mpz(3) ** h, mpz(1) << a
            if p <= q:
                continue
            direct.add((i, h, a, r))
            offset, weight = mpz(0), 0
            for e in block:
                offset = 3 * offset + (mpz(1) << weight)
                weight += e
            numerator = (p - q) * ns[i] + offset * d
            denominator = d << (a * r)
            need(numerator >= 2 * denominator, 'no expanding repeated-block band')
            value = mpq(numerator, denominator)
            if best is None or value < best[0]:
                best = value, i, h, r
    need(direct == expected and len(direct) == 131, 'exhaustive repeat coverage')
    need(best is not None and best[1:] == (284, 2, 4) and best[0] > 15,
         'least repeated image')
    numerator = literal(ns, d, {5: 51, 300: 149, 0: -2650, 1: 1144}, 3994, 2650, 4)
    need(93312 * numerator == ns[0] - 170587 * d, 'mixed repair identity')
    trans = caps.transport(w, 7213)
    need(trans['first_itinerary_defect']['edge'] == 0, 'candidate immediate defect')


def native_and_cap_checks():
    comparisons.controls()
    rows = json.loads((OUT / 'controls.json').read_text())
    need(len(rows) == 30 and sum(r['coordinates'] for r in rows) == 897 and
         sum(r['eligible'] for r in rows) == 246363, 'native mixed coverage')
    need(all(r['strict_images'] == 0 for r in rows), 'native mixed zero fibre')
    total = zeros = 0
    for p, c, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17), (3, 1, 1)):
        for r in (1, 2, 3, 5, 8, 20):
            w = windows.native(start, p, c) * r
            label = f'native_{p}_{c}_{start}_{r}'
            result = repeats.analyse(label, w, 200, p, c, expanding_only=False)
            need(result['strict_candidates'] == 0, 'native repeat strict fibre')
            total += result['candidates']
            zeros += result['zero_fibre']
            records.analyse(label, w, p, c)
            need(not caps.two_way(w, p, c)['empty'], 'native two-way retention')
    need(total == 4147 and zeros == 3952, 'native repetition coverage')
    caps.cap_counterexample()
    for word in ([1, 1, 1, 1, 4], [1, 2, 2], [1, 1, 3]):
        need(caps.two_way(word)['empty'], 'two-way removal of nonintegral sources')
    comparisons.carry_tests()


def first_crossing_checks():
    comparisons.first_return_tests()
    comparisons.cst_firsttest()
    odd = json.loads((OUT / 'integer_descent.json').read_text())
    shortcut = json.loads((OUT / 'first_crossing.json').read_text())
    need(odd['counterexamples'] == odd['unresolved_within1000'] == [] and
         odd['max_first_return'] == 85, 'finite odd first crossing range')
    need(shortcut['failures'] == [] and shortcut['max_crossing'] == 135 and
         shortcut['odd_starts'] == 99999, 'finite shortcut first crossing range')


def large_checks():
    frozen = json.loads((ASSETS / 'long_certificates.json').read_text())
    expected_mixed = {r['name']: r for r in frozen['mixed']}
    expected_repeat = {r['name']: r for r in frozen['repeats']}
    cases = [('source15601', json.loads(OLD.read_text())),
             ('source190537', json.loads(NEW.read_text()))] + rearrangements()
    need(len(cases) == 14 and len({name for name, _ in cases}) == 14,
         'complete large test domain')
    for name, w in cases:
        k, a = (15601, 24727) if name.startswith('source15601') else (190537, 301994)
        need(len(w) == k and sum(w) == a and all(type(e) is int and e > 0 for e in w),
             'long source length and weight')
        rec = records.analyse(name, w)
        need(rec['record_count'] == 1 and rec['strict_pairs'] == 0, 'single record')
        mixed = windows.analyse(name, w)
        need(mixed['minimum'] == expected_mixed[name]['minimum'], 'large minimum index')
        for actual, expected in zip(mixed['selected'], expected_mixed[name]['selected'], strict=True):
            for key in ('coefficients', 'mass', 'height', 'support', 'forward', 'backward', 'r'):
                need(actual[key] == expected[key], 'selected literal witness replay')
        rep = repeats.analyse(name, w, 16)
        for key in ('candidates', 'strict_candidates', 'zero_fibre'):
            need(rep[key] == expected_repeat[name][key], 'bounded repeat search coverage')
        if 'certificate' in expected_repeat[name]:
            for key, value in expected_repeat[name]['certificate'].items():
                need(rep['certificate'][key] == value, 'long repeated-block literal witness')
        if name in ('source15601', 'source190537'):
            low = comparisons.lowset(name, w)
            need(low['threshold_counts'][0] == (60 if k == 15601 else 288),
                 'exact low-coordinate count')


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    groups = [('record cap and finite detector', small_record_checks),
              ('small mixed windows and delayed precision', small_mixed_checks),
              ('coupled minimum horizon failure and repairs', coupled_word_checks),
              ('exhaustive periodic repetition counterexample', exhaustive_repeat_counterexample),
              ('all native zero fibres and two-way caps', native_and_cap_checks),
              ('finite first-crossing comparisons', first_crossing_checks)]
    for label, check in groups:
        try:
            check()
        except Exception as error:
            checker.check(label, False, f'{type(error).__name__}: {error}')
            return checker.finish()
        checker.check(label, True)
    for h in ((2,) if args.quick else (2, 4, 6, 8, 10, 12)):
        finite_shadows.example(h)
    checker.check('finite coupled segment fixtures', True)
    if args.quick:
        print('QUICK: fourteen long sources and five larger segment fixtures omitted.')
    else:
        try:
            large_checks()
        except Exception as error:
            checker.check('fourteen complete long-source tests', False,
                          f'{type(error).__name__}: {error}')
            return checker.finish()
        checker.check('fourteen complete long-source tests', True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
