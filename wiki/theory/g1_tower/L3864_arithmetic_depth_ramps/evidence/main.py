"""Check the complete arithmetic-ramp Padé construction.

From the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3864_arithmetic_depth_ramps/evidence/main.py

The deterministic default checks twelve exact finite instances: r=1,2,4,8,
16,24 at h=16,b=g=1; three r=6 variants with b=2, g=2 or negative toll;
and multiplier-five controls at r=4,8,16. It checks Gaussian convolution
zeros, every denominator, least residual and retained endpoint valuations,
ordinary bounds and a complete fixed-source realization per instance.
Integer and Fraction arithmetic use the pinned Python environment. Typical
runtime is seconds. The infinite theorem rests on the proof, not this sample.
No claim of independent review or arbitrary-H1 coverage is made. Output is
disposable and is written only to output/.
"""
import contextlib
import json
from pathlib import Path
import sys
import traceback
from tools import Checker, evidence_parser

sys.path.insert(0,str(Path(__file__).resolve().parent/'util'))
import ramp_checks

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    sys.set_int_max_str_digits(1000000)
    output=Path(__file__).resolve().parent/'output'
    output.mkdir(exist_ok=True)
    checker=Checker()
    try:
        with (output/'ramp.json').open('w') as stream:
            with contextlib.redirect_stdout(stream):
                result=ramp_checks.pades()
                if len(result)!=12: raise ValueError('twelve declared cases')
                print(json.dumps(result,indent=2))
    except Exception:
        checker.check('complete signed ramp forms',False,traceback.format_exc())
    else:
        checker.check('complete signed ramp forms',True)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
