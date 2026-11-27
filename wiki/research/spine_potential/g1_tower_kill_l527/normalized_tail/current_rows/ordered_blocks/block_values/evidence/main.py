"""Exact finite author evidence for full-source mixed block values."""
from pathlib import Path
import importlib
import sys
from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from common import CHECKER


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for name in ('value_checks', 'mixed_blocks', 'block_windows'):
        importlib.import_module(name).run()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
