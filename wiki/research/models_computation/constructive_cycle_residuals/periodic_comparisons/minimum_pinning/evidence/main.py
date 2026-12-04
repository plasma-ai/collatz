"""Replay minimum-pinned comparisons and exact fixed-mean return catalogues.

Run with uv run --no-sync python followed by this file's repository-relative
path. Default and --quick have identical coverage. Expected runtime: under
two minutes, one thread and below 4 GiB. Arithmetic uses Python integers and
Fraction; helpers reuse the neighbouring periodic-comparison source compiler.
Inputs are the complete words and literal/return witnesses in assets, plus
the retained original K15601 word named by long_source.json. Every catalogue
is recomputed. No cached success, private path, or optional dependency is used.
Finite exclusions do not imply ordinary-source forcing. Failure guards remain
active under python -O; this is author evidence, not independent verification.
"""
import json
import sys
from collections import Counter
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
sys.set_int_max_str_digits(0)

import mpw_attack as catalogue
import mpw_cells as cells
import mpw_full_catalogue_check as brute
import mpw_height_fibre as height
import mpw_long as long_check
import mpw_prefix_pins as prefixes
import mpw_repairs as repairs

need = catalogue.need


def load(name):
    return json.loads((HERE / 'assets' / name).read_text())


def same(actual, expected, label):
    # JSON uses lists for tuple-valued exact words and string object keys.
    need(json.loads(json.dumps(actual)) == expected, label)


def raw_calibration():
    need(catalogue.exhaustive_check() == 12, 'raw exhaustive coverage')
    subjects = [
        ([1, 1, 1, 2, 3], 12, 2, 0),
        ([1, 1, 1, 3, 2], 11, 2, 0),
        ([1, 2, 2], 16, 2, 0),
        ([1, 1, 3], 21, 2, 1),
        ([1, 1, 1, 1, 7], 81, 1, 9),
    ]
    for word, pairs, zeros, strict in subjects:
        rec = catalogue.band(word, sum(word) + 8)
        need(rec['pair_count'] == pairs, 'broad eligible pairs')
        same(rec['counts'], {k: v for k, v in [('zero', zeros), ('strict', strict)] if v},
             'complete raw-band count')
        if word in [[1, 1, 1, 2, 3], [1, 1, 1, 3, 2]]:
            need(not catalogue.normalized(word, sum(word) + 8)['hits'],
                 'full normalized A+8 failure')
    native = [(3, -1, [1, 2], 3, 7),
              (3, -1, [1, 1, 1, 2, 1, 1, 4], 1, 17),
              (5, 1, [1, 1, 5], 2, 12),
              (5, 1, [1, 3, 3], 2, 9)]
    for p, offset, word, zeros, pairs in native:
        rec = catalogue.band(word, sum(word) + 8, p, offset)
        same(rec['counts'], {'zero': zeros}, 'complete native raw fibres')
        need(rec['pair_count'] == pairs, 'native height range is nonempty')
        need(not catalogue.normalized(word, sum(word) + 8, p=p, offset=offset)['hits'],
             'native normalized control')
    for j in range(1, 5):
        word = [2] * j
        same(catalogue.band(word, 2 * j + 8)['counts'], {'zero': j + 4},
             'terminal primitive zero words')
        need(not catalogue.normalized(word, 2 * j + 8)['hits'], 'terminal normalized control')


def adaptive_witnesses():
    records = load('literal_witnesses.json')
    need(len(records) == 16, 'four sources, two pins and two bands')
    for record in records:
        word, strong = record['word'], record['strong']
        need(record['cap'] == 160, 'specified finite comparison cap')
        if record['family'] == 'raw':
            rec = catalogue.band(word, 160, strong=strong)
            hits = [h for h in rec['hits'] if h['category'] == 'strict']
        else:
            need(record['family'] == 'normalized', 'known catalogue family')
            rec = catalogue.normalized(word, 160, strong=strong)
            hits = rec['hits']
        need(len(hits) == record['hit_count'], 'all finite hits recomputed')
        if not hits:
            need('first_literal' not in record, 'no certificate attached to empty fibre')
            continue
        actual = catalogue.check_certificate(word, hits[0]['bits'], rec['anchor'])
        same(actual, record['first_literal'], 'first comparison and all literal prices')
        cheapest = min((catalogue.check_certificate(word, hit['bits'], rec['anchor'])
                        for hit in hits), key=lambda z: z['even_mass'])
        same(cheapest, record['cheapest_literal'], 'minimum specified compiler price within cap')


