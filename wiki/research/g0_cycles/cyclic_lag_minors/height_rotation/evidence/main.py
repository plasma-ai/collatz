"""Replay closed heights, rotation exclusions and their exact counterexamples.

From the repository root:
  uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/height_rotation/evidence/main.py

Covers the complete finite K<262144 reduction for depth-one profiles with at
most three components, exact full-norm failures, all retained closed sources,
paid affine contexts, local-lift counterexamples, every unit rotation on the
fixed long sources, native controls and literal clearings. No success cache
is read. Universal implications use the written proofs. Assertions are
explicit exceptions and survive python -O. --quick has identical coverage.
Uses exact integers/Fractions, SymPy and python-flint, in a single process.
"""
import contextlib
import importlib
import io
import sys
import time
from pathlib import Path
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
from paths import OUTPUT


def main():
    evidence_parser(__doc__).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    checker=Checker()
    for name in ['height_certificates','finite_rotation','local_lifts','layers',
                 'norm_examples','unit_image','blocks','lattice']:
        print('Checking '+name+' ...',flush=True)
        started=time.monotonic()
        transcript=io.StringIO()
        try:
            with contextlib.redirect_stdout(transcript):
                importlib.import_module(name).main()
        except Exception as error:
            checker.check(name,False,str(error))
            print(transcript.getvalue())
            break
        else:
            checker.check(name,True)
            print('Elapsed %.2f s'%(time.monotonic()-started),flush=True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
