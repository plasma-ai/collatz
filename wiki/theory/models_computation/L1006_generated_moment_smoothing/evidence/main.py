"""Check exact paired laws, finite moments, height-gap witnesses and conditional constants."""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import positive_law, height_gap


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    for name, module in [("positive laws and quadratic branches", positive_law),
                         ("height gaps and smoothing witnesses", height_gap)]:
        try:
            data = module.run()
            checker.check(name, True)
            (output / (module.__name__.split(".")[-1] + ".json")).write_text(
                json.dumps(data, indent=2) + "\n")
            print(f"{data['checks']} exact checks: {data['scope']}")
        except (ArithmeticError, RuntimeError, ValueError) as error:
            checker.check(name, False, str(error))
    print("No eventual smoothing estimate is certified by these finite checks.")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
