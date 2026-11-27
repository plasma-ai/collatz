"""Reconstruct guarded content, complete blocks and periodic certificates.

Uses exact integer/rational arithmetic and python-flint. Full coverage includes
the finite chain 180 -> 680 -> 996, all 24 prefix tests, 287 clearing strata,
ten content cuts, matching-cut comparisons, and both periodic families.
--quick omits the large transport, content and periodic ranges; it does not
certify their recorded numerical conclusions. No check implies all-H1 gain.
"""

# ruff: noqa: E402
from pathlib import Path
from fractions import Fraction
import json
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import bootstrap as B
import basis_transport
import guarded_transport as G
import periodic
import clearing_scan
import clearing_content
import odd_content
import block_variation
import prefix_blocks
import grouped_repair
import chain


def read(name):
    return json.loads((B.OUT / name).read_text())


def ratio(packed):
    return Fraction(*(int(x, 16) for x in packed))


def main():
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    check.check("congruence shears", G.shear_tests() == 432)
    check.check("all-even-slope image cases", clearing_scan.even_slope_case() == 3120)
    counter = clearing_scan.guarded_counterexample()
    check.check(
        "same integer, different least dyadic clearing",
        [r["delta"] for r in counter["rows"]] == [0, 1],
    )
    check.check(
        "full content in small matrices", odd_content.small_matrix_check() == 5700
    )
    check.check("three-map cycle roots", len(periodic.controls()) == 3)
    check.check(
        "non-telescoping norm counterexamples",
        len(basis_transport.abstract_counterexamples()) == 4,
    )
    periodic_rows = [
        periodic.certificate(kind, k)
        for kind in ("log", "logburst")
        for k in range(2, 4 if args.quick else 8)
    ]
    check.check(
        "both periodic families", len(periodic_rows) == (4 if args.quick else 12)
    )
    (B.OUT / "periodic.json").write_text(
        json.dumps(
            dict(
                certificates=periodic_rows,
                density_counterword=periodic.density(),
                cycles=periodic.controls(),
                tm_repair=periodic.tm_repair_test(),
            ),
            indent=2,
        )
        + "\n"
    )
    if not args.quick:
        print("Reconstructing guarded charts and matching-cut comparisons", flush=True)
        G.run()
        interfaces = read("guarded_transport.json")["interfaces"]
        check.check(
            "character/frontier precision distinctions",
            [
                (
                    r["primitive_character"]["gain_ratio_exponent"],
                    r["root_excluded_frontier"]["gain_ratio_exponent"],
                )
                for r in interfaces
            ]
            == [(17, 37), (20, 26)],
        )
        print("Reconstructing content selectors and all clearing strata", flush=True)
        odd_content.run()
        clearing_scan.run()
        clearing_content.run()
        scan, strata = read("clearing_scan.json"), read("clearing_content.json")
        check.check(
            "complete finite prefix domain",
            (scan["total"], scan["normal"]) == (1536, 1185),
        )
        check.check(
            "clearing cases",
            scan["histogram"] == dict(covered=941, mismatch=182, variable=62),
        )
        check.check(
            "simultaneous content in every retained stratum",
            (strata["cuts"], strata["strata"], strata["max_contact_gap"])
            == (63, 287, 18),
        )
        print("Reconstructing coupled complete-block comparisons", flush=True)
        block_variation.run()
        comparisons = read("block_variation.json")
        check.check("complete block coverage", len(comparisons) == 8)
        for old, new, cexp, bexp, sexp, separated_greater in (
            (144, 172, -6, -4, 9, True),
            (362, 402, -7, -5, 15, True),
            (114, 154, -19, -18, -6, False),
            (184, 226, -25, -23, -15, False),
            (56, 144, -25, -25, 2, True),
        ):
            rec = next(r for r in comparisons if (r["oldN"], r["newN"]) == (old, new))
            sep = ratio(rec["exact_separated"])
            check.check(
                f"{old}->{new}: exact displayed enclosures",
                ratio(rec["exact_C"]) < Fraction(2) ** cexp
                and ratio(rec["exact_coupled"]) < Fraction(2) ** bexp
                and (
                    sep > Fraction(2) ** sexp
                    if separated_greater
                    else sep < Fraction(2) ** sexp
                ),
            )
        print("Reconstructing full-prefix counterexamples and paid repairs", flush=True)
        prefix_blocks.run()
        rows = read("prefix_blocks.json")["cases"]
        check.check("prefix coverage", len(rows) == 24)
        check.check(
            "finite paired-gain increases",
            all(ratio(r["pair_gain_ratio"]) > 1 for r in rows),
        )
        check.check(
            "finite expanding-block counts",
            (
                sum(ratio(r["exact_C"]) > 1 for r in rows),
                sum(ratio(r["exact_coupled"]) > 1 for r in rows),
            )
            == (4, 8),
        )
        for label, e in (("actual128_ramp", 38), ("actual256_ramp", 162)):
            row = next(r for r in rows if r["kind"] == label)
            C = ratio(row["exact_C"])
            check.check(label + " exact expansion", 2**e < C < 2 ** (e + 1))
            check.check(
                label + " paired-gain increase", ratio(row["pair_gain_ratio"]) > 2**19
            )
        grouped_repair.run()
        print("Reconstructing composable chain on one fixed formal word", flush=True)
        chain.run()
        row = read("chain.json")
        check.check(
            "chain endpoints",
            [(r["oldN"], r["newN"]) for r in row["edges"]] == [(180, 680), (680, 996)],
        )
        check.check(
            "paid finite product", ratio(row["paid_product"]) < Fraction(1, 2**95)
        )
    else:
        print("QUICK: large finite domains omitted", flush=True)
    check.check("all retained construction obligations", B.CHECKS.finish() == 0)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
