"""Check finite lift bounds, exact reindexing and genuine forced paths for block lengths one through six."""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.identities import checks

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        data = checks()
        checker.check("finite lift identities, row-ratio witnesses and controls", True)
        output = HERE / "output"
        output.mkdir(exist_ok=True)
        (output / "results.json").write_text(json.dumps(data, indent=2) + "\n")
        print(f"{data['checks']} exact finite checks; block lengths 1 through 6.")
    except (AssertionError, ArithmeticError, RuntimeError, ValueError) as error:
        checker.check("finite lift identities, row-ratio witnesses and controls", False, str(error))
    print("The written proof carries all infinite-series and all-scale assertions.")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
