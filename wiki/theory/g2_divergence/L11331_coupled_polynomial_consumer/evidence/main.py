"""Exact finite checks of the elementary coupled consumer; no S-unit proof check."""

import sys
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from pc_coupled import tests


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        result = tests()
        checker.check('elementary identities and native controls', True)
        checker.check(
            'declared finite pair and transport domain',
            result['counts']
            == {'pairs': 2233, 'transport': 22330, 'zero_or_dependent': 17},
        )
    except Exception as error:
        checker.check('elementary identities and native controls', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
