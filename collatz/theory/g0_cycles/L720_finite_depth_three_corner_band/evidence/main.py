"""Run L720's complete canonical finite construction; forward all options.

From the repository root: uv run --no-sync python collatz/theory/g0_cycles/L720_finite_depth_three_corner_band/evidence/main.py.
The evidence and mathematical witness are retained at one research home.
"""
from pathlib import Path
import runpy
import sys


def main():
    root = next(parent for parent in Path(__file__).resolve().parents if (parent / 'pyproject.toml').is_file())
    entry = root / 'collatz/research/g0_cycles/corner_slice_2e58_l369/doors/full_window/leads/finite_band_depth3/evidence/main.py'
    sys.argv[0] = str(entry)
    runpy.run_path(str(entry), run_name='__main__')


if __name__ == '__main__':
    main()
