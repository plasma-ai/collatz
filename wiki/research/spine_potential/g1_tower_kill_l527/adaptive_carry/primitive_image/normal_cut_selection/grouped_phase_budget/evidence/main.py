"""Reconstruct the complete-prefix grouping and source-aware controls.

Integer and rational arithmetic decides every obligation; logarithms are display
only. Full mode reconstructs the 14 slow-growth/nonlocal paid operators, the
11 prefixed groups, four raw/optimal comparisons, 224 tracking cases, and
128 primitive approximation forms. Quick mode checks algebra, compressed
clock groups, one exact tracking witness and one normal-gap certificate only.
No finite domain establishes the uniform grouped coefficient estimate.
"""

# ruff: noqa: E402
from pathlib import Path
from fractions import Fraction
import json
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from local_checks import CHECKS
import selector_test as S
import algebra_checks
import group_occurrence
import gap_certificate
import grouping_test
import phase_order
import critical_groups
import nonlocal_groups
import tracking
import diagnostic_controls as controls
import repairs
import scalar_pade


def read(name):
    return json.loads((HERE / "output" / name).read_text())


def ratio(value):
    return Fraction(*(int(x, 16) for x in value))


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    algebra_checks.controls()
    algebra_checks.endpoint_bank()
    groups = group_occurrence.test_groups()
    counterword = group_occurrence.controls()
    checker.check("five compressed complete-group controls", len(groups) == 5)
    checker.check("three Q=1 counterword failures", len(counterword) == 3)
    (HERE / "output" / "group_occurrence.json").write_text(
        json.dumps(dict(groups=groups, counterword=counterword), indent=2) + "\n"
    )
    phase_order.run_all()
    controls.window_test()
    witness = tracking.run("tm", (24,))[0]
    checker.check(
        "even-slope tracking witness loses exactly two bits",
        (witness["a"], witness["b"], witness["H"], witness["tracking"])
        == ("-625644", "-786092", 28, 26),
    )
    if args.quick:
        row = gap_certificate.test([], 4, 8)
        checker.check("small rational gap endpoints", (row["normal_left"], row["normal_right"]) == (8, 64))
        print("QUICK: large operator, tracking and approximation domains omitted")
    else:
        print("Reconstructing rational gaps and full-prefix periodic repairs", flush=True)
        gap_certificate.run_all()
        grouping_test.plateau_certificates()
        checker.check("36 paid periodic forms", len(read("plateau_certificates.json")) == 36)
        print("Reconstructing raw directions and complete paired optima", flush=True)
        S.run("tm", (12, 20, 40), (12, 20))
        S.run("burst", (4, 8, 16), (4, 8))
        for kind, count in (("tm", 2), ("burst", 2)):
            rows = [r for r in read(kind + "_selector.json")["rows"] if "full_lift" in r]
            checker.check(kind + " full-lift coverage", len(rows) == count)
            for row in rows:
                lift = row["full_lift"]
                # Only exact rational comparisons certify the sign of gain.
                h = ratio(lift["h1_hex"])
                checker.check(kind + " raw exact gain below one", h > 2 ** row["full_precision"])
                word, _ = S.word_data(kind)
                norm = S.DB.setup(word, row["normal_below"])
                checker.check(kind + " complete paired gain above one", norm["pair_gain"] > 1)

        prefix = grouping_test.PB.orbit_prefix(63728127, 128)
        grouping_test.groups("actual128", prefix, "ramp", 1, (2, 3, 5, 8, 12, 20))
        grouping_test.groups("actual128", prefix, "burst", 1, (2, 3, 5, 8, 12))
        ramp = read("actual128_ramp_groups.json")
        checker.check("old prefix charge cannot be dropped", ratio(ramp[0]["exact_C"]) > 1)
        checker.check("longer complete ramp group contracts", ratio(ramp[-1]["exact_coupled"]) < 1)
        print("Reconstructing ten slowly growing multiplier groups", flush=True)
        critical_groups.run("onebit", "none")
        critical_groups.run("onebit", "actual128")
        print("Reconstructing four nonlocal normal-gap operators", flush=True)
        nonlocal_groups.run_all()
        charged = []
        for filename in ("onebit_none_critical.json", "onebit_actual128_critical.json", "nonlocal_groups.json"):
            rows = read(filename)
            checker.check(filename + " exact domain", len(rows) == (4 if filename == "nonlocal_groups.json" else 5))
            for row in rows:
                phase = row["phase_mass"]
                bits = (phase + 31) // 32
                actual, upper = ratio(row["exact_C"]), ratio(row["exact_coupled"])
                checker.check(
                    f"paid phase comparison {row['oldN']}->{row['newN']}",
                    actual <= upper <= Fraction(1, 2**bits),
                )
                charged.append(dict(oldN=row["oldN"], newN=row["newN"], phase_mass=phase, bits=bits))
        (HERE / "output" / "charged_summary.json").write_text(json.dumps(charged, indent=2) + "\n")
        print("Reconstructing tracking and explicit approximation repairs", flush=True)
        tracking.run_all()
        checker.check("224 normal-cut tracking cases", len(read("tracking.json")) == 224)
        controls.run_all()
        repairs.run_all()
        scalar_pade.run_all()
        checker.check("48 explicit two-track forms", len(read("repairs.json")["pade"]) == 48)
        checker.check("80 scalar forms", len(read("scalar_pade.json")) == 80)
        # This leg computes source bits directly, independently of the series
        # evaluations used to construct the forms, and verifies full gcd and v2.
        import check_forms  # noqa: F401
    import bootstrap
    checker.check("all local exact obligations", CHECKS.finish() == 0)
    checker.check("all inherited full-image obligations", bootstrap.CHECKS.finish() == 0)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
