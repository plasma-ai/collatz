"""Exact finite certificates for the ordered pair-energy argument.

Default: complete canonical source trees at input depths 0..14, terminal
at most 16; 32767 original-source prefix debts; 25 literal cut identities;
fixed starts through 2000 steps; binary-block, atomic and control witnesses;
the finite cycle data for the analytic all-horizon cut-47 estimate;
carry-credit identities, four-child boundary bounds, and rigorous complete-law
energy enclosures at H=22,26,28,55. --carry-credit-only restricts coverage
to the four carry-credit modules, including the cycle certificate rerun.
Integer/Fraction arithmetic and 160-bit integer fourth-root enclosures only.
Dependencies: Python standard library and repository tools.Checker. Run with
uv run --no-sync python -O followed by this path, from the repository root.
Expected runtime: a few minutes. No data downloads or prior output are read.
These tests do not prove the universal source-time supplier or L529.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys

from tools import evidence_parser
from util import atomic, binary, boundary, credit, credit_controls, credit_tail, cumulative, cuts, energy, fixed_tail, records, rows, source_time


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--carry-credit-only', action='store_true',
                        help='Check only the carry, boundary, tail and control certificates.')
    args = parser.parse_args()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    credit_modules = (credit, boundary, credit_tail, credit_controls)
    modules = credit_modules if args.carry_credit_only else (
        energy, rows, atomic, records, cumulative, source_time, cuts, binary, fixed_tail,
    ) + credit_modules
    if args.carry_credit_only:
        print('Reduced scope: carry-credit certificates only.', flush=True)
    for module in modules:
        name = module.__name__.rsplit('.', 1)[-1]
        print(f'Checking {name}', flush=True)
        capture = StringIO()
        with redirect_stdout(capture):
            module.main()
        text = capture.getvalue()
        (output / (name + '.jsonl')).write_text(text)
        energy.checker.check(f'{name} produced its checked diagnostics', bool(text))
    return energy.checker.finish()


if __name__ == '__main__':
    sys.exit(main())
