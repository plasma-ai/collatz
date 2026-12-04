"""Exact cyclic schedule, defect, valuation and coverage checks.

Full and --quick have identical finite coverage. Integer and Fraction arithmetic;
finite tests do not establish the universal claims. Run from the repository root
with uv run --no-sync python <this path>. Expected runtime: under two minutes.
"""
from pathlib import Path
import runpy
import sys
from tools import evidence_parser

evidence_parser(__doc__).parse_args()
p = Path(__file__).resolve().parent
(p / 'output').mkdir(exist_ok=True)
sys.path.insert(0, str(p / 'util'))
for name in ('defects', 'lattice', 'zero_sources', 'controls', 'peaks', 'rotations', 'coasts'):
    runpy.run_path(str(p / 'util' / (name + '.py')), run_name='__main__')
print('All cyclic schedule obligations passed; finite scope only.')
