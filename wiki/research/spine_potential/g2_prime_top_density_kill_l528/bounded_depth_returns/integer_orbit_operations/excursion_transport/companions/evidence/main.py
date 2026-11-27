"""Exact finite evidence for algebraic companions and pole-gap windows.

Run from the repository root with uv run --no-sync python, optionally -O.
Uses Python integer/Fraction arithmetic and the installed SymPy package.
Checks finite literal words, exact resultant bounds, branch identities,
the complete finite reset arrangement, and separately scoped formal controls.
Universal conclusions use the written proofs. Expected runtime: about one
minute; memory below 2 GiB. Only ignored output/ receives generated reports.
"""

import contextlib
import io
import json
import runpy
from pathlib import Path

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    output = BASE / "output"
    output.mkdir(exist_ok=True)
    for name in ("asynchronous_companions", "positive_gap_transport"):
        captured = io.StringIO()
        try:
            with contextlib.redirect_stdout(captured):
                runpy.run_path(str(BASE / "util" / (name + ".py")), run_name="__main__")
            checker.check(name + " exact finite obligations", True)
        except Exception as error:
            checker.check(name + " exact finite obligations", False,
                          f"{type(error).__name__}: {error}")
            return checker.finish()
        finally:
            (output / (name + ".txt")).write_text(captured.getvalue())
    algebraic = json.loads((output / "asynchronous_companions.json").read_text())
    gap = json.loads((output / "positive_gap_transport.json").read_text())
    b = algebraic["literal_asynchronous_B"]
    checker.check("complete asynchronous ordinary fixture domain",
                  (b["histories"], b["edges"], b["unequal_clock_edges"]) == (256, 2048, 1024))
    resultant = algebraic["resultant_and_original_integer_tests"]
    checker.check("first-even resultant and all declared height cases",
                  resultant["first_even_resultant"] == "-4*X"
                  and resultant["positive_root_fixtures"] == 256
                  and resultant["edge_height_checks"] == 108
                  and resultant["nonzero_resultants"] == 107)
    checker.check("all declared ordinary branch identities",
                  gap["actual_identities"]["ordinary_branch_pairs"] == 4096)
    anchor = gap["shadow_and_reset"]["reset"]
    checker.check("ordinary input anchor is pd in its complete future",
                  anchor["complete_input_D"] == 6
                  and anchor["input_depth"] == 2
                  and anchor["original_output_clock"] == 23)
    phase = gap["positive_phases"]
    checker.check("positive phase checked beyond the bounded-slope coincidence cases",
                  phase["initial_states"] == 375
                  and phase["longest_positive_phase"] <= phase["bound"]["A"])
    fit = gap["optimal_one_point_reset"]
    full = fit["full_scaled_strip_optimum"]
    checker.check("complete original-pair reset optimum and future closure",
                  fit["rows_before_repeat"] == 232 and fit["period_start"] == 230
                  and fit["period_length"] == 2 and fit["H_output"] == 536
                  and full["candidate_slopes_tested"] == 18257
                  and full["ratio"] == "8138961802523/266553"
                  and full["slope"] == "7660047/145488049"
                  and full["B"] == 958 and full["sufficient_window_N"] == 3451
                  and full["window_is_paid"])
    control = gap["normalized_reset_control"]
    checker.check("formal control has separate finite ordinary lifts",
                  control["stages"] == [68, 69, 70]
                  and control["literal_steps_per_source"] == 18216
                  and control["original_smaller_output"])
    checker.check("all retained finite charge fixtures and threshold control",
                  [row["r"] for row in gap["terminal_charge"]["families"]] == [2, 4, 8, 16, 32, 64]
                  and gap["terminal_charge"]["threshold_control"]["delta"] == "7/6")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
