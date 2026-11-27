"""Check the singular binary face, its exact two-mode repair and complete literal tail valuations.

Run from the repository root:
  uv run --no-sync python wiki/theory/g1_tower/L3994_aligned_critical_full_content_loss/evidence/main.py
Arithmetic is exact over Q or the stated prime-power quotient; dependencies
are the repository environment, python-flint and numpy where used.
Coverage: singular binary leading faces; exact rational two-mode borders at
B=4,16,64; direct complete two-mode determinants at B=4,16; normalized
literal tail sums to 2000 binary places and their complete determinants;
the normalization factors and polynomial full-content price bound.
Finite values check the proof; they do not establish an all-order bound.
Default and --quick perform the same complete stated finite replay.
Expected runtime: under a minute. Infinite assertions rely on the written proof.
No cached success output is accepted. Products go only to ignored output/.
"""
import contextlib
import json
import runpy
import sys
from pathlib import Path
from tools import evidence_parser
HERE=Path(__file__).resolve().parent
UTIL=HERE/'util'
sys.path.insert(0,str(UTIL))
from checks import checker,require

def main():
    evidence_parser(__doc__).parse_args()
    output=HERE/'output';output.mkdir(exist_ok=True)
    old=sys.argv[:]
    try:
        with (output/'replay.txt').open('w') as stream,contextlib.redirect_stdout(stream):
            for name in ['singular_face.py', 'binary_border.py', 'literal_tail.py']:
                sys.argv=[str(UTIL/name)]
                runpy.run_path(str(UTIL/name),run_name='__main__')
    finally:
        sys.argv=old
    rows=json.loads((output/'press_binary_repair.json').read_text())
    require([r['source_residual_v2'] for r in rows]==[414,7470,122094],'exact binary residual witnesses')
    literal=json.loads((output/'press_binary_literal.json').read_text())
    require([r['complete_tail_determinant_valuation'] for r in literal[:2]]==[414,7470],'complete literal source values')
    return checker.finish()

if __name__=='__main__':raise SystemExit(main())
