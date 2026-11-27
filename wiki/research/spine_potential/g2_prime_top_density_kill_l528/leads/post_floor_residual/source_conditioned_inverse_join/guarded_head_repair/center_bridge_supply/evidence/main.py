"""Check guarded center bridges, repaired heads and exact height obstructions.

Run from the repository root with uv run --no-sync python -O and this path.
Both default and --quick run the full deterministic check. Requires Python
and the repository tools package; no network, compiler or downloaded data.
Expected runtime: under one minute; memory below 1 GiB. Exact integers and
Fractions are used. Universal families use their written algebraic proofs;
the enumerations certify only the named finite sources and finite graphs.
No finite cap is treated as an all-source or all-time absence theorem.
"""

from contextlib import redirect_stdout
from io import StringIO
import json
import runpy

from tools import Checker, evidence_parser
from util.center_math import audit


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    checker.check("four literal bridge witnesses and the identical-tail case",
                  len(audit()) == 4)
    checks = (
        ("algebra_checks", "conditional cylinders, negative-seventeen family and map controls"),
        ("complete_sources", "complete source pools and all-tail atlas exclusions"),
        ("composition_checks", "all 81 guarded edges of four deep-source lifts"),
        ("walk_checks", "normal forms, first crossings and unbounded intermediate peaks"),
        ("prepared_pair", "closed paired orbits, with the late meeting at parameter 27"),
        ("illegal_edge_repair", "gain-four repair, full conductors and losing suffixes"),
        ("rational_anchors", "complete dyadic ancestry and paired rational cancellation"),
        ("height_search", "sharp peak 125252, unseeded heads and both controls"),
        ("excess_odd_macro", "seven-extra-odd head, both unit cells and relocation scope"),
        ("unequal_tail_lifts", "228 full-guard lifts, the first-reset failure and its later repair"),
        ("completion_scope", "shifted identities, unit qualifications and a nonpaying inverse ray"),
    )
    for module, description in checks:
        output = StringIO()
        with redirect_stdout(output):
            result = runpy.run_module("util." + module, run_name="__main__")
        payload = output.getvalue().strip()
        records = []
        decoder = json.JSONDecoder()
        while payload:
            record, end = decoder.raw_decode(payload)
            records.append(record)
            payload = payload[end:].strip()
        if module == "prepared_pair":
            row = next(r for r in result["rows"] if r["j"] == 27)
            checker.check(description,
                          row["original_S"] == 88 and row["first_meeting_t"] == 439)
        else:
            # Helper checks raise on failed obligations even under -O.
            # The aggregate also checks that each declared domain was run.
            domains = {
                "algebra_checks": lambda r: len(r) == 1 and r[0]["conditional_words"] == 254,
                "complete_sources": lambda r: len(r) == 8
                    and [x["m"] for x in r[6]["gains"]] == [703, 937, 1055, 1249, 1406],
                "composition_checks": lambda r: len(r) == 1 and len(r[0]["unit_family"]) == 4,
                "walk_checks": lambda r: len(r) == 1 and len(r[0]["normal_form"]) == 4
                    and len(r[0]["unbounded_peaks"]) == 7,
                "illegal_edge_repair": lambda r: len(r) == 1
                    and len(r[0]["whole_cylinders"]) == 30 and len(r[0]["repaired"]) == 7,
                "rational_anchors": lambda r: len(r) == 1 and len(r[0]["ancestry"]) == 4
                    and r[0]["paired_replay"]["final_excess_odd_count"] == 43,
                "height_search": lambda r: len(r) == 7
                    and r[0]["sharp_peak_1567"][0]["states"] == 373
                    and r[0]["sharp_peak_1567"][1]["m"] == 1055,
                "excess_odd_macro": lambda r: len(r) == 1
                    and r[0]["unit_cells_mod6561"] == [2050, 4237]
                    and len(r[0]["tests"]) == 12,
                "unequal_tail_lifts": lambda r: len(r) == 1
                    and r[0]["lift_tests"] == 228
                    and r[0]["delayed_repair"]["gain"] == "32/27"
                    and r[0]["first_exit_failure"]["equal_anchor_words"]
                    == ["000000001", "010000001"],
                "completion_scope": lambda r: len(r) == 1
                    and r[0]["small_window_gain"]["P"] == 49
                    and r[0]["inverse_ray"]["odd_count"] == 128,
            }
            checker.check(description, domains[module](records))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
