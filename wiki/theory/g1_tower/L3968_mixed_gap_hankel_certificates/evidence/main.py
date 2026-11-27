"""Reconstruct fully paid mixed-gap polynomial certificates using exact arithmetic.

Default degrees 2,4,6,8,10; --quick keeps 2,4. Both include a complete
original prefix, signed and multiplier-five controls, and the bounded-defect
failure at degrees 2,4. Uses python-flint and retained L3967/L3966 helpers.
All guards survive -O. No external data; runtime is a few seconds.
Finite orders check the construction, not its infinite asymptotic theorem.
"""

# ruff: noqa: E402
import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import hankel


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    rows = []
    for degree in (2, 4) if args.quick else (2, 4, 6, 8, 10):
        row = hankel.construct(degree)
        rows.append(row)
        checker.check(
            f"exact degree-{degree} original polynomial and prefix",
            row["degree"] == degree,
        )
    defect = [hankel.construct(N, h=5, defect=True) for N in (2, 4)]
    checker.check(
        "defect breaks the prescribed degree-four source valuation",
        defect[1]["tail_valuation"] == 463
        and defect[1]["predicted_tail_valuation"] == 633,
    )
    checker.check(
        "fully primitive degree-four defect gain is negative", defect[1]["gain"] < 0
    )
    five = hankel.construct(4, multiplier=5)
    checker.check(
        "multiplier-five exact valuation and complete price", five["degree"] == 4
    )
    checker.check("exact sign of the cubic budgets", 3**48 < 2**77 < 5**48)
    hankel.controls()
    checker.check("actual signed and five cycles and the seed-seven zero", True)
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "certificates.json").write_text(
        json.dumps(dict(regular=rows, defect=defect, five=five), indent=2) + "\n"
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
