"""Exact author checks for L3365; see the owning evidence page for scope."""
from pathlib import Path
import importlib
import sys
from tools import evidence_parser

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / 'pyproject.toml').is_file() and (p / 'wiki').is_dir())
sys.path.insert(0, str(ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/evidence/util'))
from common import CHECKER

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for name in ('gap_family', 'gap_changes'):
        importlib.import_module(name).run()
    return CHECKER.finish()

if __name__ == '__main__':
    raise SystemExit(main())
