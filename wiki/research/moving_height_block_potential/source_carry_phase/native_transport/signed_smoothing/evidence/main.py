"""Check finite native signed smoothing and constants of conditional proofs.

Default: complete reveal-center cores h12,14; terminal-center cores h12,16;
all nonempty native Walsh characters h12,14,16; the stated high-cell and
spectral counterexamples; all seven original and five native control orbits;
exact exchange identities and constants of the Walsh and carry envelopes;
native band/window diagnostics and source-multiplicity transfer checks.
The --quick option omits h14/16 center and character runs and explicitly
reports reduced coverage. It does not certify the omitted spectral example.

Arithmetic is integer or outward rational, including certified root bounds.
Walsh transforms use bounded 128-bit source arithmetic and 32-bit integer
coefficients; all scope checks stay active under python -O. No finite run
proves either all-height native norm or the Walsh hypothesis.

Run from the repository root:
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/main.py

Dependencies: project tools, NumPy, and a C++17 compiler with unsigned
__int128 (CXX, default c++). No external input is needed. Paths resolve from
this file; output is disposable. Full runtime is normally under two minutes,
on one CPU and below 2 GiB. --output-dir selects a different output directory.
"""
from pathlib import Path
import contextlib
import gc
import os
import runpy
import shlex
import subprocess
import sys
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent


def main():
    parser=evidence_parser(__doc__)
    parser.add_argument('--output-dir',type=Path,default=HERE/'output')
    args=parser.parse_args()
    out=args.output_dir.resolve();out.mkdir(parents=True,exist_ok=True)
    os.environ['SIGNED_SMOOTHING_OUTPUT']=str(out)
    sys.path.insert(0,str(HERE/'util'))
    checker=Checker()
    jobs=[('walsh_constants',[]),('center_exact',['12'] if args.quick else ['12','14']),
          ('terminal_exact',['12'] if args.quick else ['12','16']),('scope_checks',[]),
          ('reported_bounds',['quick'] if args.quick else []),('band_checks',[])]
    if args.quick:
        print('REDUCED COVERAGE: h12 center/characters plus constants, high cells, controls, scope and band/window checks')
    for module,arguments in jobs:
        path=HERE/'util'/f'{module}.py'
        previous=sys.argv
        try:
            sys.argv=[str(path),*arguments]
            with (out/f'{module}.txt').open('w') as stream,contextlib.redirect_stdout(stream):
                runpy.run_path(str(path),run_name='__main__')
        except Exception as exc:
            checker.check(module,False,str(exc));return checker.finish()
        else:
            checker.check(module,True)
        finally:
            sys.argv=previous;gc.collect()
    try:
        executable=out/'walsh_exact'
        subprocess.run(shlex.split(os.environ.get('CXX','c++'))+
                       ['-O3','-std=c++17',str(HERE/'util/walsh_exact.cpp'),'-o',str(executable)],check=True)
        for h in ([12] if args.quick else [12,14,16]):
            with (out/f'walsh_h{h}.txt').open('w') as stream:
                subprocess.run([str(executable),str(h)],stdout=stream,check=True)
            checker.check(f'complete native Walsh characters h{h}',True)
    except (OSError,subprocess.CalledProcessError) as exc:
        checker.check('exact native Walsh check',False,str(exc))
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
