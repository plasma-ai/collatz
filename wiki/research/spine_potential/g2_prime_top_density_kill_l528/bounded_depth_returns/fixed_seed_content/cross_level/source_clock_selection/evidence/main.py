"""Exact finite evidence for source clocks, paid rows and binary run content.

Run from any directory with the repository environment. All fixtures are literal
integers in these modules; no private or cached input is required. The default
run includes the complete binary cylinder enumeration through twenty macros.
Algebraic universal statements are proved in the associated claim pages.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from common import ROOT, TMP
sys.path.insert(0, str(ROOT))
from tools import Checker, evidence_parser
import arithmetic
import controls
import neighbor_centers
import phase_transport
import period_windows
import period_determinants
import endpoint_transport
import clock_bank
import synchronized
import paid_pencil
import run_precision
import run_lock
import content_congruence
import witnesses

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    jobs = [('paid four-zero source pullbacks', lambda: arithmetic.run('sections')),
            ('formal terminal controls', lambda: arithmetic.run('formal')),
            ('binary cylinders through twenty and literal paid phases', lambda: arithmetic.run('gebin')),
            ('counterexamples and independent depth-twelve enumeration', controls.main),
            ('neighbor centers on every cylinder through fourteen', neighbor_centers.main),
            ('adjacent neighbor-phase transport', phase_transport.main),
            ('moving period windows and full paid lifts', period_windows.main),
            ('period mismatch determinants with actual scalars', period_determinants.main),
            ('one-source endpoint driver and odd content', endpoint_transport.main),
            ('complete clock palettes and content replenishment', clock_bank.main),
            ('complete synchronized banks on two originals', synchronized.main),
            ('paid affine pencil and its zero boundary', paid_pencil.main),
            ('run clocks, native lattice and quinary control', run_precision.main),
            ('two literal primitive repetition witnesses', run_lock.main),
            ('simultaneous content and phase obstruction', content_congruence.main),
            ('complete reset and same-direction earlier paid lifts', witnesses.reset_and_lifts),
            ('original 4591 and 6811 terminal-phase controls', witnesses.terminal_controls),
            ('exact finite scope and pinned witness values', witnesses.coverage)]
    for name, job in jobs:
        capture = StringIO()
        try:
            with redirect_stdout(capture):
                job()
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
            return checker.finish()
        checker.check(name, True)
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
