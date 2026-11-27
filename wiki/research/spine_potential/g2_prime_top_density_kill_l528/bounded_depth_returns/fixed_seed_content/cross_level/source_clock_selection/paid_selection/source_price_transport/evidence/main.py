"""Exact finite source-price and rational-power checks.

Checks arbitrary-return cosets (z=2..249,T<12), 472 K=1 anchors and
96 independent brute comparisons, 275 adjacent pairs, 1250 scalar transports,
80 native/full-window rows, nine exact free-scalar envelopes (11850 nonsingular
triples), nine finite extension comparisons, bridge/coset window tests,
a 791-bit de Bruijn cylinder, and signed/native-quinary controls.
Arithmetic: unbounded Python integers, Fraction, exact python-flint HNF/LLL;
LLL/nearest-plane prices are upper bounds, not certified integer minima.
The LP witnesses and exhaustive triples certify only the listed fixed targets.
Dependencies: repository environment, including python-flint. No network.
Run from the repository root with uv run --no-sync python <this path>.
Expected runtime: about one minute. No cofinal or infinite exclusion is checked.
All generated output is disposable; retained assets are replayed independently.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import importlib
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'util'))
from shared import ROOT
sys.path.insert(0,str(ROOT))
from tools import Checker, evidence_parser

JOBS = ('general_coset', 'check_bridge_windows', 'source_repairs', 'first_return_price', 'full_content_transport', 'conductor_transport', 'growing_bank', 'asymptotic_controls', 'complete_window_price', 'odd_scalar_envelope', 'early_plateau_test', 'dual_transport', 'certificates')

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker=Checker()
    for name in JOBS:
        try:
            with redirect_stdout(StringIO()):
                importlib.import_module(name).main()
        except Exception as error:
            checker.check(name,False,f'{type(error).__name__}: {error}')
            return checker.finish()
        checker.check(name,True)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
