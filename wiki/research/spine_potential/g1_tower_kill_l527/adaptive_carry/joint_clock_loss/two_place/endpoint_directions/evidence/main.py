"""Replay exact endpoint prices, transport, refreshes and convergent covers.

The full run executes every finite domain specified by the owning pages. The
quick run retains the exhaustive small valuation box, uniqueness box, growing
interval controls, primitive-pair formula box, short integer-removal controls
and one-edge cycle enumeration. It omits the large lattice searches and complete
source-one convergent cover. Integers and Fraction carry all decisions; printed
logarithms are diagnostics. No run proves a cofinal supplier or an infinite-path
exclusion. Required inputs resolve from the ordinary repository tree.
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
    quick = ['endpoint_lemma_check', 'endpoint_uniqueness',
             'growing_interval_test', 'endpoint_cover_formula_check',
             'endpoint_positive_refresh', 'per_bank_cycle_controls']
    full = ['endpoint_centers', 'endpoint_lemma_check', 'endpoint_repairs',
            'fixed_source_macro', 'endpoint_uniqueness', 'growing_interval_test',
            'endpoint_transport', 'endpoint_denominator_opt', 'endpoint_joint_cf',
            'endpoint_source_content', 'endpoint_convergent_cover',
            'endpoint_cover_formula_check', 'endpoint_positive_refresh',
            'per_bank_cycle_controls', 'projective_cycle_checks']
    verdict = Checker()
    for name in quick if args.quick else full:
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

    small = result('endpoint_lemma_check')
    verdict.check('complete valuation box', small['cases'] == 36302 and
                  small['by_case'] == dict(binary_saturated=4932,
                                          ternary_saturated=2546,
                                          main=28824, naive_fails=33))
    unique = result('endpoint_uniqueness')
    verdict.check('complete lattice uniqueness box',
                  unique['tested_lattice_vectors'] == 9003 and
                  unique['nonempty_parameter_cells'] == 48)
    formula = result('endpoint_cover_formula_check')
    verdict.check('global primitive pairs including ternary denominators',
                  formula == dict(full_pair_checks=21384,
                                  positive_ternary_denominator_checks=9504))
    removal = result('endpoint_positive_refresh')
    verdict.check('complete short integer-removal domains',
                  [r['checked'] for r in removal['positive']] == [13, 195, 38415])
    cycle = result('per_bank_cycle_controls')
    verdict.check('finite one-edge cycle domain',
                  [cycle[str(b)]['count'] for b in [1, 5, 7]] == [36, 6, 4] and
                  all(cycle[str(b)]['clock_cap'] == 4096 for b in [1, 5, 7]))
    verdict.check('exact deep bounded-cycle witness',
                  cycle['1']['largest_min_clock'] == dict(
                      D=46, K=73, C='581794846086789331463'))
    if not args.quick:
        cover = result('endpoint_convergent_cover')
        verdict.check('complete source-one prefix covers',
                      [r['stats'] for r in cover['source_one']] == [
                          dict(cells=54483, convergents=3354476,
                               priced_candidates=119918, cheap_candidates=0),
                          dict(cells=308300, convergents=41261315,
                               priced_candidates=1630400, cheap_candidates=0)])
        verdict.check('all ternary denominator parts covered',
                      all(r['all_ternary_denominator_parts']
                          for rows in [cover['source_one'], cover['actual'],
                                       cover['cycles'], cover['seed_seven']]
                          for r in rows))
        verdict.check('cyclic and actual seed-seven centers remain admitted',
                      [r['stats']['cheap_candidates'] for r in cover['cycles']]
                      == [554, 3264] and
                      cover['seed_seven'][0]['stats']['cheap_candidates'] == 82)
        transport = result('endpoint_transport')
        verdict.check('transport and reset domains',
                      transport['formulas'] == dict(transport_vectors=8543,
                                                    integer_resets=7549))
        optimizer = result('endpoint_denominator_opt')
        verdict.check('breakpoint optimizer direct comparison domain',
                      optimizer['small'] == dict(cells=600, brute_vectors=15773))
        projective = result('projective_cycle_checks')
        verdict.check('projective and fixed-length cycle domains',
                      projective['projective']['projective_prices'] == 36302 and
                      len(projective['cycles']['fixed_support_accounts']) == 16 and
                      projective['joint']['exact_winners_rechecked'] == 26)
    verdict.check('all exact guards', checks.checker.passed)
    return verdict.finish()


if __name__ == '__main__':
    raise SystemExit(main())
