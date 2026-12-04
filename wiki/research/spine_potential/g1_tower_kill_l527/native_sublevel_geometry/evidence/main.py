"""Reconstruct the exact native ledgers, source circuits and control witnesses.

These finite checks do not certify the analytic all-size arguments or H1.
Both normal and --quick invocations run the same small, fixed witness sets.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser
from util import circuit_checks, native_checks


HERE = Path(__file__).resolve().parent


def canonical(value):
    """Use JSON's list and string-key conventions, omitting illustrative floats."""
    value = json.loads(json.dumps(value))
    if isinstance(value, list):
        for row in value:
            if isinstance(row, dict):
                row.pop("source_lower_log2", None)
    return value


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    reports = {}
    suites = [
        ("native_checks", native_checks, [
            ("native_cuts", "native_cuts"),
            ("rectangle", "rectangle"),
            ("native_relation_polynomials", "native_relation_polynomials"),
            ("ladders", "ladder"),
            ("periodic_quantifiers", "periodic_quantifiers"),
            ("private_drops", "private_drop"),
            ("hankel", "hankel_identity"),
            ("countermodels", "countermodels"),
            ("pd_and_tolls", "pd_and_tolls"),
            ("controls", "controls"),
        ]),
        ("circuit_checks", circuit_checks, [
            ("first_returns", "first_returns"),
            ("small_circuits", "small_circuits"),
            ("balanced_relations", "balanced_relations"),
            ("deep_native_pairs", "deep_native_pairs"),
            ("controls", "controls"),
            ("width_checks", "width_checks"),
            ("width_four", "width_four_rectangles"),
            ("minimal_core", "minimal_core"),
            ("construction", "general_construction_checks"),
        ]),
    ]
    for suite, module, legs in suites:
        expected = json.loads((HERE / "assets" / (suite + ".json")).read_text())
        actual = {}
        checker.check(suite + ": complete witness schema", set(expected) == {key for key, _ in legs})
        for key, function in legs:
            try:
                # Every helper's require() uses an explicit exception, so -O
                # cannot remove any of its mathematical checks.
                actual[key] = canonical(getattr(module, function)())
                checker.check(suite + ": " + key, actual[key] == expected.get(key),
                              "reconstructed exact data differs from its retained witness")
            except Exception as exc:
                checker.check(suite + ": " + key, False, f"{type(exc).__name__}: {exc}")
        reports[suite] = actual
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "reconstructed.json").write_text(json.dumps(reports, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
