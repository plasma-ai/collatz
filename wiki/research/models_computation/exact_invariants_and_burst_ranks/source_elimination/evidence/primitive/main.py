"""Exact finite evidence for L5261-L5263: cut obstructions and primitive heads.

From the repository root, after this package is retained at its evidence home:
  uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/primitive/main.py

Full deterministic check, with Python integer and Fraction arithmetic and the
shared tools.Checker. Inputs resolve from assets/cases.json beside this file.
Checks include exhaustive rational words through depth eight; cut calibration
and six fixed-source depth-20 windows; H-based all-clock decisions after each
finite orbit is resolved; bounded negative-cycle screens; the complete negative
fractional h-cut interval reduction; 96 paired-packet family cases and its huge
fixed witness; all 401065 smaller canonical sources of 1203195; exactly three
canonical heads of its clock-four endpoint; and 102 primitive-family parameter
cases plus the fixed witness. Native controls and literal guards are replayed.

The census minimum is over canonical heads, not every representative of their
initial odd fibers. No global source coverage, unbounded-exponent cycle screen,
or independent verification tier is claimed. Infinite assertions require the
written reductions. The complete check normally takes seconds to tens of
seconds and stays within 1 GiB. There is no reduced mode, network dependency,
private path, mutable evidence output, or cached-success premise.
"""

import json
from pathlib import Path
import time

