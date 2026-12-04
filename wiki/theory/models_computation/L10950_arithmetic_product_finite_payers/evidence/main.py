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
        runpy.run_path(str(here / 'util/replay_flip.py'), run_name='__main__')
    except Exception as error:
        cc.check('replay_flip: exact obligations', False, str(error))
    else:
        cc.check('replay_flip: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/source_image_replay.py'), run_name='__main__')
    except Exception as error:
        cc.check('source_image_replay: exact obligations', False, str(error))
    else:
        cc.check('source_image_replay: exact obligations', True)
    try:
        runpy.run_path(str(here / 'util/unit_arithmetic_replay.py'), run_name='__main__')
    except Exception as error:
        cc.check('unit_arithmetic_replay: exact obligations', False, str(error))
    else:
        cc.check('unit_arithmetic_replay: exact obligations', True)
    return cc.finish()

if __name__ == '__main__':
    raise SystemExit(main())
