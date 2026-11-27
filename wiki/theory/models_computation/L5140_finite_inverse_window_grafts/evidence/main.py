"""Complete fixed-tail inverse-family replay.

Delegate to the shared exact implementation with no duplicated mathematics.
Default: full family enumeration; --quick omits that enumeration.
"""

from pathlib import Path
import runpy
import sys

DRIVER = (
    Path(__file__).resolve().parents[4]
    / 'research/models_computation/coupled_window_refutation/evidence/main.py'
)

if __name__ == '__main__':
    sys.argv = [str(DRIVER), *sys.argv[1:]]
    runpy.run_path(str(DRIVER), run_name='__main__')
