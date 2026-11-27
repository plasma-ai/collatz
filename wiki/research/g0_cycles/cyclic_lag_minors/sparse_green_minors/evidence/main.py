"""Replay the finite evidence for sparse cyclic minors and mixed residues.

Run from the repository root:
  uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/sparse_green_minors/evidence/main.py

Exact integer/Fraction arithmetic and symbolic identities use the repository's
SymPy and python-flint. Required words and column choices resolve relative to
this file; no scratch file or saved success is an input. Default coverage
includes the earlier declared finite minor families, the three cubic
certificates, their quartic borders, basis repairs, native controls, both
context extensions, complete phase closure and the offset excursion.
Expected runtime: several minutes. --quick omits only the earlier discovery
censuses; it retains every certificate, counterexample and recurrence check.
General statements are justified by the written proofs, not these samples.
"""

import contextlib
import io
import json
import sys
from fractions import Fraction as F
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))

from common import L2171, cycle_of, fixtures, req
from certificates import CASES, reversal_sum_counterexample, test_case
from staircase import borders, canonical_test, controls, rederive, small_sign_test, words
from basis import basis, wrap_tests
from phase_flow import flow_tests
from algebra import (domain_correction, interleaved_matrix, kummer_correction,
                     ordered_minor_search, unequal_minor_search)
from green import algebraic_norm, green_test
from repetitions import nested_test, small_conductor_factors


def cubic_tests():
    expected = {
        "306": (608645248447, 2783138807808, 1327104, F(695766654829, 16133587), 28),
        "modified306": (5144655295, 8707129344, 1417176, F(4353116377, 366439), 236),
        "third306": (2281416871, 6115295232, 46656, F(6115288051, 2005), 20),
    }
    count = 0
    for name, word in words():
        z = test_case(name, word)
        got = tuple(z[key] for key in ("r", "Delta", "full_fixed_divisor", "height_cap", "coefficient_l1_bound"))
        req(got == expected[name], "declared certificate and full cost")
        req(len(word) == 306 and sum(word) == 485, "retained source dimensions")
        lower = {"306": 1438, "modified306": 1487, "third306": 11282}[name]
        req(lower < z["root"] < lower + 1, "declared source minimum interval")
        req(len(set(cycle_of(word)[2])) == 306, "primitive labels")
        rederive(name, word)
        count += 1
    req(count == len(CASES) == 3, "all three declared cubic controls")


def border_tests():
    expected = {
        "306": (533, 0, 533, 8, F(28988480897, 2276543)),
        "modified306": (202, 8, 135, 7, F(4353116377, 366439)),
        "third306": (252, 0, 224, 0, F(22897207, 7153)),
    }
    for name, word in words():
        z = borders(name, word)
        c = z["bordered_counts"]
        got = tuple(c[k] for k in ("tested", "zero", "positive", "subunit"))
        got += (z["best_border"]["certificate"]["cap"],)
        req(got == expected[name], "complete declared quartic border domain")


def basis_tests():
    inputs = json.loads((HERE / "assets/column_choices.json").read_text())
    for name, word in words():
        z = basis(name, word)
        for key, value in inputs[name].items():
            req(z[key] == value, "retained column choice: " + name + " " + key)
        req(z["raw_degree"] == 3 and z["raw_coefficient_l1"] > 0,
            "raw coefficient cost retained")


def corrections():
    domain_correction()
    kummer_correction()
    reversal_sum_counterexample()
    z = small_sign_test()
    req(z is not None and z["word"] == [1, 1, 3] and
        z["rows"] == (0, 1, 3) and z["cols"] == (0, 1, 4) and
        z["polynomial_root"] == F(19, 5), "closed zero of ordered cofactor")


def native_controls():
    canonical_test()
    controls()
    # The full coefficient permutation is reconstructed at all native signs
    # and multipliers, with the field restriction explicit.
    for name, word, mu, c in fixtures():
        if name in ("306", "modified306"):
            continue
        interleaved_matrix(word, mult=mu, forcing=c)


def phase_tests():
    records = flow_tests()
    for name, expected in (("306", (92, 115, 99, 45)),
                           ("modified306", (95, 116, 95, 45))):
        z = records[name]
        got = tuple(z[key] for key in ("negative_carries", "positive_carries",
                                      "zero_carries", "negative_quotients"))
        req(got == expected, "declared phase counts with both seams")


def full_norm_and_repetition_tests():
    ws = dict(words())
    for name, bits in (("306", 15028), ("modified306", 15022)):
        z = algebraic_norm(ws[name])
        req(z["core_bits"] == bits and z["D_bits"] == 476 and not z["subunit"],
            "full norm fails on the declared source")
        z = interleaved_matrix(ws[name])
        req(z["counts"]["nonzero"] == 4365 and
            z["best"]["all"]["norm"] > 37000000,
            "declared alpha-basis lags 1,2,3")
    req(algebraic_norm([1, 3])["norm6_of_algebra_norm"] == F(1, 7),
        "full algebra keeps the missing component")
    z = nested_test(ws["306"])
    req(z["outer_repetitions"] == 258 and z["nested_repetitions"] == 55 and
        not z["excludes"] and z["best_height"] < 65,
        "charged repetition first test")
    z = small_conductor_factors(L2171)
    req(any(t["p"] == 929 and t["subgroup_order"] == 928 and t["walk"] == 74
            for t in z["factors"]), "declared subgroup obstruction")


def earlier_censuses():
    expected = {
        "306": (91944, 10940, 1185, 102388, 6512, 59),
        "modified306": (91929, 10947, 1178, 102600, 6300, 8),
    }
    for name, word in words():
        if name not in expected:
            continue
        count, nonzero, zero, an, az, sub = expected[name]
        z = ordered_minor_search(word)
        req(z["counts"]["all"] == count and z["best"]["all"]["norm"] > 1,
            "equal-clock declared lag census")
        z = unequal_minor_search(word)
        req(z["counts"]["all"] == 419985,
            "unequal-clock full declared grid")
        req((z["best"]["all"]["norm_L"] < 1) == (name == "306"),
            "unequal-clock threshold comparison")
        z = green_test(word)
        req((z["nonzero"], z["zeros"], z["subunit"]) == (nonzero, zero, 0),
            "regular Green masks")
        z = green_test(word, adaptive=True)
        req((z["nonzero"], z["zeros"], z["subunit"]) == (an, az, sub),
            "adaptive Green masks")


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = [
        ("three cubic identities, contexts, height bounds and literal clearings", cubic_tests),
        ("all declared quartic borders with charged cofactors", border_tests),
        ("three paid rank-two column choices and their costs", basis_tests),
        ("domain, full-algebra and ordered-zero counterexamples", corrections),
        ("uniform cubic identity and native multiplier/sign controls", native_controls),
        ("both residue extensions, two-block words and opposing transfers", wrap_tests),
        ("all-phase quotients and exact closed offset excursions", phase_tests),
        ("full norms, coefficient permutation and repetition first tests", full_norm_and_repetition_tests),
    ]
    if args.quick:
        print("QUICK: omits only the earlier equal/unequal/Green discovery censuses.")
    else:
        checks.append(("earlier finite minor-family censuses", earlier_censuses))
    for label, check in checks:
        print("Checking " + label + " ...", flush=True)
        transcript = io.StringIO()
        try:
            with contextlib.redirect_stdout(transcript):
                check()
        except Exception as error:
            checker.check(label, False, str(error))
            print(transcript.getvalue())
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
