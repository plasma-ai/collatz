"""Check local residue circuits, their paid heights, and scoped repairs.

From the repository root: uv run --no-sync python followed by this path.
Exact integers and Fractions decide every certificate. Decimal logarithms are
display only. Required source words are retained in the adjacent height_rotation
owner, and the exact mass-bin routine belongs to contextual_heights. No cached
output or private artifact is an input. --quick has identical coverage.
The written proofs, not this finite replay, supply the universal implications.
"""
import contextlib
import importlib
import io
from pathlib import Path
import sys
import tempfile
import time
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
import circuit_paths

MODULES=['audit','repairs','packing','local_lift','controls','quotient','fourier_orbits','lattice_repair']

def main():
    evidence_parser(__doc__).parse_args()
    circuit_paths.OUTPUT.mkdir(exist_ok=True)
    circuit_paths.OUTPUT=Path(tempfile.mkdtemp(prefix='check-',dir=circuit_paths.OUTPUT))
    checker=Checker()
    for name in MODULES:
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
            (circuit_paths.OUTPUT/(name+'.txt')).write_text(transcript.getvalue())
            print('Elapsed %.2f s'%(time.monotonic()-started),flush=True)
    return checker.finish()

if __name__=='__main__':raise SystemExit(main())
