"""Replay full endpoint content and independently certified source precision.

Full: retained degree-181 certificate, endpoint lift, complete finite endpoint
geometry grid, and six source-kernel comparisons. Exact integer/Fraction and
python-flint, using retained L3356/L3353 helpers. Seconds to a minute.
--quick omits only the six kernel comparisons. Infinite formulas use the proof.
"""
from pathlib import Path
import json
import sys
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from direct_replay import replay
from endpoint_lift import endpoint_lift
import direct_geometry

CHECKER=Checker(quiet=True)

def check(ok,message):
    if not CHECKER.check(message,bool(ok)):
        raise RuntimeError(message)

def main():
    args=evidence_parser(__doc__).parse_args()
    output=HERE/'output'
    output.mkdir(exist_ok=True)
    data=replay(HERE/'assets/direct_congruence_n181.json',check)
    endpoint_lift(data,output,check)
    direct_geometry.check=check
    rows=direct_geometry.geometry_tests()
    check(len(rows)==60,'sixty declared larger endpoint geometry rows')
    (output/'geometry.json').write_text(json.dumps(rows,indent=2)+'\n')
    if not args.quick:
        import direct_compare
        direct_compare.check=check
        direct_compare.run_comparisons()
    return CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
