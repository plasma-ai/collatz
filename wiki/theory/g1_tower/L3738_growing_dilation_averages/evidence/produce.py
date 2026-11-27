"""Optional complete-boundary diagnostics, not Haar certificates.

Run from the repository root with uv run --no-sync python -O and this
file's repository-relative path. NumPy and tools are required. The full
test takes about a minute and uses under one GiB; --quick uses source 3
only. Every finite identity is checked with explicit exceptions, including
under -O. Output is reproducible diagnostic data, not accepted evidence.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.graph_diagnostics import grid_iteration, random_batch


def main():
    arguments = evidence_parser(__doc__).parse_args()
    checker = Checker()
    cases = [(3, 3, 1, 65), (27, 3, 1, 70), (65535, 3, 1, 100),
             (13719698702457, 3, 1, 128)]
    samples = [(3, 3, 1, [5, 17, 65]),
               (13719698702457, 3, 1, [20, 44, 90, 128])]
    if arguments.quick:
        cases, samples = cases[:1], samples[:1]
    result = {"grid_iterations": [], "random_batches": []}
    for case in cases:
        for width in (1, 4, 16):
            row = grid_iteration(*case, width=width)
            result["grid_iterations"].append(row)
            checker.check(f"finite returned-weight identities for source {case[0]}, width {width}",
                          bool(row["records"]))
    for case in samples:
        row = random_batch(*case)
        result["random_batches"].append(row)
        checker.check(f"independent finite-circle identity for source {case[0]}",
                      bool(row["records"]))
    output = Path(__file__).parent / "output"
    output.mkdir(exist_ok=True)
    (output / "diagnostics.json").write_text(json.dumps(result, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
