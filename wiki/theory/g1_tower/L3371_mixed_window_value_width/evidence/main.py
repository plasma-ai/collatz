"""Exact author checks for L3371; scope is on the owning evidence page."""
from pathlib import Path
import importlib
import sys
from tools import evidence_parser

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / 'pyproject.toml').is_file() and (p / 'wiki').is_dir())
sys.path.insert(0, str(ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/evidence/util'))
from common import CHECKER


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for name in ('value_checks', 'mixed_blocks', 'block_windows'):
        importlib.import_module(name).run()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
