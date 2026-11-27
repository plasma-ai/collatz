"""Exact evidence for the phase-matched forward shadow switch.

Python integers and Fraction verify the fixed prefixes, the all-q prefix
recurrence's finite bases, q=3..30 and three complete parity exits, and
30 two-parameter positive merger calibrations with actual exponent lifts.
Retained words and three original congruences are read from assets. Complete
native control cycles are checked. Runtime is a few seconds, memory below
1 GiB. The owning proof supplies the unbounded-parameter deductions;
these checks do not prove global source coverage or an original-mass tail.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.phase_switch import run


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)

    def check(ok, name):
        if not checker.check(name, bool(ok)):
            raise RuntimeError(name)

    fixtures = json.loads((Path(__file__).parent / "assets" / "phase_switch.json").read_text())
    run(check, fixtures)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
