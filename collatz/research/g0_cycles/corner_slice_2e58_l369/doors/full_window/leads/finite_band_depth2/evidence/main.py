#!/usr/bin/env python3
"""Run L718's retained finite-band evidence and forward all command-line options.

The default checks take about twenty seconds. A failed check exits nonzero;
the three documented planted controls must fail. No cached result is read.
"""

from pathlib import Path
import runpy

if __name__ == '__main__':
    repo = Path(__file__).resolve().parents[9]
    target = repo / 'collatz/theory/g0_cycles/L718_finite_depth_two_corner_band/evidence/main.py'
    runpy.run_path(str(target), run_name='__main__')
