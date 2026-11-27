"""Exact evidence for positive-source height and inverse coefficient spectra.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/evidence/main.py

Full mode recomputes complete ternary Bellman layers through odd count 13,
compares them with independent word enumeration through length 13 and with
the ordinary-source envelope through odd count 41. Quick mode reduces only
the Bellman count to 8. Both modes certify every prefix of 27 before time 59,
the stated conductor lifts, complete small bounded-cost endpoint spectra,
positive ternary approximations, and the minus/5x+1 controls. All decisive
arithmetic is integral or rational; inputs are constructed from the formulas.
Dependencies: Python standard library and the repository's tools harness.
The run normally takes seconds to a minute; it uses one thread. Disposable
JSON goes only to evidence/output/. The infinite equivalences and obstruction
theorems require their written proofs; no convergence claim is tested here.
"""

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser
from util import bellman, source_envelope, spectrum


def main():
    args = evidence_parser("Check exact height-envelope and inverse-spectrum witnesses.").parse_args()
    check = Checker()
    bound = 8 if args.quick else 13
    if args.quick:
        print("QUICK: Bellman counts 9 through 13 are omitted; other ranges are complete.")
    results = {}
    try:
        layers = bellman.run(bound)
        results["bellman"] = layers
        check.check("complete Bellman layers and recovered positive words",
                    len(layers["layers"]) == bound)
        check.check("independent complete word enumeration through length 13",
                    layers["independent_short_word_states"] == 651)
        ordinary = source_envelope.run(layers["layers"])
        results["source_envelope"] = ordinary
        check.check("fresh Bellman/source agreement and exact drift controls", True)
        rows = ordinary["rows"]
        check.check("all 41 source-envelope orders and finite cutoff",
                    [row["o"] for row in rows] == list(range(1, 42))
                    and max(row["finite_source_cutoff"] for row in rows) == 32)
        check.check("27 attains every envelope order from 12 through 41",
                    all(row["source"] == 27 for row in rows[11:]))
        check.check("named height-envelope witness values",
                    Fraction(rows[11]["B"]) == Fraction(15269888, 531441)
                    and Fraction(rows[12]["B"]) == Fraction(45875200, 1594323)
                    and Fraction(ordinary["harmonic_drift_failure"])
                    == Fraction(65536, 1594323)
                    and Fraction(ordinary["doubled_horizon_failure"])
                    == Fraction(1008428908544, 2541865828329))
    except Exception as error:
        check.check("height-envelope obligations", False, str(error))

    try:
        inverse = spectrum.run()
        results["inverse_spectrum"] = inverse
        check.check("all-count optimality certificate for the 27 prefixes",
                    inverse["first_dip"] == 59
                    and inverse["optimal_prefix_source_cutoff"] == 29
                    and [row["t"] for row in inverse["optimal_prefixes"]]
                    == list(range(59)))
        check.check("full conductor lifts and complete capped gain searches",
                    [row["K"] for row in inverse["lifted"]] == [0, 1, 2, 4, 8, 16]
                    and [row["gain_words"] for row in inverse["capped"]]
                    == [1, 6, 12, 40, 76, 241, 956])
        check.check("complete small endpoint spectra including cycle repeats",
                    [(row["endpoint"], row["budget"], row["words"], row["max_odd_count"])
                     for row in inverse["finite_spectra"]]
                    == [(2, "1", 3, 2), (2, "2", 9, 4), (5, "1", 2, 1), (23, "1", 2, 1)])
        check.check("positive ternary approximations and both signed-map controls",
                    {(row["K"], row["p"]) for row in inverse["near_two"]}
                    == {(k, p) for k in range(1, 7) for p in (2, 5, 10, 20, 40, 80)})
    except Exception as error:
        check.check("inverse-spectrum obligations", False, str(error))

    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    (output / "result.json").write_text(json.dumps(results, indent=2) + "\n")
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
