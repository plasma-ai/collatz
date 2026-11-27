"""Run all exact finite forced transitions, common cores and complete corridors; analytic proof remains separate."""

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
        checker.check('forced transitions, common cores and complete corridors', True)
        output = HERE / "output"
        output.mkdir(exist_ok=True)
        (output / "results.json").write_text(json.dumps(data, indent=2) + "\n")
    except (AssertionError, ArithmeticError, RuntimeError, ValueError) as error:
        checker.check('forced transitions, common cores and complete corridors', False, str(error))
    print("Finite exact evidence; the analytic all-scale statement requires its written proof.")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
