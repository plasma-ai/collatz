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
        runpy.run_path(str(here / 'util/validation.py'), run_name='__main__')
    except Exception as error:
        cc.check('validation: exact obligations', False, str(error))
    else:
        cc.check('validation: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/replay.py'), run_name='__main__')
    except Exception as error:
        cc.check('replay: exact obligations', False, str(error))
    else:
        cc.check('replay: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/fresh_failures.py'), run_name='__main__')
    except Exception as error:
        cc.check('fresh_failures: exact obligations', False, str(error))
    else:
        cc.check('fresh_failures: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/selected_replay.py'), run_name='__main__')
    except Exception as error:
        cc.check('selected_replay: exact obligations', False, str(error))
    else:
        cc.check('selected_replay: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/previous_fit.py'), run_name='__main__')
    except Exception as error:
        cc.check('previous_fit: exact obligations', False, str(error))
    else:
        cc.check('previous_fit: exact obligations', True)
    return cc.finish()

if __name__ == '__main__':
    raise SystemExit(main())
