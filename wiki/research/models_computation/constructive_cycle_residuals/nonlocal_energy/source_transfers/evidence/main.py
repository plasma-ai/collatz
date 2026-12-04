"""Exact evidence for source congruences, native charts and family suppliers.

Checks the documented finite alphabets, complete bounded integer seed graph,
native controls, original-numerator witnesses and explicit coefficient costs.
Arithmetic is integral/rational. Every intermediate input is regenerated in
this invocation. Infinite conclusions use the adjacent written proofs.
Expected full runtime is about ten seconds; no external data or Lean is used.
"""
import contextlib
import runpy
import sys
import time
from pathlib import Path
from tools import evidence_parser

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'util'))
from source_core import CHECKER, block, edge_data, require


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = ROOT / 'output'
    output.mkdir(exist_ok=True)
    order = ['counterexamples', 'long_sources', 'grammar_tests', 'parent_grammar', 'joint_classes', 'bad_seeds', 'continuation', 'fixed_weight_saturation', 'native_controls', 'shared_prefix', 'variable_prefix', 'positive_height', 'native_charts', 'chart_costs', 'coverage_limits']
    for name in order:
        start = time.monotonic()
        with (output / (name + '.log')).open('w') as stream:
            with contextlib.redirect_stdout(stream):
                result = runpy.run_path(str(ROOT / 'util' / (name + '.py')))
        if name == 'parent_grammar':
            require(result['pairs'] == 8191 and len(result['valid']) == 3302,
                    'complete depth-twelve parent census')
            require(result['cases'] == 160, 'declared mixed parent witnesses')
        if name == 'continuation':
            require(len(result['nodes']) == 15 and sum(map(len, result['nodes'].values())) == 20,
                    'complete reachable graph size')
            require(result['longest'] == 3, 'exact continuation horizon')
        if name == 'shared_prefix':
            require(result['tested'] == 38 and result['native'] == 2601,
                    'declared shared-prefix source and control domains')
        if name == 'variable_prefix':
            require((result['checked'], result['zero_words'], result['band_words']) == (5460,30,5430),
                    'complete four-label finite-word domain')
        if name == 'native_charts':
            require(result['census'] == 1296, 'complete short-square census')
        if name == 'chart_costs':
            require(len(result['checked']) == 9 and len(result['native']) == 2,
                    'retained chart reconstructions and native controls')
        print(f'{name}: passed in {time.monotonic()-start:.1f} seconds', flush=True)
        block.cache_clear()
        edge_data.cache_clear()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
