"""Replay exact finite growth, prefix, last-exit and native-control checks.

The infinite growth-ladder conclusion is proved in prose, not by this check.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.checks import run


def exact_fields(value):
    """Ignore descriptive floating-point output; compare all exact fields."""
    if isinstance(value, dict):
        return {
            k: exact_fields(v) for k, v in value.items() if not isinstance(v, float)
        }
    if isinstance(value, list):
        return [exact_fields(v) for v in value]
    return value


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        observed = exact_fields(run())
        expected = json.loads(
            (Path(__file__).parent / 'assets/controls.json').read_text()
        )
        checker.check(
            'exact windows, boundaries and complete ordinary histories',
            observed == expected,
        )
        checker.check('native quinary discount fails', 3**33 < 2**53 < 5**33)
    except Exception as error:
        checker.check('exact finite replay', False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
