# evidence: full
"""Run L721's existing complete evidence from its durable home.

All options are forwarded. This entry contains no duplicated witness.
The proof and evidence index specify which clauses the executable checks.
"""
from pathlib import Path
import runpy
import sys


def main():
    root = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
    entry = root / 'collatz/research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/clipped_partitions/evidence/main.py'
    sys.path.insert(0, str(entry.parent))
    sys.argv[0] = str(entry)
    runpy.run_path(str(entry), run_name='__main__')


if __name__ == '__main__':
    main()
