"""Check finite dual bounds, odd-image localization and paid block comparisons.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/block_exchange/evidence/main.py

Uses exact integer/rational arithmetic and python-flint. Default coverage is
five localized image cases, nine block comparisons, three signed/integer
controls, 105 fixed-norm comparisons and six geometric-depth certificates.
--quick omits the three largest block ranges only. See _index.md for scope.
Finite checks do not establish the all-H1 block-contraction estimate.
"""

# Local evidence helpers resolve after their repository-relative search path.
# ruff: noqa: E402
from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import integral
import scope
import exchange
import controls
from common import CHECKS


def exact(value):
    if isinstance(value, dict):
        return {k: exact(v) for k, v in value.items() if not isinstance(v, float)}
    if isinstance(value, (tuple, list)):
        return [exact(v) for v in value]
    return value


def read(name):
    return json.loads((HERE / "assets" / name).read_text())


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checker.check("small complete-minimum controls", integral.small_checks() == 5040)
    checker.check("fixed-norm dual comparisons", scope.fixed_norm_checks() == 105)
    expected_scope = read("scope.json")
    checker.check(
        "geometric-depth certificates",
        scope.geometric_calibration() == expected_scope["geometric_H1_calibration"],
    )
    checker.check(
        "nonconvex and mixed-gap counterexamples",
        scope.nonconvex_and_gap() == expected_scope["scope_counterexamples"],
    )
    selections = read("selection.json")
    checker.check(
        "localized-image input coverage",
        [(r["kind"], r["N"]) for r in selections]
        == [
            ("tm", 200),
            ("tm", 400),
            ("quadratic", 200),
            ("burst", 200),
            ("seed63728127", 152),
        ],
    )
    for expected in selections:
        actual = integral.lambda_case(expected["kind"], expected["N"])
        checker.check(
            f"{expected['kind']} {expected['N']}: saturated coefficients and full primitive lifts",
            exact(actual) == exact(expected),
        )
    blocks = read("blocks.json")
    expected_plan = [
        ("tm", [132, 134]),
        ("burst", [88, 90]),
        ("seed63728127", [100, 152]),
        ("tm", [200, 400]),
        ("quadratic", [200, 400]),
        ("burst", [176, 352]),
        ("tm", [200, 400, 600, 800]),
        ("quadratic", [200, 400, 600, 800]),
        ("burst", [176, 352, 528, 704]),
    ]
    checker.check(
        "block input coverage",
        [(r["kind"], r["cuts"]) for r in blocks] == expected_plan,
    )
    for expected in blocks:
        if args.quick and max(expected["cuts"]) > 400:
            continue
        actual = exchange.run(expected["kind"], expected["cuts"])
        checker.check(
            f"{actual['kind']} {actual['cuts']}: complete norms, content and matrix comparison",
            exact(actual) == exact(expected),
        )
        if actual["kind"] == "burst" and actual["cuts"] == [88, 90]:
            checker.check(
                "one-step paired monotonicity is false",
                actual["endpoint"]["pair_gain_drops"],
            )
        if actual["kind"] == "seed63728127":
            checker.check(
                "actual root survives and replacement gain drops",
                actual["root_at_start"]
                and actual["root_at_end"]
                and actual["endpoint"]["pair_gain_drops"],
            )
    checker.check(
        "three positive block PSD certificates",
        [r["endpoint"]["gram_contraction_bits"] for r in blocks[3:6]] == [42, 39, 107],
    )
    signed = read("controls.json")
    checker.check(
        "control input coverage",
        [(r["M"], r["multiplier"], r["eta"]) for r in signed]
        == [(7, 3, 1), (5, 3, -1), (13, 5, 1)],
    )
    for expected in signed:
        actual = controls.run(
            expected["M"], expected["multiplier"], expected["eta"], 40
        )
        checker.check(
            f"control {actual['M']},{actual['multiplier']},{actual['eta']}: source and root retained",
            exact(actual) == exact(expected),
        )
    checker.check("internal exact obligations executed", CHECKS.passed > 0)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
