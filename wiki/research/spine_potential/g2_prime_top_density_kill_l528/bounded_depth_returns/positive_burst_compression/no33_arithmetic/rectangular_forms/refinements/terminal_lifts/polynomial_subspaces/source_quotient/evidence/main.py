# evidence: full
"""Exact source-quotient, failed-selector and positive-grouping evidence.

Run from the repository root with uv run --no-sync python and this file's
repository-relative path. Uses exact Python integers and single-threaded
python-flint, with tools.Checker. No network or private inputs are used.
The default check replays twelve saturated source quotients (orders 6,12,24,36),
twenty exact even cofactor matrices, 4672 local words, 87376 consecutive head
determinants, 102 true-prefix shears,
67 abstract exact-minimum cases, three coprime two-place failures and repairs,
fifteen primitive even vectors, four jointly saturated companion kernels,
the relaxed-prefix failure and its safe rational line, 510 motif prefixes
with complete-tail odd-endpoint lifts,
18724 contiguous and 67928 arbitrary grouping cases, and controls.
Expected full runtime about twenty minutes and memory below 4 GiB.
--quick skips only the six large quotient recomputations (orders 24 and 36);
it still checks all retained large vector witnesses. Typical quick runtime
is about ten minutes. These finite checks do not prove a cofinal selector or L528.
Every obligation remains active under python -O.
"""

import runpy
import sys
from pathlib import Path

from tools import Checker, evidence_parser

sys.set_int_max_str_digits(0)
BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "util"))

from fixtures import (  # noqa: E402
    companions,
    controls,
    even_vectors,
    head_determinants,
    prefix_cases,
    quotient_case,
    relaxed_prefix,
    two_place,
)
from quotient import test as exact_minimum_test  # noqa: E402


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    expected = {
        "head_determinants.json",
        *(f"two_place_{n}.json" for n in (6, 9, 12)),
        *(
            f"even_vector_{word}_{n}.json"
            for word in ("tm", "p10", "rnd")
            for n in (3, 6, 12, 24, 36)
        ),
        *(
            f"quotient_{word}_{n}.json"
            for word in ("tm", "p10", "rnd")
            for n in (6, 12, 24, 36)
        ),
        "even_companion_rnd_24_1.json",
        "even_companion_tm_36_1.json",
        "even_companion_rnd_36_1.json",
        "even_companion_rnd_36_2.json",
        "prefix_shape_3.json",
        "prefix_shape_6.json",
        "relaxed_prefix_6.json",
        "line_repair_6.json",
    }
    checker.check(
        "complete exact fixture set",
        {p.name for p in (BASE / "assets").glob("*.json")} == expected,
    )

    def leg(label, function):
        try:
            function()
        except Exception as error:
            checker.check(label, False, str(error))
        else:
            checker.check(label, True)
        print(label + " checked", flush=True)

    for module in ("spaced", "ge", "ge_partitions", "bounded"):
        leg(
            module + " exact finite cases",
            lambda module=module: runpy.run_path(str(BASE / "util" / (module + ".py"))),
        )
    for label, function in (
        ("three coprime two-place failures and repairs", two_place),
        ("fifteen primitive even-column prices", even_vectors),
        ("four jointly saturated companion kernels", companions),
        ("87376 consecutive head determinants", head_determinants),
        ("67 exact three-integral minima", exact_minimum_test),
        ("102 genuine prefix shears", prefix_cases),
        ("relaxed prefix failure and safe line", relaxed_prefix),
        ("cycle controls and nonunit determinants", controls),
    ):
        leg(label, function)
    orders = (6, 12) if args.quick else (6, 12, 24, 36)
    if args.quick:
        print(
            "REDUCED COVERAGE: quotient recomputations at orders 24 and 36 skipped.",
            flush=True,
        )
    for n in orders:
        for word in ("tm", "p10", "rnd"):
            leg(
                f"exact quotient {word} n={n}",
                lambda word=word, n=n: quotient_case(word, n),
            )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
