"""Replay the declared cyclic-filter and complementary-face experiments.

From the repository root:
    uv run --no-sync python -O \
      wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/cyclic_filters/evidence/main.py

The default checks all 1410 single-pole interior parameters on four fixed
sources; complete phase/strand families and complete complementary faces on
six fixed sources; the nine-letter empty face and all six one-exit repairs;
and every primitive binary necklace through length 16 for the stated bounded
repair test. It also replays three signed-filter certificates, complete
positive-filter union tests on two fixed sources, generic shadow failures,
the nonbinary positivity failure and the four native controls.

Arithmetic is exact integers, fractions and SymPy polynomials. Inputs are
assets/cases.json; success logs are never inputs. Products go to ignored
output/. The run is single-threaded, uses less than 1 GiB, and ordinarily
takes under a minute. There is no quick mode. Finite evidence does not prove
the general algebraic claims, ordinary-source nonemptiness, or L526.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path
from time import perf_counter

sys.dont_write_bytecode = True

from util import controls, core, faces, fixed_checks, partial_faces, poles, refutation, rounding, signed, unions

from tools import Checker, evidence_parser


def canonical(value):
    return json.loads(json.dumps(value))


def convex_cells(z, total):
    """Check the whole common-phase decomposition by exact integration."""
    z = list(map(Fraction, z))
    low = [rounding.fl2(v) for v in z]
    endpoints = sorted({Fraction(1), Fraction(2)} | {
        Fraction(2) ** (h + 1) / v for h, v in zip(low, z)
    })
    rebuilt = [Fraction(0)] * len(z)
    weights = []
    for a, b in zip(endpoints, endpoints[1:]):
        weight = 2 * (1 / a - 1 / b)
        core.need(weight > 0 and poles.dyadic(weight), 'positive dyadic phase weight')
        powers = [Fraction(2) ** rounding.fl2(a * v) for v in z]
        exponents = rounding.word([rounding.fl2(v) for v in powers], total)
        core.need(min(exponents) >= 1, 'complete phase-cell literal word')
        rebuilt = [x + weight * v for x, v in zip(rebuilt, powers)]
        weights.append(weight)
    core.need(sum(weights) == 1 and rebuilt == z, 'exact dyadic convex decomposition')


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--quiet', action='store_true')
    args = parser.parse_args()
    checker = Checker(quiet=args.quiet)
    base = Path(__file__).resolve().parent
    outdir = base / 'output'
    outdir.mkdir(exist_ok=True)
    started = perf_counter()
    output = {}
    try:
        data = json.loads((base / 'assets' / 'cases.json').read_text())
        fixtures = {key: tuple(word) for key, word in data['fixtures'].items()}
        core.need(set(fixtures) == {'E29', 'E17', 'E10', 'E20', 'E3', 'E5'},
                  'all six declared fixed sources')
        output['poles'] = {name: poles.scan(fixtures[name])
                           for name in ('E29', 'E17', 'E10', 'E20')}
        pole_rows = [row for case in output['poles'].values()
                     for row in case['poles'].values()]
        core.need(sum(row['parameters'] for row in pole_rows) == 1410,
                  'complete single-pole interior parameter count')
        core.need(all(not row['literal_rows'] for row in pole_rows),
                  'all 1410 parameters fail literal ratios before scaling')
        checker.check('complete fixed-source single-pole domains', True)

        output['rounding'] = {name: rounding.scan(name, word)
                              for name, word in fixtures.items()}
        for name, row in output['rounding'].items():
            observed = [[row[key]['unique_targets'], row[key]['admitted']]
                        for key in ('H_global', 'V_global', 'V_strands')]
            core.need(observed == data['phase_counts'][name], 'complete rounding-family counts')
            convex_cells(row['V'], row['A'])
        output['generic_failures'] = rounding.counterexamples()
        checker.check('complete phase and strand families; exact convexity failure', True)

        output['faces'] = {name: faces.scan(name, word) for name, word in fixtures.items()}
        for name, row in output['faces'].items():
            core.need([row['total_face'], row['admitted']] == data['face_counts'][name],
                      'complete half-join face count and full admission')
        checker.check('six complete complementary faces and all admitted ranks', True)

        output['refutation'] = refutation.run()
        row = output['refutation']
        core.need(list(row['source']) == data['empty_face_source'], 'exact refuting source')
        core.need((row['D'], row['G'], row['forcing']) == (13085, 5, 2617),
                  'exact full source divisor and forcing')
        core.need(row['empty_face']['count'] == 28
                  and row['empty_face']['residues_mod_G'] == {1: 10, 2: 4, 3: 8, 4: 6},
                  'all 28 complementary targets miss zero')
        core.need([r['admitted'] for r in row['repairs']] == [9, 0, 0, 9, 0, 9],
                  'all six one-retained-exit faces')
        target = tuple(data['empty_face_repair'])
        ys = partial_faces.states(target, 2617)
        core.need(ys == data['empty_face_repair_states'], 'retained exact repair states')
        core.need(partial_faces.rank(target) == (6, 3), 'retained repair primitive rank')
        checker.check('forcing-uniform refutation and its one-exit repair', True)

        output['partial_faces'] = partial_faces.run()
        row = output['partial_faces']
        observed = [sum(r[key] for r in row['by_K']) for key in
                    ('primitive_necklaces', 'positive_D', 'nontrivial_G',
                     'empty_complement', 'repaired', 'extra_faces_tested')]
        core.need(row['limit'] == data['partial_limit'] == 16
                  and observed == data['partial_domain'] and row['counterexample'] is None,
                  'entire declared length-16 domain and all 22 repairs')
        core.need(canonical(row['repairs']) == data['partial_repairs'],
                  'all 22 retained source-target pairs recomputed')
        for item in row['repairs']:
            partial_faces.states(tuple(item['source']), item['forcing'])
            partial_faces.states(tuple(item['target']), item['forcing'])
        checker.check('bounded one-retained-exit repair domain, no uniform inference', True)

        output['unions'] = {name: unions.scan(fixtures[name]) for name in ('E29', 'E17')}
        core.need(all(row['nonrotation_targets'] == 0 for row in output['unions'].values()),
                  'all adjacent-one matchings fail positive union necessity')
        core.need(fixed_checks.union_table(fixtures['E29'])
                  == {0: [1, 12, 18], 1: [5, 11, 16], 2: [7, 10, 14], 3: [3, 9, 13]},
                  'complete K29 unbounded-positive-filter set certificate')
        core.need(fixed_checks.union_table(fixtures['E17'])
                  == {0: [1, 7, 10], 1: [2, 6, 8]},
                  'complete K17 unbounded-positive-filter set certificate')
        output['seven_window'] = fixed_checks.seven_window()
        e = fixtures['E29']
        h = tuple(int(i in (2, 4, 25)) for i in range(len(e)))
        output['signed'] = {
            'E29': signed.analyze(e, data['signed_targets']['E29'], h),
            'E29_unpaid': signed.analyze(e, (1,) * 12 + (2,) * 17, h),
            'E10': signed.analyze(fixtures['E10'], data['signed_targets']['E10'],
                                  (0, 1, 0, 1, 0, 0, 0, 0, 0, 0)),
        }
        paid, unpaid, small = (output['signed'][key] for key in ('E29', 'E29_unpaid', 'E10'))
        core.need(paid['admitted'] and paid['scalar_gate']
                  and paid['virtual_denominator'] == 39409
                  and paid['negative_coefficients'] == 13,
                  'signed K29 full defect payment')
        core.need(unpaid['coefficient_gate'] and unpaid['fifth_gate']
                  and not unpaid['scalar_gate'] and not unpaid['admitted'],
                  'unpaid K29 shows fifth test alone is insufficient')
        core.need(small['admitted'] and small['target_max'] == '38087'
                  and small['source_max'] == '41459', 'signed K10 maximum descent')
        checker.check('complete positive-union tests and three signed certificates', True)

        output['controls'] = controls.run()
        output['native_cycles'] = rounding.controls()
        checker.check('nonbinary negativity and all four native controls', True)
        for name, content in output.items():
            (outdir / f'{name}.json').write_text(json.dumps(content, indent=2) + '\n')
        summary = {'scope': 'Declared finite domains only; L526 and ordinary selection remain open.',
                   'seconds': round(perf_counter() - started, 3),
                   'optimized': not __debug__, 'active_arithmetic_checks': core.CHECKER.summary()}
        (outdir / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
        print(core.CHECKER.summary())
        print(f"Exact replay completed in {summary['seconds']} seconds.")
    except Exception as error:
        checker.check('exact retained evidence', False, f'{type(error).__name__}: {error}')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
