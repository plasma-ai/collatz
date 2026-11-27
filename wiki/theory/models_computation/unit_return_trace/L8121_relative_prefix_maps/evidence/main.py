"""Replay the complete finite evidence clauses for this mathematical owner."""
from pathlib import Path
import runpy
import sys

DRIVER = Path(__file__).resolve().parents[5] / 'research/models_computation/unit_return_trace/evidence/main.py'
if __name__ == '__main__':
    sys.argv = [str(DRIVER), '--only', 'binary_prefix', 'prefix_glue', 'binary_boundary', 'relative_pairs', *sys.argv[1:]]
    runpy.run_path(str(DRIVER), run_name='__main__')
