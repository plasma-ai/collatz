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
        runpy.run_path(str(here / 'util/original.py'), run_name='__main__')
    except Exception as error:
        cc.check('original: exact obligations', False, str(error))
    else:
        cc.check('original: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/augmented.py'), run_name='__main__')
    except Exception as error:
        cc.check('augmented: exact obligations', False, str(error))
    else:
        cc.check('augmented: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/product_event_replay.py'), run_name='__main__')
    except Exception as error:
        cc.check('product_event_replay: exact obligations', False, str(error))
    else:
        cc.check('product_event_replay: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/event_replay.py'), run_name='__main__')
    except Exception as error:
        cc.check('event_replay: exact obligations', False, str(error))
    else:
        cc.check('event_replay: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/return_replay.py'), run_name='__main__')
    except Exception as error:
        cc.check('return_replay: exact obligations', False, str(error))
    else:
        cc.check('return_replay: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/clock_matrix_test.py'), run_name='__main__')
    except Exception as error:
        cc.check('clock_matrix_test: exact obligations', False, str(error))
    else:
        cc.check('clock_matrix_test: exact obligations', True)
    return cc.finish()

if __name__ == '__main__':
    raise SystemExit(main())
