"""Exact finite evidence for source cancellation and nonroot selection.

Default: all packet, direction, scope, record, tail and precision cases.
Integer/rational checks determine success; logarithms only label diagnostics.
The accompanying pages state the all-order proofs and the open H1 estimate.
"""

from pathlib import Path
import sys

from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
import directions
import packets
import precision
import scope_tests
import sources
from support import CHECKER


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        "--suite",
        choices=(
            "all",
            "claims",
            "packets",
            "directions",
            "scope",
            "records",
            "tails",
            "precision",
        ),
        default="all",
    )
    args = parser.parse_args()
    for suite in ("packets", "directions", "scope", "records", "tails", "precision"):
        if args.suite not in ("all", suite) and not (
            args.suite == "claims" and suite in ("packets", "directions")
        ):
            continue
        print("Checking suite:", suite, flush=True)
        if suite == "packets":
            packets.run_all()
        elif suite == "directions":
            directions.run_all()
        elif suite == "scope":
            scope_tests.scope_tests()
        elif suite == "records":
            for a in (3, 5):
                scope_tests.record_test(
                    "logdepth_random", sources.random_blocks(7, 1100, a), a, 5
                )
            scope_tests.record_test("balanced", sources.balanced_blocks(3, 1100), 3, 3)
        elif suite == "tails":
            scope_tests.tail_test(27, 3, 1, [0, 8, 16, 24], [12, 24, 32])
            scope_tests.tail_test(6171, 3, 1, [0, 24, 48], [12, 24])
            scope_tests.tail_test(7, 5, 1, [0, 8, 16], [12, 24])
            scope_tests.tail_test(17, 3, -1, [0, 8], [12, 24])
        else:
            precision.run_all()
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
