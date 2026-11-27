"""Exact finite source-class, cone-certificate and variable-transport checks.

Run with uv run --no-sync python at this repository-relative path.
Uses Python integers, Fraction and python-flint, with no numerical optimizer.
Checks the original T1/GE windows, all extension rank branches, complete
antidiagonal content, stored primal/dual certificates and actual-path normals.
Default is the full deterministic suite; normally several minutes on one CPU.
The retained witnesses are finite. No infinite supplier or H2 cover is tested.
"""

from __future__ import annotations
import contextlib
import importlib
from pathlib import Path
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--output-dir", type=Path, default=HERE / "output")
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(HERE / "util"))
    import checks

    checker = Checker()
    stages = (
        "extension",
        "antidiagonal",
        "quotient_witnesses",
        "positive_witnesses",
        "construction",
        "variable_transport",
        "variable_normals",
    )
    for name in stages:
        checks.CHECKER = Checker(quiet=True)
        log = args.output_dir / (name + ".log")
        try:
            with log.open("w") as stream, contextlib.redirect_stdout(stream):
                importlib.import_module(name).main()
                print(checks.CHECKER.summary())
            ok = checks.CHECKER.passed
            detail = log.read_text()[-2500:]
        except (Exception, SystemExit) as error:
            ok, detail = False, f"{type(error).__name__}: {error}"
        if not checker.check(name, ok, detail):
            return checker.finish()
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
