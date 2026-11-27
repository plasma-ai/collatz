"""Exact checks for L2008--L2013 and their bounded repair tests.

Run from the repository root with uv run --no-sync python <this path>.
Default: all sections, Python integers and Fraction, no external data.
The evidence index states every finite domain and its mathematical limits.
"""

from importlib import import_module
from pathlib import Path
import sys

from tools import evidence_parser


def main():
    parser = evidence_parser(__doc__, quick=False)
    sections = (
        'controls', 'normal_returns', 'arcs', 'sum_grid',
        'surgery', 'residue_returns', 'finite_primes',
    )
    parser.add_argument('--section', choices=('all',) + sections, default='all')
    args = parser.parse_args()
    sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
    from common import checker

    for section in sections:
        if args.section not in ('all', section):
            continue
        print('Checking', section, flush=True)
        try:
            import_module(section).run()
        except Exception as error:
            checker.check(section + ': ' + str(error), False)
            print('FAILED', section, repr(error), flush=True)
        else:
            checker.check(section + ': completed declared domain', True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
