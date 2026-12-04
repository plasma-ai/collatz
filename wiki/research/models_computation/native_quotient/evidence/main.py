"""Exact evidence for native meeting cells, original-priced payments,
the binary-language power barrier, signed survivor constraints, complete
incoming words, all-donor exit certificates, carry approximation obstructions
and the Haar proof's finite algebra.

Run: uv run --no-sync python -O
wiki/research/models_computation/native_quotient/evidence/main.py

Uses Python integers/Fraction and the repository Checker. Inputs are the retained
calibration words and positive witnesses in assets/, plus the public-tree
control_cycles.json and window.py of recursive_source_guards. Default runs
every finite panel (normally a few minutes, under 1 GiB); --part selects
one documented panel. The proofs of universal statements are on the claim
pages. No finite check excludes any of the three positive block-survivor targets or proves Collatz.
"""
import json
from runpy import run_path

from tools import evidence_parser
from util import calibrations, carry, cells, diagonal, haar, haar_tail, power_barrier, rational
from util import complete_donors, entry_budget, priced_guards, signed_survivors, survivor_targets
from util import analytic_carry, closure_checks, late_power
from util.common import ASSETS, CHECKER, ROOT, need


def payment_checks():
    actual = calibrations.calibrations()
    expected = json.loads((ASSETS / "calibrations.json").read_text())
    need(json.loads(json.dumps(actual)) == expected,
         "both entire retained native words, gates, guards and original clocks")
    # A separate one-step calculation checks the chunked parity evaluator.
    for name, row in actual.items():
        A = 2 * (calibrations.N0 + calibrations.DN * int(row["j"])) // 3 + 2
        length = min(2000, row["clock"])
        n = (pow(3, A, 1 << (length + 4)) - 10) % (1 << (length + 4))
        bits = []
        for _ in range(length):
            bits.append(str(n % 2))
            n = calibrations.T(n)
        need("".join(bits) == row["source_word"][:length],
             f"unchunked native word agrees for {name}")
    panel = calibrations.long_calibration()
    need(all(row["first_formal"] is not None for row in panel["offsets"]),
         "fixed original finite panel absorbs for every offset -40 through 40")
    need(calibrations.controls() == 4, "four full positive control cycles")
    print("payments: two complete words and all clocks; 81 offsets through 100000 source steps")


def cell_checks():
    cells.word_constants()
    panel = cells.finite_compiler()
    retained = json.loads((ASSETS / "positive_witnesses.json").read_text())
    need(cells.explicit_payments() == retained["numerical_payments"],
         "four numerical payment witnesses retain original price and both words")
    need(cells.rejected_price() == retained["ineligible_neighbor"],
         "native smaller head with larger canonical rank is rejected")
    need(cells.controls() == 4, "all control cycle points remain numerical atoms")
    diagonal.run()
    calibrations.deadline_and_formal_counterexamples()
    carry.run()
    need(panel["summary"][0] == dict(k=1, formal_cells=1476, native_atoms=4, eligible_atoms=1),
         "complete length-12 neighbor classification at offset one")
    print("cells: all length-12 source residues and offsets 1..24; exact diagonal and rank counterexamples")


def power_checks():
    calibrations.gebin()
    power_barrier.algebraic_roots()
    actual = power_barrier.unequal_clock_test()
    retained = json.loads((ASSETS / "positive_witnesses.json").read_text())["unequal_clock_power"]
    need(retained in actual["matches"], "retained 31-to-719 unequal-clock counterexample")
    print("binary language: exact maps and integer ceiling conjugacy; power inequalities and unequal-clock witness")


def haar_checks():
    haar.run()
    haar_tail.run()
    print("Haar: normalized updates, conditional holding law, finite controller and ballot lower bound")


def rational_checks():
    rational.run()
    path = ROOT / "wiki/research/models_computation/recursive_source_guards/evidence/util/window.py"
    need(run_path(str(path))["run"]() == 0,
         "existing exact rational return and complete -80..80 certificates")
    print("rational: modulo-35 spurious paths and existing all-time finite-palette certificates")


def survivor_checks():
    signed_survivors.run()
    survivor_targets.run()
    print("survivors: signed native lifts, exact repetition identities, full depth-18 height cells; two additional stopped-map domains")


def incoming_checks():
    priced_guards.run()
    entry_budget.run()
    print("incoming: three original-priced native families; all-phase one-even checks and complete budget-six entry census")


def exit_checks():
    complete_donors.run()
    print("exits: complete lower-rank odd fibers and literal 1--2 closure for five originals, including all 400 rank-below-604 heads")


def closure_tests():
    closure_checks.run()
    print("closure: complete rank-28 re-entry obstruction, corrected uniform coordinates, finite lift-height and carry counterexamples")


def analytic_tests():
    analytic_carry.run()
    print("analytic: exact pole/value identities, three native unit-Hankel families through size 24, positive-moment counterexamples and full controls")


def late_power_tests():
    late_power.run()
    print("late power: exact 180-letter guarded merger, sharp half-guard, seven contrary CRT witnesses, original rank and both head clocks")


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--part", choices=("payments", "cells", "power", "haar", "rational", "survivors", "incoming", "exits", "closure", "analytic", "late_power"))
    args = parser.parse_args()
    panels = {"payments": payment_checks, "cells": cell_checks,
              "power": power_checks, "haar": haar_checks, "rational": rational_checks,
              "survivors": survivor_checks, "incoming": incoming_checks, "exits": exit_checks,
              "closure": closure_tests, "analytic": analytic_tests, "late_power": late_power_tests}
    for name, run in panels.items():
        if args.part is None or args.part == name:
            run()
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
