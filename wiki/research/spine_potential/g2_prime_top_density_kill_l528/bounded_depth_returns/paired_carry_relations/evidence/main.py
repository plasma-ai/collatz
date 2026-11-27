"""Exact finite paired-carry evidence, run from the repository root.

Use uv run --no-sync python followed by this path. Integer and Fraction
arithmetic checks literal positive histories, polynomial deflation, full
content and one fixed zero-line witness. Required inputs are local assets.
The full check normally takes a few seconds. All checks survive -O; infinite
conclusions depend on the written proofs, not these finite checks.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import carry, filters


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    out = Path(__file__).resolve().parent / "output"
    out.mkdir(exist_ok=True)
    for name, run in (("literal propagation and complete primitive controls", carry.check),
                      ("deflation, moving filters and the fixed zero line", filters.check)):
        try:
            result = run()
            (out / ("carry.json" if run is carry.check else "filters.json")).write_text(
                json.dumps(result, indent=2) + "\n")
            checker.check(name, True)
        except Exception as error:
            checker.check(name, False, f"{type(error).__name__}: {error}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
