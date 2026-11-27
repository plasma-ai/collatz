"""Exact author evidence for L9124-L9126 and their literal-selection context.

Run from the repository root with uv run --no-sync python -O and this path.
Default and --quick reconstruct the same full finite certificates. Arithmetic
is integer/Fraction; inputs are specified in util/. No numerical optimization
or cached outputs are premises. The all-length conclusions use the written
finite reductions and algebraic proofs, not extrapolation from sample words.
Writes only ignored output/. Optional produce.py explores a fixed-weight model.
"""
import contextlib
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    root = Path(__file__).resolve().parent
    output = root / "output"
    output.mkdir(exist_ok=True)
    sys.path.insert(0, str(root / "util"))
    import lattice
    import primitive
    import retuning
    import selection

    checker = Checker(quiet=True)
    for module in (selection, primitive, lattice, retuning):
        with (output / (module.__name__ + ".log")).open("w") as log:
            with contextlib.redirect_stdout(log):
                module.main()
        checker.check(module.__name__ + " exact reconstruction", True)

    # Pin the precisely stated finite domains, not a minimum workload count.
    selected = json.loads((output / "selection.json").read_text())
    expected = [(5005, 186, 13, 8), (35, 0, 0, 0), (210, 9, 0, 0)]
    observed = [tuple(row["counts"][key] for key in ("words", "positive", "paid", "peak"))
                for row in selected["source_first_planes"]]
    checker.check("fixed source-simplex domains and acceptance counts", observed == expected)
    reduced = json.loads((output / "primitive.json").read_text())
    expected = [(5005, 186, 126, 8, 8), (5005, 34, 27, 2, 2)]
    observed = [tuple(row["counts"][key] for key in
                      ("words", "positive", "positive_peak", "coefficient_paid_peak", "value_paid_peak"))
                for row in reduced["planes"]]
    checker.check("primitive matrices and complete fixed-plane domains", observed == expected)
    checker.check("restricted eight-letter primewise probe",
                  reduced["primewise"] == {"tested": 490, "witness": None})
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
