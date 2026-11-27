"""Reproduce the finite modulo25 and modulo175 coarsening experiments.

Run from the repository root with uv run --no-sync python -O and this path.
Default: both models, ordinary-prefix floors, dyadic exponent at most12.
All arithmetic is exact. These bounded failures are not premises of L9127
or L9128 and do not exclude other groups or source-dependent selectors.
Typically under two minutes, one thread; writes only ignored output/.
"""

import argparse
import contextlib
import json
from pathlib import Path
import sys

from tools import Checker

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "util"))
import coarsen25
import coarsen175


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=("25", "175", "both"), default="both")
    args = parser.parse_args()
    output = ROOT / "output"
    output.mkdir(exist_ok=True)
    checker = Checker(quiet=True)
    for model, function, filename, expected in (
        ("25", coarsen25.run, "higher_adic_cover_ordinary_floor.json", (7372800, 2079, 12, 0)),
        ("175", coarsen175.main, "joint_175_cover_ordinary_floor.json", (8847360, 0, 0, 0)),
    ):
        if args.model not in (model, "both"):
            continue
        with (output / ("coarsen" + model + ".log")).open("w") as log:
            with contextlib.redirect_stdout(log):
                function(max_power=12, ordinary=True)
        result = json.loads((output / filename).read_text())
        counts = tuple(sum(row[k] for row in result["panels"])
                       for k in ("candidates", "first_literal", "both_literal", "guarded"))
        checker.check("complete bounded modulo" + model + " experiment", counts == expected, str(counts))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
