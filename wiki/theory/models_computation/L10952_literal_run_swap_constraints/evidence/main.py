"""Full exact author replay; --quick has identical coverage.

See evidence/_index.md for domains, dependencies and non-computational limits.
"""
from pathlib import Path
import runpy
import sys
from tools import Checker, evidence_parser

def main():
    evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    sys.path.insert(0, str(here / 'util'))
    cc = Checker()
    try:
        runpy.run_path(str(here / 'util/analytic_checks.py'), run_name='__main__')
    except Exception as error:
        cc.check('analytic_checks: exact obligations', False, str(error))
    else:
        cc.check('analytic_checks: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/block_swap.py'), run_name='__main__')
    except Exception as error:
        cc.check('block_swap: exact obligations', False, str(error))
    else:
        cc.check('block_swap: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/ge_swap.py'), run_name='__main__')
    except Exception as error:
        cc.check('ge_swap: exact obligations', False, str(error))
    else:
        cc.check('ge_swap: exact obligations', True)
    return cc.finish()

if __name__ == '__main__':
    raise SystemExit(main())
