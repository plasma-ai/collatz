"""Full finite evidence for ordinary-cycle surgery and its exact obstructions.

All rational witnesses and native controls are checked with exact arithmetic.
Finite absence claims rerun their complete declared loops. These checks do not
establish existence of a nontrivial ordinary 3x+1 source or a universal selector.
"""

import json
import sys
from pathlib import Path
from time import perf_counter

# Evidence writes only disposable products below this owner's output directory.
sys.dont_write_bytecode = True

from util import (
    affine_returns,
    core,
    distributed_charge,
    fractional_selectors,
    helper_surgery,
    integer_selectors,
    offsets,
    rational_bridge,
    sparse_surgery,
    tail_residue,
)
from util.inputs import load_asset

from tools import Checker, evidence_parser


def canonical(value):
    """Normalize tuples for comparison with exact JSON inputs."""
    return json.loads(json.dumps(value))


def first_difference(actual, expected, path="result"):
    if type(actual) is not type(expected):
        return f"{path}: type {type(actual).__name__} != {type(expected).__name__}"
    if isinstance(actual, dict):
        if actual.keys() != expected.keys():
            return f"{path}: keys differ"
        for key in actual:
            difference = first_difference(actual[key], expected[key], f"{path}.{key}")
            if difference:
                return difference
    elif isinstance(actual, list):
        if len(actual) != len(expected):
            return f"{path}: length {len(actual)} != {len(expected)}"
        for index, (left, right) in enumerate(zip(actual, expected)):
            difference = first_difference(left, right, f"{path}[{index}]")
            if difference:
                return difference
    elif actual != expected:
        return f"{path}: {actual!r} != {expected!r}"
    return ""


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        "--quiet", action="store_true", help="print only the final verdict"
    )
    args = parser.parse_args()
    checker = Checker(quiet=args.quiet)
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    stages = (
        ("integer_selectors", integer_selectors.run),
        ("fractional_selectors", fractional_selectors.run),
        ("affine_returns", affine_returns.run),
        ("offsets", offsets.run),
        ("sparse_surgery", sparse_surgery.run),
        ("distributed_charge", distributed_charge.run),
        ("tail_residue", tail_residue.run),
        ("helper_surgery", helper_surgery.run),
        ("rational_bridge", rational_bridge.run),
    )
    summaries = {}
    for name, execute in stages:
        before = core.CHECK_COUNT
        start = perf_counter()
        try:
            result = canonical(execute())
            if name != "rational_bridge":
                expected = load_asset(f"expected_{name}.json")
                difference = first_difference(result, expected)
                core.require(not difference, difference)
            (output / f"{name}.json").write_text(json.dumps(result, indent=2) + "\n")
        except Exception as error:
            detail = f"{type(error).__name__}: {error}"
            checker.check(name, False, detail)
            summaries[name] = {"passed": False, "error": detail}
        else:
            count = core.CHECK_COUNT - before
            checker.check(f"{name}: {count:,} exact checks", True)
            summaries[name] = {"passed": True, "exact_checks": count}
        summaries[name]["seconds"] = round(perf_counter() - start, 6)
    summaries["scope"] = (
        "Full declared finite computations and accepted exact witnesses; "
        "author evidence, not an independent review or universal selector."
    )
    summaries["python_optimized"] = not __debug__
    summaries["verdict"] = checker.summary()
    (output / "summary.json").write_text(json.dumps(summaries, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
