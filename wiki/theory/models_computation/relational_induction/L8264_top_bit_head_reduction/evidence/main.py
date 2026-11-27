"""L8264: literal top-bit identities, descent transfer, unbounded-family fixtures and controls.

Delegates to the retained shared evidence with --section prefix. Default
and --quick have identical coverage for this claim. No scratch inputs.
"""

from pathlib import Path
import runpy
import sys

SUITE = Path(__file__).resolve().parents[6] / 'wiki/research/models_computation/relational_induction/top_bit_trace/evidence'
sys.path.insert(0, str(SUITE))
sys.argv = [str(SUITE / 'main.py'), '--section', 'prefix', *sys.argv[1:]]
runpy.run_path(str(SUITE / 'main.py'), run_name='__main__')
