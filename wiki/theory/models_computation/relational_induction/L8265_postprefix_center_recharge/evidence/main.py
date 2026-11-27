"""L8265: regenerate exact post-prefix witnesses and replay entire head certificates.

The default checks r=1,2,3,4; --quick checks r=1,2, retaining the finite
rank counterexample. Delegates to the retained shared evidence; no caches.
"""

from pathlib import Path
import runpy
import sys

SUITE = Path(__file__).resolve().parents[6] / 'wiki/research/models_computation/relational_induction/top_bit_trace/evidence'
sys.path.insert(0, str(SUITE))
sys.argv = [str(SUITE / 'main.py'), '--section', 'recharge', *sys.argv[1:]]
runpy.run_path(str(SUITE / 'main.py'), run_name='__main__')
