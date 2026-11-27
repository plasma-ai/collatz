"""Exact finite checks for complete prefix arithmetic and filtered full tails.

Default: all specified integer and rational tests. No floating-point result
determines success. The owning claims give the all-order arguments.
"""

from pathlib import Path
import sys

from tools import evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
import contact
import reciprocal
import tails
import pricing


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        "--suite",
        choices=(
            "all",
            "geometry",
            "packets",
            "actual",
            "inverse",
            "filters",
            "reciprocal",
            "pricing",
            "powers",
        ),
        default="all",
    )
    args = parser.parse_args()
    suites = {
        "geometry": (contact.audit, contact.formal, contact.dj),
        "packets": (
            contact.prefix,
            contact.jets,
            contact.zerojet,
            contact.overlap,
            tails.packet,
        ),
        "actual": (tails.actual,),
        "inverse": (tails.paired, tails.deflation),
        "filters": (tails.filters,),
        "reciprocal": (reciprocal.run_all,),
        "pricing": (pricing.run_pricing,),
        "powers": (pricing.run_powers,),
    }
    for name, checks in suites.items():
        if args.suite in ("all", name):
            print("Checking suite:", name, flush=True)
            for function in checks:
                function()
    return contact.CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
