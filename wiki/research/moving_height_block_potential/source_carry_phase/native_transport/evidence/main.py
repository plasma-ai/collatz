"""Check native source-exchange transport at its stated finite scope.

Default coverage: fresh full cores h=12,16,20; h=20,22 greedy certificates;
h=20 full original-carry certificate; exact selected h=75,90 donor competition;
the retained shared-supply cut; signed edge-energy certificates; the paired
family's exact constants and finite native replay; original and native controls.
The infinite paired-family argument and general flow inequalities are written
proofs, not consequences of a finite run. No uniform transport or convergence
claim is checked. --quick omits the larger cores, full carried certificate,
and high-height competition, and reports that reduced coverage.

Arithmetic: integers, Fractions, certified integer roots, and bounded 64/128-bit
native enumeration and flows. Floating output only displays certified ratios.
Dependencies: project tools, NumPy, NetworkX, and a C++17 compiler supporting
unsigned __int128 (CXX, default c++). No external input or network is required.
Inputs resolve beside the script. --output-dir selects disposable products;
the default is ignored evidence/output/. Full expected runtime: one to several
minutes on one CPU, under 2 GiB. All obligations remain active with python -O.

uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/evidence/main.py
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

HERE = Path(__file__).resolve().parent


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--output-dir', type=Path, default=HERE / 'output')
    args = parser.parse_args()
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    os.environ['NATIVE_TRANSPORT_OUTPUT'] = str(out)
    sys.path.insert(0, str(HERE / 'util'))
    checker = Checker()
    cxx = shlex.split(os.environ.get('CXX', 'c++'))
    try:
        for name in ('native_transport', 'flow_certificate'):
            subprocess.run(cxx + ['-O3', '-std=c++17', str(HERE / 'util' / (name + '.cpp')),
                                  '-o', str(out / name)], check=True)
        checker.check('compile bounded exact native enumeration and capacity flow', True)
    except (OSError, subprocess.CalledProcessError) as exc:
        checker.check('compile exact helpers', False, str(exc))
        return checker.finish()
    heights = ['12'] if args.quick else ['12', '16', '20']
    jobs = [
        ('flow_certificate', heights),
        ('check_flow', []),
        ('energy_certificate', ['12'] if args.quick else ['12', '16']),
        ('paired_family', []),
        ('panel_replay', []),
        ('scope_checks', []),
    ]
    if not args.quick:
        jobs += [
            ('greedy_certificate', ['20', '22']),
            ('carried_certificate', ['20']),
            ('local_transport', []),
            ('high_competition', ['75', '72']),
            ('high_competition', ['90', '83']),
        ]
    jobs.append(('reported_bounds', ['quick'] if args.quick else []))
    if args.quick:
        print('REDUCED COVERAGE: h12 flow/energy, paired constants, shared cut and controls only')
    for module, arguments in jobs:
        path = HERE / 'util' / (module + '.py')
        label = module + (' ' + ' '.join(arguments) if arguments else '')
        saved_argv = sys.argv
        try:
            sys.argv = [str(path), *arguments]
            with (out / (label.replace(' ', '_') + '.txt')).open('w') as stream:
                with contextlib.redirect_stdout(stream):
                    runpy.run_path(str(path), run_name='__main__')
        except Exception as exc:
            checker.check(label, False, str(exc))
            break
        else:
            checker.check(label, True)
        finally:
            sys.argv = saved_argv
            gc.collect()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