from tools import evidence_parser
from util import (
    balance,
    census,
    cut_checks,
    fractional,
    primitive_family,
    reset_family,
    spectrum,
    structural,
)
from util.common import check, checker


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    cases = json.loads((Path(__file__).parent / "assets/cases.json").read_text())
    started = time.monotonic()

    print(
        "Checking finite cut recurrence, transport, controls and fixed sources",
        flush=True,
    )
    calibration = cut_checks.calibrate()
    structural.transport()
    structural.bounded_spectrum_75()
    native = cut_checks.controls()
    check(len(native) == 4, "all four native control cycles retained")
    for n, expected_descent in zip(
        cases["packet_sources"], cases["first_rank_descent_clocks"], strict=True
    ):
        row = cut_checks.panel(n, 20)
        check(
            row["first_descent"]["clock"] == expected_descent,
            "fixed-source first later odd rank payment",
        )
        check(
            row["first_pay_L"] is None,
            "no prescribed-root payment in the complete depth-20 window",
        )
        check(
            len(row["rows"]) == 21
            and all(r["cut_status"] == "complete" for r in row["rows"]),
            "every finite cut completed, without treating a cap as exclusion",
        )

    print(
        "Checking resolved-orbit all-clock exclusions and bounded root screens",
        flush=True,
    )
    inputs = [75] + cases["packet_sources"] + [calibration["n"]]
    balances = {n: balance.minus_one(n) for n in inputs}
    for expected in cases["minus_one_exclusions"]:
        row = balances[expected["n"]]
        check(row["H"] == expected["H"], "fixed exclusion source H value")
        check(
            [r["imbalance"] for r in row["rows"]] == expected["imbalances"],
            "entire paying odd minus-one window has its exact imbalance",
        )
        check(
            not any(r["all_clock_reset"] for r in row["rows"]),
            "all-clock odd minus-one canonical companions excluded",
        )
    for n, expected in zip(
        cases["packet_sources"], cases["minus_one_first_clocks"], strict=True
    ):
        hits = [
            r["first_cut"]["n_clock"]
            for r in balances[n]["rows"]
            if r["all_clock_reset"]
        ]
        check(
            (min(hits) if hits else None) == expected,
            "exact first cut in the resolved all-clock odd window",
        )
    screen75 = spectrum.one(75, 6)
    check(
        any(row["any_pay"] for row in screen75["hits"]),
        "broader negative-cycle grammar pays despite the minus-one exclusion",
    )
    screen = spectrum.one(1203195, 12)
    expected_roots = {
        (-7, 7): 1203196,
        (-17, 8): 2569720,
        (-41, 9): 5781872,
        (-41, 10): 23127512,
        (-68, 10): 16243184,
    }
    actual = {(r["root"], r["s"]): r["best"]["rank"] for r in screen["hits"]}
    check(
        actual == expected_roots,
        "complete three-cycle screen at exponents zero through twelve",
    )
    check(
        not any(r["any_pay"] for r in screen["hits"]),
        "all screened cycle tails fail original rank payment",
    )
    check(
        screen["R3_relay_checks"] == [],
        "no minus-three relay input at the stated exponent window",
    )
    for n, upper, minimum, required in ((75, 1, 0, -1), (1203195, 391, -13, -28)):
        row = fractional.negative(n)
        check(
            (row["upper"], row["minH"], row["largest_required_H"])
            == (upper, minimum, required),
            "complete finite interval for all negative fractional h-cut exponents",
        )
        check(
            not row["all_negative_fractional_cuts"],
            "negative fractional h-cuts excluded at every clock and odd excess",
        )
    positive = fractional.witness(1203195, 3, 1175, 13255, 1)
    check(
        positive["numerator"] > 0 and positive["first_n_clock"] == 183,
        "positive fractional h-cut exists only after termination in the retained example",
    )

    print("Checking paired-packet reset family and unchanged long witness", flush=True)
    count = 0
    for ell in range(2, 8):
        for r in range(1, 9):
            for representative in range(2):
                n, c, w = reset_family.source(ell, r, representative)
                reset_family.one(ell, r, n, c, w)
                count += 1
    check(count == 96, "complete paired-packet parameter grid")
    n, ell, r = cases["huge_source"], 3, 67
    c = (n + 5) // 2 ** (3 * ell + 1)
    w = (9**ell * c + 1) // 2 ** (3 * r + 2)
    huge = reset_family.one(ell, r, n, c, w)
    check(
        w == 11 and not huge["prior_rank_payments"],
        "unchanged huge source pays by merger before forward descent",
    )
    check(
        (huge["n_clock"], huge["p_clock"]) == (221, 219),
        "huge witness exact two-clock cost",
    )

    print(
        "Checking complete smaller canonical-source census and primitive heads",
        flush=True,
    )
    full = census.window(cases["primitive_original"])
    check(
        (full["tested"], full["resolved_states"], full["maximum_trail"])
        == (401065, 1683648, 183),
        "complete canonical-source census domain and resolved state count",
    )
    check(
        full["uncovered"] == [0, 1, 2, 3],
        "all-clock exclusions at the first four original targets",
    )
    first = full["rows"][0]
    check(
        (first["n_clock"], first["p"], first["p_clock"], first["meeting"])
        == (4, 900511, 86, 2030393),
        "pinned early primitive witness",
    )
    heads = census.all_heads(cases["primitive_original"], cases["primitive_target"])
    check(
        (heads["tested"], heads["resolved_states"]) == (401065, 1683628),
        "complete fixed-target canonical-head domain",
    )
    check(
        heads["heads"] == cases["canonical_heads"],
        "exactly the three retained canonical heads, words and costs",
    )
    best_time = min(heads["heads"], key=lambda r: (r["clock"], r["odd"], r["p"]))
    best_odd = min(heads["heads"], key=lambda r: (r["odd"], r["clock"], r["p"]))
    check(
        best_time["p"] == best_odd["p"] == 974751,
        "minimum clock and odd count over canonical heads only",
    )
    check(
        (best_time["clock"], best_time["odd"], best_time["quotient_steps"])
        == (56, 36, 12),
        "short canonical witness exact costs",
    )
    structural.primitive_words(cases)

    print("Checking uniform primitive guard family", flush=True)
    pf = primitive_family
    check(
        len(pf.W) == 56 and pf.W.count("O") == 36, "primitive word length and odd count"
    )
    check(pf.W == best_time["word"], "family word is the census witness word")
    check(8 * pf.DEN - 9 * 2**52 == 3940087886109720, "uniform primitive slope margin")
    check(
        9 * pf.NUM - 45 * 2**52 - pf.DEN == 72807030765459000,
        "uniform primitive intercept margin",
    )
    count = 0
    for ell in list(range(1, 33)) + [50, 100]:
        c0 = pf.NUM * pow(2, -(3 * ell + 53), pf.DEN) % pf.DEN
        if c0 % 2 == 0:
            c0 += pf.DEN
        for representative in range(3):
            pf.one(ell, c0 + 2 * pf.DEN * representative)
            count += 1
    check(count == 102, "complete primitive-family parameter grid")
    witness = pf.one(3, 1175)
    check(witness["p"] == 974751, "uniform family retains the unchanged fixed source")
    print(
        f"Completed full finite scope in {time.monotonic() - started:.2f} seconds; no data outputs written."
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
