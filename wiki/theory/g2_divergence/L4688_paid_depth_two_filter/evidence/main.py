"""Exact author evidence for L4688--L4692.

Reconstruct the depth-two graph, three excursion graphs, four fixed-source
mixed-head excesses, the valuation counterfamily, the local sign counterexample,
native cycles, and the bounded finite atlas/cylinder tests. Arithmetic is exact
integers and fractions except the explicitly incomplete inverse-beam ranking.
The infinite statements rely on their written guards and all-parameter proofs.
No finite prefix is treated as a divergent orbit or a universal supplier.

From the repository root:
uv run --no-sync python -O wiki/theory/g2_divergence/L4688_paid_depth_two_filter/evidence/main.py
Default runtime is under two minutes. Optional --searches also reruns the
guarded inverse attempts and can take several minutes. No external inputs,
network, Lean, or quick mode. Disposable data is written only to output/.
"""
from contextlib import redirect_stdout
from importlib import import_module
from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--searches', action='store_true')
    args = parser.parse_args()
    out = HERE/'output'
    out.mkdir(exist_ok=True)
    checker = Checker()

    def run(name, function):
        try:
            with (out/(name+'.txt')).open('w') as stream, redirect_stdout(stream):
                function()
            checker.check(name, True)
        except Exception as exc:
            checker.check(name, False, str(exc))

    for name in ('depth_two_filter', 'excursion_reset', 'excursion_graphs',
                 'dyadic_atlas_search', 'mixed_bank_excess', 'ternary_atlas_search'):
        run(name, import_module(name).main)
    attacks = import_module('carry_checks')
    for name in ('valuation_tests', 'bank_tests', 'growth_tests', 'controls'):
        run(name, getattr(attacks, name))

    def census():
        result = attacks.macro_census()
        attacks.require(result['originals'] == 100, 'entire stated integer window')
        attacks.require(result['grammar_length_histogram'] == {'3': 100},
                        'all admitted originals have exactly three blocks')
        attacks.require(result['captured'] == 0, 'no capture in the stated horizon')
        (out/'integer_census.json').write_text(json.dumps(result, indent=2)+'\n')
    run('integer_census', census)

    def retained_bounds():
        rows = json.loads((out/'excursion_graphs.json').read_text())
        attacks.require([r['full_D_bound'] for r in rows] == [12,15,30], 'full graph bounds')
        attacks.require(sum(r['fixed_original_transitions'] for r in rows) == 1152,
                        'full fixed-original transition coverage')
        odd = json.loads((out/'ternary_atlas_search.json').read_text())
        attacks.require(sum(r['tested'] for r in odd['counts']) == 50000,
                        'complete stated odd-denominator search range')
        attacks.require(not odd['rows'], 'no closed candidate in the tested class')
    run('retained_bounds', retained_bounds)

    if args.searches:
        run('sparse_atlas_search', import_module('sparse_atlas_search').main)
        acquire = import_module('inverse_acquisition')
        for kind in ('depth3', 'old', 'new_old', 'split_old'):
            def search(kind=kind):
                old = sys.argv
                try:
                    sys.argv = ['inverse_acquisition',kind]
                    acquire.main()
                finally:
                    sys.argv = old
                rows = json.loads((out/f'inverse_acquisition_{kind}.json').read_text())
                if kind != 'depth3':
                    attacks.require(not any(row.get('found') for row in rows),
                                    'stated bounded search has no paid candidate')
                if kind == 'split_old':
                    attacks.require(len(rows) == 192, 'all split branches and phases')
            run('inverse_'+kind, search)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
