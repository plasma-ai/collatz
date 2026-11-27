"""Exact finite evidence for integral head selection and literal graded kernels.

The default reruns every domain on the owning evidence page. Integer and
rational arithmetic and finite-field ranks are exact. No finite experiment
certifies the cofinal height bound or an ordinary infinite orbit.
"""

from pathlib import Path
import importlib.util
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools import Checker, evidence_parser
from util.checks import checks, require
from util.selector_core import identities
from util.selector_examples import blocks, clusters, profiles, carry
from util.selector_forms import normal_tests, symbolic_test
from util.selector_limits import run as limits
from util.selector_weighted import run as weighted


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    summary = Checker()
    results = {}
    try:
        for name, run in [('source', identities), ('blocks', blocks),
                          ('clusters', clusters), ('profiles', profiles),
                          ('carry', carry), ('normal_orders', normal_tests)]:
            print(f'checking {name}', flush=True)
            results[name] = run()
        menu = [(24, 16, 0, 96, 2), (48, 4, 0, 4, 12),
                (64, 8, 0, 53, 10), (64, 8, 1, 49, 10),
                (96, 12, 0, 125, 16)]
        formal = []
        escaped_q = None
        for n, cap, defect, dimension, bits in menu:
            print(f'checking literal formal kernel n={n}, L={cap}, defect={defect}', flush=True)
            row = symbolic_test(n, 4*n//5, cap, degree_defect=defect)
            require(row['kernel_rank'] == dimension, 'exact formal nullity')
            require(row['evaluated_rank'] == 2, 'two evaluated directions')
            require(row['min_unit_l1_bits'] <= bits, 'retained head price upper bound')
            if defect:
                escaped_q = row['best']['Q']
            formal.append(row)
        row = symbolic_test(64, 51, 4, reduce=False)
        require(row['rank_mod3'] == row['columns'], 'insufficient formal degree has no kernel')
        formal.append(row)
        print('checking nonliteral rational-value control', flush=True)
        row = symbolic_test(48, 38, 4, label='control')
        require(row['kernel_rank'] == 4 and row['rank_mod3'] == 231,
                'control retains ten ternary rank losses')
        require(row['min_unit_l1_bits'] <= 250, 'finite control head price upper bound')
        formal.append(row)
        results['formal'] = formal
        results['weighted'] = []
        for cap, dimension in [(8, 0), (32, 129)]:
            print(f'checking weighted formal kernel L={cap}', flush=True)
            row = weighted(cap)
            require(row['kernel_rank'] == dimension, 'weighted formal nullity')
            if dimension:
                require(row['evaluated_rank'] == 2, 'weighted image rank two')
                require(row['least_head_l1_bits'] <= 23, 'weighted head price upper bound')
            results['weighted'].append(row)
        require(escaped_q is not None, 'exact escaping polynomial reconstructed')
        results['limits'] = limits(escaped_q)
        # Replay the existing native finite root and multiplier-margin fixtures.
        path = Path(__file__).resolve().parents[1] / 'main.py'
        spec = importlib.util.spec_from_file_location('ancestry_control_owner', path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        module.native_controls()
        summary.check('all retained selector obligations', checks.passed)
    except (ArithmeticError, ValueError, RuntimeError, StopIteration) as error:
        summary.check('selector evidence completed', False, str(error))
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    (output / 'selector.json').write_text(json.dumps(results, indent=2) + '\n')
    print(checks.summary())
    return summary.finish()


if __name__ == '__main__':
    sys.exit(main())
