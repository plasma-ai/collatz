"""Native arc, signed admission and weighted integer-window evidence.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/main.py

Default and --quick have identical coverage, normally under five minutes.
All inputs are local literal witnesses or formulas. Exact mathematical
witnesses use integers or Fraction and explicit exceptions. Additional
floating Fourier first tests are exploratory only. Python -O removes no
checks. Finite checks certify no infinite orbit or asymptotic upper bound.
"""

from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))

import arc_checks
import polynomial_checks
import signed_admission
import signed_charges
import hankel_paid
import cyclic_lattice
import window_prices
import orbit_arithmetic
import kernel_windows


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def arcs_and_transforms():
    rows = arc_checks.run()
    phases = rows["general_arc_phase_tests"]
    require(len(phases) == 6 and all(row["words"] == 254 for row in phases),
            "Incomplete phase or native-word coverage")
    require(rows["finite_native_arc_and_euler_words"] == 510,
            "Incomplete Euler/source congruence coverage")
    failure = rows["dubickas_alphabet_failure"]
    require(failure["m_original"] == 31739
            and failure["native_terminal"] == 57199
            and failure["arc_digits"] == [0, 0, 1, -1],
            "The actual live alphabet counterexample changed")
    require(rows["two_sided_windows"] == {
        "originals": 10, "past_checks": 48, "future_checks": 48},
        "Missing unchanged-original residue windows")
    require(rows["alternating_euler"]["carry_at_80"] == 17778320876685723157443,
            "The unbounded-carry finite witness changed")
    require(rows["few_run_unit_identity"]["native_words"] == 64,
            "Incomplete fixed-endpoint S-unit first test")
    require(rows["thue_morse_mahler"]["coefficients_checked"] == 256,
            "Missing Mahler coefficient replay")
    require(rows["negative_native_control"] == [-7, -10, -5, -7]
            and rows["three_halves_positive_control_steps"] == 256
            and rows["native_five_blocks"] == ["(25x+7)/8", "(25x+9)/8"],
            "A sign or multiplier control was lost")
    return True


def paid_polynomials():
    rows = polynomial_checks.run()
    counts = rows["native_certificate_counts"]
    require([(r["certificates"], r["inconsistent"], r["opposite_evaluations"])
             for r in counts] == [(192, 60, 16), (192, 60, 16), (192, 60, 0)],
            "Incomplete normalized certificate census")
    live_zero = rows["positive_live_source_zero"]
    require(live_zero["A"] == 0 and live_zero["Q"] == -9
            and live_zero["P"] == 1285632 and live_zero["original_v"] == 15872,
            "The coprime live source-zero counterexample was lost")
    bad_sign = rows["first_live_opposite_sign"]
    require(bad_sign["native_original"] == 4029435
            and bad_sign["native_terminal"] == 9189929
            and (bad_sign["Q"], bad_sign["P"]) == (-359, 512),
            "The normalized live sign counterexample was lost")
    fixed = rows["unchanged_source"]
    require(fixed["m"] == 7905387 and fixed["terminal"] == 12835674
            and fixed["word"] == [0, 1, 1, 0, 1, 1, 0, 0, 1, 0]
            and len(fixed["rows"]) == 38
            and sum(r["consistent"] for r in fixed["rows"]) == 33,
            "The fixed original or all its tested horizons changed")
    constructed = rows["delayed_fixed_ratio_first_tests"]
    require([r["consistent"] for r in constructed] == [True, True, True, False],
            "Delayed certificates or the late-one failure changed")
    require([(r["parameters"][0]["qs"][0], r["parameters"][0]["H"])
             for r in constructed[:3]] == [(1, 1), (1, 1), (3, 10)],
            "Rational clearing cost was dropped")
    require(all(a["Q"] > 0 and a["P"] > 0
                for r in constructed[:3] for a in r["parameters"]),
            "A displayed positive delayed evaluation failed")
    # The inconsistent word also has to pay a literal native source.
    word = [0] * 63 + [1]
    v = polynomial_checks.realize(word)
    require(v == 7 * 8**63, "The late-one source payment changed")
    polynomial_checks.native(v, word, 9, 8, 0)
    require([r["prefix_length"] for r in rows["qualitative_lattice_first_tests"]]
            == [2, 3, 6, 7, 10], "The exact lattice-minor first tests changed")
    control = next(r for r in rows["positive_three_halves_control"] if r["N"] == 33)
    require(control["A"] == 0 and control["H"] == 4
            and (control["Q"], control["P"]) == (9, -27)
            and control["height_ratio"] == "536870912/129009091",
            "The positive three-halves source-zero control changed")
    require(rows["negative_cycle"]["A"] == 0,
            "The negative cycle must retain its source cancellation")
    require(all(q**4 > p**3 for p, q in ((9, 8), (2187, 2048), (243, 128)))
            and 2**4 < 3**3 and 8**4 < 25**3,
            "The exact multiplier comparison changed")
    return True


def records(operation):
    """Collect recomputed records, never a cached success report."""
    output = StringIO()
    with redirect_stdout(output):
        operation()
    return [json.loads(line) for line in output.getvalue().splitlines()]


