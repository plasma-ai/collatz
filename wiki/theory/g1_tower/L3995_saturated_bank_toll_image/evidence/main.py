"""Rebuild the saturated toll image, exact rank-two minima and literal finite coprime banks.

Run from the repository root:
  uv run --no-sync python wiki/theory/g1_tower/L3995_saturated_bank_toll_image/evidence/main.py
Arithmetic is exact over Q or the stated prime-power quotient; dependencies
are the repository environment, python-flint and numpy where used.
Coverage: saturated kernel images and exact norm bounds for three retained
formal tapes, first anchors 5,15,30 and sizes 3,5,8,12; exact global l1
minima over nonzero image values in all nine rank-two kernels; the 48Z
image counterexample; four literal positive finite coprime-bank realizers.
No higher-rank optimality or infinite integer-orbit conclusion is tested.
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
            for name in ['toll_image.py']:
                sys.argv=[str(UTIL/name)]
                runpy.run_path(str(UTIL/name),run_name='__main__')
    finally:
        sys.argv=old
    actual=json.loads((output/'toll_audit.json').read_text())
    retained=json.loads((HERE/'assets/toll_witnesses.json').read_text())
    require(actual==retained,'exact toll bounds, nine minima and finite-realizer witnesses')
    rows=[r for name in ('tm','rand1','rand2') for r in actual[name]]
    require(len(rows)==36 and sum(r['lower_excludes_consumer'] for r in rows)==30,'exact lower-bound test scope')
    minima=[r for r in rows if r['r']==3]
    require(len(minima)==9 and all(r['min_excludes_consumer'] for r in minima),'all nine exact rank-two minima fail the proposed allowance')
    return checker.finish()

if __name__=='__main__':raise SystemExit(main())
