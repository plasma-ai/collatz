"""Run all exact finite exit, Green and exact capacity fixtures; analytic proof remains separate."""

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
        checker.check('exit, Green and exact capacity fixtures', True)
        output = HERE / "output"
        output.mkdir(exist_ok=True)
        (output / "results.json").write_text(json.dumps(data, indent=2) + "\n")
    except (AssertionError, ArithmeticError, RuntimeError, ValueError) as error:
        checker.check('exit, Green and exact capacity fixtures', False, str(error))
    print("Finite exact evidence; the analytic all-scale statement requires its written proof.")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
