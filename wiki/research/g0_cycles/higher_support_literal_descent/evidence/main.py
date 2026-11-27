"""Exact witnesses, controls, subclass identities, and the binary-word census.

Run from the repository root with uv run --no-sync python -O and this path.
Default: the full stated 6,007,232-target census. --quick omits the five N=10
cells, retaining 90,705 targets. Neither mode proves the open selector.
No files are written. See the evidence index for the mathematical scope.
"""

import json
from pathlib import Path

from tools import evidence_parser
from util.census import run as census
from util.exact import CHECKER
from util.finite import run as finite_checks


def main():
    args = evidence_parser(__doc__).parse_args()
    fixtures = json.loads((Path(__file__).parent / 'assets' / 'witnesses.json').read_text())
    finite_checks(fixtures)
    census(args.quick)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
