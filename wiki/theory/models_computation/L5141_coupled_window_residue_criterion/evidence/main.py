"""Complete fixed residue fixtures and integer counterexamples.

Delegate to the shared exact implementation with no duplicated mathematics.
The shared quick mode covers every fixed fixture relevant to this claim.
"""

from pathlib import Path
import runpy
import sys

DRIVER = (
    Path(__file__).resolve().parents[4]
    / 'research/models_computation/coupled_window_refutation/evidence/main.py'
)

if __name__ == '__main__':
    sys.argv = [str(DRIVER), '--quick', *sys.argv[1:]]
    runpy.run_path(str(DRIVER), run_name='__main__')
