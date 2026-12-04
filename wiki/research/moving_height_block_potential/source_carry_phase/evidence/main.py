"""Reconstruct source/carry phase evidence from exact retained inputs.

Default: all finite checks, including exact rational/radical certificates,
complete native small-height reveals, and labelled floating diagnostics.
Use --phase to select a construction. --samples adds the optional two
million-source OH diagnostic; it is not a proof check. Generated output
is ignored. Arithmetic: Python integers and Fractions, 64-bit integer
arrays with explicit height/valuation/overflow guards, and integer radical
enclosures; Fourier and sampled values use diagnostic floating arithmetic.
Dependencies: the project tools package, NumPy, Python's standard library,
and a C compiler supporting unsigned __int128 (CC, default cc) for the tail
phase's fresh complete height-26 census. The carry-moment phase also needs
a C++17 compiler supporting unsigned __int128 (CXX, default c++) for a
fresh complete height-28 census, checked against Python at height 22.
Both compile into ignored output/.
Expected runtime: one to several minutes on one CPU; optional sampling adds
work. All validation remains active with python -O. No finite run
proves HIGH, OH, CORE2, NW32, D16 or convergence.

From the repository root:
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/evidence/main.py
"""
from pathlib import Path
import contextlib
import runpy
import sys

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
PHASES={
    'reference':[
        ('reference_checks','exact reference constants, suffixes and native control panel'),
        ('bank_payment','exact growing-bank constants and cardinalities'),
        ('digits','exact residue recursion and diagnostic mixed-radix comparison'),
        ('spectral','diagnostic full spectral pairing comparisons'),
    ],
    'reveal':[
        ('certificates','exact positive-fibre, positive-reveal and local/reflected certificates'),
        ('reveal','complete native guarded reveals and finite diagnostic sums'),
        ('odd_reveal','complete native odd reveals and finite diagnostic sums'),
    ],
    'prefix':[
        ('paired_residue','exact carry means and resonance constants; diagnostic pair factors'),
        ('resonant_prefix','exact prefix tails and completion weights; diagnostic character pairing'),
        ('native_phase_controls','exact original-source carries and all native controls'),
        ('rounding_family','exact native truncation failure and unique-integer guard'),
    ],
    'tail':[
        ('tail_checks','fresh complete h26 census, native witnesses and exact reference failures'),
    ],
    'terminal':[
        ('terminal_lattice','exact congruence recovery, carry recognition and relaxed-count failures'),
        ('terminal_pairing','exact terminal-class native/reference counterexamples'),
    ],
    'carry_moment':[
        ('carry_moment_checks','exact native carry states, source costs and conditional moment normalization'),
    ],
}


def main():
    parser=evidence_parser(__doc__,quick=False)
    parser.add_argument('--phase',choices=['all',*PHASES],default='all')
    parser.add_argument('--samples',action='store_true',help='also replay optional OH sampling diagnostic')
    args=parser.parse_args()
    checker=Checker()
    out=HERE/'output'
    out.mkdir(exist_ok=True)
    sys.path.insert(0,str(HERE/'util'))
    jobs=[job for phase,parts in PHASES.items() if args.phase in ('all',phase) for job in parts]
    if args.samples:
        jobs.append(('sample_reveal','optional uniform-source OH diagnostic'))
    for module,label in jobs:
        saved_argv=sys.argv
        try:
            sys.argv=[str(HERE/'util'/(module+'.py')),str(out/(module+'.json'))]
            with (out/(module+'.txt')).open('w') as stream, contextlib.redirect_stdout(stream):
                runpy.run_path(sys.argv[0],run_name='__main__')
        except Exception as exc:
            checker.check(label,False,str(exc))
            break
        else:
            checker.check(label,True)
        finally:
            sys.argv=saved_argv
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
