"""Exact source-selected inverse-word evidence.

Run from the repository root with uv run --no-sync python and this path.
The default replays the complete dyadic anchor frontier in two arithmetic
representations, all retained growing-word and signed-carry tests, small
ordinary anchor orbits, literal controls, late and contrary CRT families,
and both complete bounded cylinder searches. Arithmetic is exact integers
and Fractions. Dependencies are the standard library and tools.Checker;
the fixed source inputs are retained in ../native_exit/assets/native_inputs.json.
Expected runtime is below a minute and memory below 1 GiB.

--only core omits the exploratory cylinder census. No finite test proves
universal selection, Collatz or GE_bin; the written reductions supply the
stated infinite consequences. Every generated input is rebuilt in this
invocation. Failure remains nonzero under Python -O.
"""
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--only', choices=['core', 'cover'])
    args = parser.parse_args()
    checker = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    names = []
    if args.only != 'cover':
        names += ['anchor_frontier', 'check_frontier', 'guarded_carry', 'check_carry']
    if args.only != 'core':
        names.append('check_cover')
    flags = ['-O'] if sys.flags.optimize else []
    for name in names:
        log = output / (name + '.log')
        with log.open('w') as stream:
            result = subprocess.run(
                [sys.executable, *flags, str(HERE / 'util' / (name + '.py'))],
                stdout=stream, stderr=subprocess.STDOUT,
            )
        if not checker.check(name, result.returncode == 0,
                             '' if result.returncode == 0 else f'see output/{name}.log'):
            return checker.finish()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
