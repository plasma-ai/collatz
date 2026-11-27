"""Finite evidence for the paid periodic-target construction.

Replays retained ordinary roots with the accepted-endpoint convention;
checks cut and periodic identities, normalized products, original power and
nonpower controls, and seven guarded periodic pasts; verifies the formal
height obstruction, six literal growing-run cylinders, and the equal-slope
offset obstruction. These checks do not prove the Subspace Theorem, bound
its ineffective constants, or establish arbitrary-switch or H2 coverage.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    results = {}

    def leg(name, run):
        print(f"Checking {name}", flush=True)
        try:
            result = run()
            results[name] = result
            checker.check(name, bool(result))
            return result
        except (Exception, SystemExit) as error:
            checker.check(name, False, f"{type(error).__name__}: {error}")
            return None

    records = leg("ordinary_records", checks.record_tests)
    if records:
        rows = records["records"]
        checker.check(
            "record_coverage",
            len(rows) == 30
            and records["continuing_cuts"] == 268
            and records["comparisons"] == 424,
        )
        checker.check(
            "exit_block_convention",
            all(not row["census_endpoint_in_D"] for row in rows)
            and rows[0]["source"] == 136674472
            and rows[0]["accepted_time"] == 41
            and rows[0]["census_departure_time"] == 44,
        )
        # Compare the 7/5 threshold with exact integer powers, not log floats.
        checker.check(
            "corrected_record_threshold",
            sum(2 ** (5 * row["accepted_time"]) >= row["source"] ** 7 for row in rows)
            == 10,
        )

    fixtures = leg("power_and_periodic_fixtures", checks.fixture_tests)
    if fixtures:
        checker.check(
            "power_and_nonpower_words",
            len(fixtures) == 11
            and fixtures[0]["word"] == "3232"
            and fixtures[1]["word"] == "2232232"
            and len(fixtures[2]["word"]) == len(fixtures[3]["word"]) == 64,
        )
        checker.check(
            "literal_periodic_boundaries",
            [row["word"] for row in fixtures[4:]] == ["", "", "33", "23", "3", "", ""]
            and [row["periodic_guard"]["slope_t_over_o"] for row in fixtures[4:]]
            == ["7/5", "7/5", "10/7", "10/7", "10/7", "11/8", "11/8"],
        )

    relaxed = leg("formal_height_obstruction", checks.relaxation_test)
    if relaxed:
        checker.check(
            "formal_domain_and_defect",
            relaxed["runs"] == 4096
            and relaxed["windows"] == 49086
            and relaxed["certified_global_defect_lower"] == "649885696/25",
        )

    longs = leg("literal_growing_run_cylinders", checks.literal_longs)
    if longs:
        checker.check(
            "growing_run_scope",
            [row["runs"] for row in longs] == [2, 4, 8, 16, 32, 64]
            and [row["time"] for row in longs] == [10, 34, 124, 472, 1840, 7264]
            and [row["source_bits"] for row in longs] == [14, 38, 128, 476, 1844, 7268],
        )

    strips = leg("equal_slope_and_signed_controls", checks.strip_tests)
    if strips:
        checker.check(
            "offset_enumeration_scope",
            [row["adjacent_pairs"] for row in strips["equal_slope"]] == [1981, 1981]
            and [row["minimum"]["gap"] for row in strips["equal_slope"]] == [36, 300],
        )
        checker.check(
            "signed_and_quinary_controls",
            strips["signed_zero"] == 0 and strips["quinary_endpoint"] == 214550063188,
        )

    checker.check("all_internal_guards", checks.checks.passed)
    output = Path(__file__).with_name("output")
    output.mkdir(exist_ok=True)
    (output / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
