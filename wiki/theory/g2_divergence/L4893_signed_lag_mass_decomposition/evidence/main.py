"""Replay signed lag identities, finite preparations and original-source prices.

Infinite completion and the stated scope restrictions are proved in prose.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import finite_repair, lag_mass_checks, normalized_preparations, preparations


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    assets = Path(__file__).parent / 'assets'
    jobs = (
        (
            'finite lag identities and controls',
            'attack_checks.json',
            lag_mass_checks.run,
        ),
        ('complete preparation searches', 'preparation_mass.json', preparations.run),
        (
            'fixed ordinary realization and native controls',
            'repair_checks.json',
            finite_repair.run,
        ),
        (
            'normalized preparation at length twenty',
            'normalized_selection_20.json',
            lambda: normalized_preparations.run(20),
        ),
        (
            'normalized preparation at length twenty-eight',
            'normalized_selection_28.json',
            lambda: normalized_preparations.run(28),
        ),
    )
    for label, filename, run in jobs:
        try:
            observed = run()
            expected = json.loads((assets / filename).read_text())
            checker.check(label, observed == expected)
        except Exception as error:
            checker.check(label, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
