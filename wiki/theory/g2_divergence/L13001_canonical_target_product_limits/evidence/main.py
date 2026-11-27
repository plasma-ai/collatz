"""Run exact finite tests for reduced products and target-height limits.

From the repository root: uv run --no-sync python -O and this path.
Default and --quick both run all declared rational, original-body and prefix
tests in a few seconds. Standard library, tools.Checker and the retained
L12999 adaptive witness. Formal tails are not the actual source's future.
"""
from contextlib import redirect_stdout
from pathlib import Path
import json
import runpy
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker()
    out=HERE/'output'
    out.mkdir(exist_ok=True)
    try:
        with (out/'products.log').open('w') as log,redirect_stdout(log):
            runpy.run_path(str(HERE/'util/product_height_tests.py'),run_name='__main__')
        data=json.loads((out/'product_height_tests.json').read_text())
        actual=(data['product_grid_checks'],data['zero_shift_checks'],data['plus_one_checks'],
                data['height_grid_checks'],len(data['witness_height_checks']),data['lagged_target_checks'])
        if actual!=(1764,146,145,4923,15,[11100,11009]):
            raise ArithmeticError('declared finite domains changed')
    except Exception as exc:
        checker.check('exact_products_heights_and_lagged_targets',False,str(exc))
    else:
        checker.check('exact_products_heights_and_lagged_targets',True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
