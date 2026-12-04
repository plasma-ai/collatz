"""Check the native phase reduction and its finite supporting constructions.

From the repository root:
uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/evidence/main.py

Default and only mode: exact occupancy witnesses at heights 40 and 102;
the complete 16384-case tail cover; exact rational phase cells at 75 and 90;
all original and control affine calibrations; two complete word-tree
constructions through height 8 and an independent native core replay;
compressed reference-volume crosschecks and exact radical brackets through
height 128; clock-payment integer constants and strip tests; exact small
Fourier residue convolutions. Python integers and Fractions carry all proof
comparisons. Complex Fourier samples are diagnostics only. Runtime is about
30 seconds. Outputs go to ignored output/. No finite panel proves HIGH,
CORE2, native independence, D16 or convergence. Checks remain active under -O.
"""
from pathlib import Path
import contextlib
import runpy

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
PHASES=(
    ('exact_intervals','full-carry native interval construction'),
    ('support_checks','occupancy witnesses, complete tail cover and controls'),
    ('phase_cells','high-height local and reflected phase failures'),
    ('clock_payment','clock-strip geometry and unbounded-proof constants'),
    ('common_intervals','common intervals and exact native first projection'),
    ('reference_volume','count-compressed full-carry reference brackets'),
    ('reference_checks','independent reference crosschecks'),
    ('fourier_factors','exact Fourier residue factors and dyadic resonances'),
    ('core_checks','independent direct original core split'),
)

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker=Checker()
    out=HERE/'output';out.mkdir(exist_ok=True)
    for module,label in PHASES:
        try:
            with (out/(module+'.txt')).open('w') as stream,contextlib.redirect_stdout(stream):
                runpy.run_path(str(HERE/'util'/(module+'.py')),run_name='__main__')
        except Exception as exc:
            checker.check(label,False,str(exc))
            break
        checker.check(label,True)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
