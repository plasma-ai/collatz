"""Replay finite return, word-restoration and fully paid center controls.

Exact integers and Fraction carry every decision. Full coverage includes the
three retained cycles, the regular/burst bank-ratio domains through 64 edges,
516 adaptive word-prefix pairs, all S<=10^6 one-sided return gaps, and the
specified convergent axes on one source at endpoints 8,16,32. The proper-content
search uses endpoint 8 and selected divisors; it also checks 1440 primitive
pairs, including 480 with ternary denominators. Quick mode omits the full-content
axis searches but replays their three retained alignment witnesses exactly.
Neither mode proves a cofinal selector or excludes an infinite integer path.
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path
import runpy
import sys
import time
import traceback

from tools import Checker, evidence_parser


def main() -> int:
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path, help='disposable output directory')
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / 'util'))
    import paths
    import checks

    if args.outdir is not None:
        paths.OUT = args.outdir.resolve()
    paths.OUT.mkdir(parents=True, exist_ok=True)
    names = ['tests', 'repairs', 'phase_centers', 'return_cf',
             'partial_content', 'final_checks']
    if not args.quick:
        names.insert(-1, 'selection')
    verdict = Checker()
    for name in names:
        before = checks.checks_performed
        started = time.monotonic()
        captured = io.StringIO()
        error = ''
        print(f'running {name}', flush=True)
        try:
            with contextlib.redirect_stdout(captured):
                runpy.run_path(str(here / 'util' / f'{name}.py'), run_name='__main__')
        except Exception as exc:
            error = f'{type(exc).__name__}: {exc}'
            captured.write(traceback.format_exc())
        (paths.OUT / f'{name}.txt').write_text(captured.getvalue())
        verdict.check(name, not error and checks.checks_performed > before,
                      error or 'no exact guards executed')
        print(f'    {time.monotonic()-started:.1f} seconds', flush=True)
        if error:
            return verdict.finish()

    def result(name):
        return json.loads((paths.OUT / f'{name}.json').read_text())

    cycles = result('tests')['cycle_tests']
    verdict.check('three complete return inputs',
                  [(r['r'], r['N'], r['S'], r['minimum_D'], r['minimum_K'])
                   for r in cycles] == [(7, 1539, 971, 99, 183),
                                        (94, 24727, 15601, 5, 235),
                                        (91, 24727, 15601, 4, 241)])
    membership = result('repairs')
    verdict.check('all supplied cycles have an unliftable edge',
                  all(0 in r['general_counts'] for r in membership['cycles']))
    verdict.check('all original phases admitted',
                  all(r['all_original_transitions_admitted'] for r in membership['actual']))
    verdict.check('adaptive word-prefix domain',
                  sum(r['prefix_checks'] for r in result('phase_centers')) == 516)
    cf = result('return_cf')
    verdict.check('finite rational-enclosure return range',
                  cf['checked_denominators'] == 1000000 and
                  (cf['records'][-1]['N'], cf['records'][-1]['S']) == (301994, 190537))
    partial = result('partial_content')
    verdict.check('proper-content formula domain',
                  partial['formula_check'] == dict(global_pairs=1440,
                                                   with_ternary_denominator=480))
    verdict.check('proper-content finite search has no cheap candidate',
                  partial['source'] == 1 and partial['j'] == 8 and
                  len(partial['records']) == 7 and
                  all(r['cheap'] == 0 for r in partial['records']))
    if not args.quick:
        chosen = result('selection')
        verdict.check('full-content axis domains and no cheap candidates',
                      [(r['j'], r['N'], r['convergents'],
                        r['next_quotient_threshold_passes'], r['cheap'])
                       for r in chosen] == [(8, 223, 99077, 666, 0),
                                           (16, 490, 1088147, 948, 0),
                                           (32, 1058, 8957471, 77, 0)])
    verdict.check('all arithmetic guards', checks.checker.passed)
    return verdict.finish()


if __name__ == '__main__':
    raise SystemExit(main())
