"""Optional bounded synthesis; its output is not a verification result."""

import argparse
import json
from pathlib import Path

from util.counter_synthesis import solve
from util.mixed_synthesis import run


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--case",
        choices=("zero-credit", "counter", "one-drift", "mixed", "mixed-patterns"),
        default="zero-credit",
    )
    parser.add_argument("--dimension", type=int, default=3)
    parser.add_argument(
        "--bound", type=int, default=8, help="Zero means no parameter upper bound."
    )
    parser.add_argument("--timeout-ms", type=int, default=20000)
    parser.add_argument(
        "--integer",
        action="store_true",
        help="Integer rather than real variables for positive mixed maps.",
    )
    parser.add_argument("--initial-limit", type=int, default=34)
    args = parser.parse_args()
    if (
        args.dimension < 1
        or args.bound < 0
        or args.timeout_ms < 1
        or args.initial_limit < 3
    ):
        parser.error(
            "Require positive dimension and timeout, nonnegative bound, and initial limit at least 3."
        )
    bound = args.bound or None
    if args.case == "mixed":
        results = [
            run(
                args.dimension,
                bound,
                args.timeout_ms,
                real=not args.integer,
                initial_limit=args.initial_limit,
            )
        ]
    elif args.case == "mixed-patterns":
        patterns = (
            [[False, False, True], [False, False, True]],
            [[False, True, True], [False, True, True]],
            [[False, True, False], [True, False, True]],
            [[False, False, True], [False, True, False]],
        )
        results = [
            run(
                3,
                None,
                args.timeout_ms,
                rounds=3,
                real=True,
                pattern=p,
                initial_limit=34,
            )
            for p in patterns
        ]
    else:
        results = [
            solve(
                args.dimension,
                args.timeout_ms,
                bound,
                drift=args.case == "one-drift",
                zero_drift=args.case == "zero-credit",
            )
        ]
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    destination = output / "synthesis.json"
    destination.write_text(
        json.dumps(
            {"parameters": vars(args), "results": results}, indent=2, default=str
        )
        + "\n"
    )
    print(destination)
    for result in results:
        print([row["status"] for row in result["rounds"]])


if __name__ == "__main__":
    main()
