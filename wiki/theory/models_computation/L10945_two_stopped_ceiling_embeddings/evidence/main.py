"""Exact author replay using Python integers; no optimization solver.

The default and --quick both run every retained check. Each helper raises on
failure; the shared Checker converts failure to a nonzero exit. See the owning
evidence page for exact domains, expected runtime and non-computational limits.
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
        runpy.run_path(str(here / 'util/structural.py'), run_name='__main__')
    except Exception as error:
        cc.check('structural: exact obligations', False, str(error))
    else:
        cc.check('structural: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/alphabet_readouts.py'), run_name='__main__')
    except Exception as error:
        cc.check('alphabet_readouts: exact obligations', False, str(error))
    else:
        cc.check('alphabet_readouts: exact obligations', True)
    return cc.finish()

if __name__ == '__main__':
    raise SystemExit(main())
