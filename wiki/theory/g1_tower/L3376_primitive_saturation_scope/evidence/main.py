"""Exact author checks for L3376; scope is on the evidence page."""
from pathlib import Path
import runpy

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / 'pyproject.toml').is_file() and (p / 'wiki').is_dir())

if __name__ == '__main__':
    runpy.run_path(str(ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/evidence/main.py'), run_name='__main__')