def complete_cells():
    expected = load('cell_sources.json')
    actual = [cells.cell(5, 8), cells.cell(12, 19), cells.cell(17, 27, 200)]
    same(actual, expected['cells'], 'all exact selected complete sources and band counts')
    moduli = [cells.modulus_test(k, a, p) for k, a, p in [(5, 8, 13), (8, 13, 7), (12, 20, 5)]]
    same(moduli, expected['moduli'], 'coupled source prime fibres')


def pin_and_height_repairs():
    same(prefixes.verify(), load('prefix_witnesses.json'), 'prefixes preserve exact literals and costs')
    same(repairs.verify(), load('repair_fixtures.json'), 'height, coupled prime joins and shadow family')
    for t in range(3, 31):
        word = [1] + [2] * t
        d, rho = catalogue.word_data(word)
        residual = catalogue.Q(-3 * rho[0] + rho[-1] + rho[1], d)
        even = catalogue.Q(rho[1] - rho[-1], d)
        need(residual == -catalogue.Q(3 ** (t - 1), d), 'shadow exact odd literal')
        need(even == 1 - residual and 0 < even < 2, 'shadow mass-two even literal')


def cofactor_and_returns():
    record = load('period_cofactor.json')
    word = record['word']
    d, rho = catalogue.word_data(word)
    need(len(word) == 15 and sum(word) == 24 and gcd(len(word), sum(word)) == 3,
         'maximal period factor and coprime base')
    need(cells.is_primitive(tuple(word)), 'primitive exponent word')
    need(d == record['D'] == 2428309, 'original full conductor')
    f = d // 13
    need(f == record['F'] == 186793 and f == 2 ** 16 + 2 ** 8 * 3 ** 5 + 3 ** 10,
         'complete maximal cofactor')
    same(rho, record['rho'], 'all original rotation numerators')
    need(all(r % f == 0 for r in rho), 'cofactor divides every rotation numerator')
    same([r // f for r in rho], record['common_denominator_numerators'], 'native 3y+13 cycle')
    need(len(set(rho)) == 15 and rho[0] == min(rho) == 131 * f, 'distinct coordinates and minimum')
    need(all(r > d for r in rho) and rho[0] % d != 0, 'positive height and nonintegrality')
    need((3 * rho[0] + d) ** 15 > 2 ** 24 * rho[0] ** 15, 'strict complete height inequality')
    expected = load('height_cycles.json')
    need(len(expected) == 4, 'four specified mean fibres')
    for record in expected:
        actual = height.test(record['k'], record['a'])
        same(actual, record, 'every seed classification and cycle witness recomputed')
        need(not actual['unresolved'], 'no unresolved seed in the finite catalogue')
        matching = [r for r in actual['cycles'] if r['matching_ratio']]
        for cycle in matching:
            d0, rr = catalogue.word_data(cycle['cycle_word'])
            need(min(rr) == rr[0], 'return witness starts at its minimum')
            need(catalogue.Q(rr[0], d0) == catalogue.Q(cycle['n'], actual['q']),
                 'return witness reconstructs original source conductor')
        if actual['q'] == 13:
            need([r['n'] for r in matching] == [131, 211, 227, 251, 259, 283, 287, 319],
                 'complete q=13 minima')


def unchanged_long_source():
    long_check.verify_short_catalogue()
    record = load('long_source.json')
    word = json.loads((catalogue.ROOT / record['path']).read_text())
    need(len(word) == record['K'] == 15601 and sum(word) == record['A'] == 24727,
         'unchanged complete long word')
    d, rho = catalogue.word_data(word)
    anchor = rho.index(min(rho))
    need(d == record['D'] and rho[anchor] == record['rho'], 'original uncancelled long numerator')
    need(anchor == record['anchor'] == 160 and rho[anchor] // d == record['minimum_floor'] == 90820,
         'actual minimum, not merely a record')
    need(d.bit_length() == 24712, 'full conductor size')
    for strong in [False, True]:
        raw = catalogue.band(word, 80, strong=strong)
        need(not raw['hits'], 'raw pinned long-source exclusion through length 80')
        need(not catalogue.normalized(word, 80, strong=strong)['hits'],
             'full normalized pinned long-source exclusion through length 80')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    groups = [
        ('raw cap counterexamples and complete native controls', raw_calibration),
        ('full normalized decoder against exhaustive binary words', brute.verify),
        ('longer comparisons and every finite literal cost', adaptive_witnesses),
        ('specified complete cells and coupled prime fibres', complete_cells),
        ('source-prefix and positive-height repairs', pin_and_height_repairs),
        ('maximal-cofactor counterexample and complete fixed-mean returns', cofactor_and_returns),
        ('original long source and reduced-catalogue interface', unchanged_long_source),
    ]
    for label, operation in groups:
        try:
            operation()
        except Exception as error:
            checker.check(label, False, f'{type(error).__name__}: {error}')
            return checker.finish()
        checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
