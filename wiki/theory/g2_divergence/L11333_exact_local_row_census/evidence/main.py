"""Exact local-row census, independent finite boxes and fixed-source fixtures."""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import row_census as census


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    tests = census.selftest()
    checker.check(
        '236 independent exhaustive boxes', tests['exhaustive_domains'] == 236
    )
    checker.check(
        'strict odd boundary is retained',
        tests['integer_half_failure_domains'] == 61
        and {(z['a'], z['b']) for z in census.census(3)} == {(1, -1), (1, 0), (1, 1)},
    )
    terminal = next(z for z in census.census(9) if (z['a'], z['b']) == (1, 0))
    checker.check(
        'terminal exact fraction is eligible', terminal['next_quotient'] is None
    )
    fixtures = census.fixtures()
    checker.check('nineteen unchanged-source cuts', len(fixtures) == 19)
    checker.check(
        'outside-cost separation certifies every fixture R',
        all(z['R_exact'] for z in fixtures),
    )
    out = Path(__file__).resolve().parent / 'output'
    out.mkdir(exist_ok=True)
    (out / 'census.json').write_text(
        json.dumps(dict(tests=tests, fixtures=fixtures), default=str, indent=2) + '\n'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
