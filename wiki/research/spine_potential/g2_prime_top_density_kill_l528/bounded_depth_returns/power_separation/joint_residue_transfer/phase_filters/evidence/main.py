"""Exact finite evidence for phase filters and repeated-word exclusions.

Full coverage: two complete power-parameter covers through a=10^20;
six specified periodic progressions through n=10^18; all required fixed
power, nonpower and literal boundary fixtures; phase-product coefficients,
annular sums and two-place decoding; repetition specialization and its
controls; finite entropy and reciprocal-base counterexample checks.
The universal arguments are on the proof pages. This program does not
verify the published Bugeaud--Laurent theorem, or prove any open separation
or H2 coverage claim. It uses integer and Fraction arithmetic. Saved output
is never read. There is no quick mode because the full covers are essential.
"""

# evidence: full

import contextlib
import io
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import parameter_checks, parameter_cover, phase_checks


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    records = {}

    def leg(name, run):
        stream = io.StringIO()
        try:
            with contextlib.redirect_stdout(stream):
                run()
            rows = [json.loads(line) for line in stream.getvalue().splitlines() if line]
            records[name] = rows
            checker.check(name, bool(rows), f"{len(rows)} fresh result records")
            return rows
        except (Exception, SystemExit) as error:
            checker.check(name, False, f"{type(error).__name__}: {error}")
            return []

    leg("small_full_integer_comparison", parameter_cover.small_test)
    rows = leg("power_parameter_cover", lambda: parameter_cover.power_cover(10**20))
    if rows:
        r = rows[0]
        checker.check("power_cover_complete", not r["failures"] and not r["unresolved"])
        checker.check("power_cover_maximum", r["longest"] == {
            "time": 88, "parameter": 83595597297259039846,
            "word": "32222322232322333333222222"})
        checker.check("power_cover_partition", r["leaves"] == 171143
                      and r["prefix_time_ceiling"] == 69
                      and r["isometry_scale"] == 2)
    rows = leg("reference_power_cover", parameter_checks.legacy)
    if rows:
        r = rows[0]
        checker.check("reference_complete_population", r["parameters_in_D"] == 7500000000000000000
                      and r["group_exit_parameters"] + r["leaf_parameters"] == r["parameters_in_D"]
                      and sum(r["future_time_counts"].values()) == r["parameters_in_D"])
        checker.check("reference_complete_bound", r["all_futures_finite"] and r["all_futures_lt_4a"]
                      and r["max_singleton_future"] == 88
                      and r["max_group_exit_time"] == 62)
        checker.check("reference_maximum_witness", r["max_future_witness"]["a"] == 83595597297259039846
                      and r["max_future_witness"]["terminal_depth"] == 2
                      and r["max_future_witness"]["exit_depth"] == 4)

    fixtures = (((2, 3), 58, 68, 79), ((2, 3), 59, 76, None),
                ((2, 2, 3), 151, 268, 73), ((2, 2, 3), 149, 352, 75),
                ((2, 3, 3), 33, 2512, None), ((2, 3, 3), 37, 2044, None))
    for u, n, c, maximum in fixtures:
        name = f"periodic_cover_{''.join(map(str, u))}_{c}"
        rows = leg(name, lambda u=u, n=n, c=c:
                   parameter_cover.periodic_cover(u, n, c, 10**18))
        if rows:
            r = rows[0]
            checker.check(name + "_complete", not r["failures"] and not r["unresolved"])
            checker.check(name + "_record", r["longest"]["time"] == maximum
                          if maximum is not None else r["leaves"] == 0)

    rows = leg("fixed_roots_and_literal_controls", parameter_checks.fixtures)
    if rows:
        progressions = next(r["periodic_progressions"] for r in rows if "periodic_progressions" in r)
        checker.check("uniform_exit_classes", [r["C"] for r in progressions if r["forced_exit"]]
                      == [76, 2512, 2044])
        checker.check("literal_boundary_guards", [r["guard"] for r in progressions]
                      == [[0, 3, 0, 0, 3], [0, 3, 0, 0, 3], [0, 3, 1, 1, 3],
                          [0, 3, 1, 1, 2], [0, 3, 0, 1, 2], [0, 3, 0, 1, 3]])
    leg("complete_pair_products", parameter_checks.phases)
    leg("annular_and_two_place_decoding", phase_checks.phases)
    rows = leg("repetition_specialization", phase_checks.repetitions)
    if rows:
        checker.check("repetition_test_scope", rows[0]["uniform_height_checks"] == 3906
                      and sum(r["tests"] for r in rows[0]["power_fixtures"]) == 389)
    rows = leg("periodic_past_specialization", phase_checks.periodic)
    if rows:
        checker.check("periodic_exception_cases", rows[0]["case_counts"] == {
            "unequal_valuations": 37, "zero_bank": 9, "independent": 1048})
    rows = leg("power_sensitive_controls", phase_checks.nonpower)
    if rows:
        r = rows[0]["nonpower_near_original"]
        checker.check("nearby_nonpower_counterexample", r["repeats"] == 96200
                      and r["time"] == 288600 and r["valuation"] == 288606
                      and not r["exact_power"])
    rows = leg("repetition_entropy", phase_checks.entropy)
    if rows:
        checker.check("repetition_entropy_census",
                      [(r["remaining"], r["balanced_remaining"])
                       for r in rows[0]["nonrepetitive_entropy_first_test"]]
                      == [(19454, 5766), (53472, 12108)])
    leg("source_hypotheses_and_reciprocal_counterexample", parameter_checks.sources)

    output = Path(__file__).with_name("output")
    output.mkdir(exist_ok=True)
    (output / "results.json").write_text(json.dumps(records, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