def signed_consumers():
    algebra = records(signed_admission.algebra)[0]
    require(algebra["D_equality_witness"] == [8, 1, 0, 1]
            and len(algebra["algebra"]) == 3, "Missing window or overlap control")
    source_rows = records(signed_admission.source_payment)
    require(source_rows[-1]["source_payment_checks"] == 50
            and [r["admitted_steps"] for r in source_rows[:-1]] == [14, 18, 5, 8, 3, 4],
            "Missing unchanged-positive-original coverage")
    recursion = records(signed_admission.frequency_recursion)[0]
    require(recursion["frequency_recursion_checks"] == 114
            and recursion["L2_to_L3_low_band_maps"] == [57, 50, 43],
            "Missing exact residue or exploratory Fourier recursion test")
    bands = records(signed_charges.band_proliferation)
    require([r["band_centers"] for r in bands] == [9, 81, 729, 6561, 2187, 243, 59049],
            "Incomplete iterated frequency-center coverage")
    lifts = records(signed_charges.lift_recursion)
    require(lifts[-1]["primitive_splitting_checks"] == 10
            and len(lifts) == 55, "Missing two-lift or signed splitting test")
    controls = records(signed_charges.endpoint_controls)[0]
    require(controls["endpoint_control_checks"] == 180,
            "Missing full-period or positive full-binary controls")
    return True


def exact_signed_failures_and_endpoints():
    rows = records(signed_charges.exact_charges)
    bounds = {r["L"]: r["S_interval_numerators"]
              for r in rows if "S_interval_numerators" in r}
    require({L: bounds[L] for L in (11, 12, 15, 16)} == {
        11: [1999999999, 4773849195], 12: [8412140217, 9869352385],
        15: [3825446459, 6707867047], 16: [11024724135, 12779639536]},
        "The exact outward kernel enclosures changed")
    remainder = next(r for r in rows if r.get("L") == 16
                     and "primitive_interval_numerators" in r)
    require(remainder["primitive_interval_numerators"] == [23759780993, 35966383494]
            and remainder["denominator"] == 4000000000,
            "The certified primitive-frequency counterexample changed")
    require(next(r for r in rows if r.get("exact_L") == 12)["positive_sources"]
            == [5545023, 6238151, 7017920, 13256071],
            "The four positive sources must retain literal admission")
    endpoint_rows = records(signed_charges.endpoint_charges)
    require(endpoint_rows[-1]["complete_endpoint_checks"] == 174
            and len([r for r in endpoint_rows if "weighted_discrepancy" in r]) == 15,
            "Incomplete endpoint telescope coverage")
    for s, X, numerator in ((12, 22856931207, 82),
                             (18, 3028765045533759, 288),
                             (18, 17450212996050944, -1149)):
        M, values = signed_admission.residue_set(9, 8, 0, s)
        values.sort()
        actual = (9*signed_charges.count_joint(values, M, X, 9, {0, 8})
                  -2*signed_charges.count_periodic(values, M, X))
        require(actual == numerator, "Exact ordinary discrepancy witness changed")
    return True


def exploratory_signed_first_tests():
    absolute = records(signed_admission.fourier)
    require(len(absolute) == 15 and absolute[-1]["L"] == 16,
            "Incomplete unsigned first test")
    native = records(signed_admission.fejer)
    others = records(signed_admission.other_fejer)
    require(len(native) == 19 and len(others) == 38,
            "Missing native signed first tests through depth 20")
    clusters = records(signed_charges.local_clusters)
    require([(r["maximum_count"], r["positive_origin_count"])
             for r in clusters if r["L"] == 20] == [(8, 2), (10, 0), (8, 1)],
            "The finite translated-window controls changed")
    return True


def hankel_prices_and_arithmetic():
    banks = hankel_paid.run()
    require(banks["normal_index_checks"] == 3534 and len(banks["banks"]) == 108,
            "Incomplete normal-index or prescribed-bank coverage")
    covered = [r for r in banks["certificates"] if r["covered"]]
    require(len(covered) == 244 and sum(r["sign_guard"] for r in covered) == 163,
            "Incomplete polynomial-to-window identity coverage")
    cyclic = cyclic_lattice.run()
    witness = next(r for r in cyclic if r["m"] == 512)
    require(witness["C_bits"] == 1576 and witness["C"]*81**512 > 512**512,
            "The exact cyclic denominator counterexample failed")
    prices = window_prices.run(banks, cyclic)
    require(prices["direct_paid_certificates"] == 244
            and len(prices["weighted_RI"]) == 244
            and len(prices["target_trials"]) == 72,
            "Incomplete weighted or actual-target certificate coverage")
    require(len(prices["cyclic"]) == 3
            and len(prices["cyclic_departures"]) == 3
            and sum(r["refutes_linear_uniform_cost"]
                    for r in prices["cyclic_departures"]) == 1,
            "Missing cheap or changed cyclic target")
    require(prices["departure_checks"] == 570
            and prices["complement_checks"] == 630,
            "Incomplete departure and complementary-factor controls")
    arithmetic = orbit_arithmetic.run()
    require(arithmetic == {"reflection": 600, "anchor_crt": 111,
                           "intervals": 121, "admission_depths": 10,
                           "periodic_comparators": 300},
            "Incomplete ordinary-source arithmetic checks")
    return True


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, operation in (
        ("native arc phases, transfer failures, windows and generating functions", arcs_and_transforms),
        ("source-paid polynomial identities, controls and delayed lifting first tests", paid_polynomials),
        ("signed admission consumers, exact bands, unchanged sources and controls", signed_consumers),
        ("exact kernel counterexamples and complete endpoint amortization", exact_signed_failures_and_endpoints),
        ("exploratory Fourier and translated-window first tests (finite only)", exploratory_signed_first_tests),
        ("normal indices, weighted prices, cyclic targets and paid width controls", hankel_prices_and_arithmetic),
        ("kernel source prices, filtered binary barriers and quantitative relation floors", kernel_windows.run),
    ):
        try:
            checker.check(name, operation())
        except Exception as exc:
            checker.check(name, False, f"{type(exc).__name__}: {exc}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
