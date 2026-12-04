"""Replay the declared original-clock and digit-accounting evidence.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/continuation_accounting/evidence/main.py

Default and --quick have identical scope: the two power-family guard
classes at five lifts each, the thirteen specified first-return sources,
six exact retracing constructions, complete two-run tests at the three
specified first endpoints and later intervals, the retained merger words,
8190 GE words at least compatible roots, seven long GE histories, the
complete depth-12/13 GE cylinders below 2^84, two native chains, the
root-profile and real-window counterexamples, and four cycle controls.
Python integers and Fraction are used. Expected runtime is under one
minute and memory under 512 MiB. No finite replay proves a universal
rank, full C, or an unbounded block exclusion. Shared incoming decoders
come from the adjacent retained growing_mergers evidence. All guards
remain active under python -O. Inputs resolve from this file's path;
only disposable output is written under output/.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent

def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker()
    logs=[]
    for script in ('original_clock.py','ge_checks.py','census.py'):
        capture=StringIO()
        try:
            with redirect_stdout(capture):
                runpy.run_path(str(HERE/'util'/script),run_name='__main__')
            checker.check(script,True)
        except (AssertionError,ValueError,KeyError,IndexError,ArithmeticError,OSError) as error:
            checker.check(script,False,str(error))
        logs.append(script+'\n'+capture.getvalue())
    out=HERE/'output'
    out.mkdir(exist_ok=True)
    (out/'checks.txt').write_text('\n'.join(logs))
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
