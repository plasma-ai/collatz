"""Exact evidence for mixed returns and protected even excursions.

Python integers and Fraction check the q=6 whole-entry merger, native
return constants and maximal-block exits, all mixed words of length at
most five plus four long words, original exponent lifts, the nine exact
old-companion formulas, the finite bases of the all-length comparison,
and all 21 exceptional center words. Positive even-run calibrations use
all nine modes at the stated finite r,h values. Full control cycles are
checked. The proof supplies the universal inductions and scope; no global
selector or original-mass tail is certified. Expected runtime is seconds,
memory below 1 GiB. The L5498 helper is a retained code dependency.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.excursions import run


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)

    def check(ok, name):
        if not checker.check(name, bool(ok)):
            raise RuntimeError(name)

    data = json.loads((Path(__file__).parent / "assets" / "excursions.json").read_text())
    run(check, data)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
