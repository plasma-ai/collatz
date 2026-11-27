"""Rerun exact finite checks for the integer ceiling and its selection limits.

These checks support author-recorded proofs. They do not infer an infinite
H1 orbit or a cofinal lower supplier from a finite sample.
"""

import subprocess
import sys
from pathlib import Path

from tools import evidence_parser

sys.set_int_max_str_digits(100000)
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from carry import run as carry_checks  # noqa: E402
from cofactors import run as cofactor_checks  # noqa: E402
from common import CHECK, PREFIX, require  # noqa: E402
from geometry import run as geometry_checks  # noqa: E402
from sparse import run as sparse_checks  # noqa: E402


def main():
    evidence_parser(
        'Check integer-carry bounds, complete geometry and cofactor witnesses.',
        quick=False,
    ).parse_args()
    # The polygons and minima used below are checked from their full constraints
    # on every invocation. No cached success report is consumed.
    command = [sys.executable]
    if sys.flags.optimize:
        command.append('-O')
    command.append(str(PREFIX / 'main.py'))
    result = subprocess.run(command, check=False)
    require('complete reused prefix certificates pass afresh', result.returncode == 0)
    carry_checks()
    sparse_checks()
    geometry_checks()
    cofactor_checks()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
