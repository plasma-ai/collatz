"""Reconstruct folded-contact images and coefficient-paid finite minima.

Run from the repository root with uv run --no-sync python <this file>.
The full run takes several minutes, uses one FLINT thread and exact rational
arithmetic, and regenerates every calculation before checking its outputs.
It checks 2565 sparse Cramer columns, 1190 two-point type-II forms, 168 mixed
type-I forms, five one-dimensional automatic systems, ten complete two-free
systems, 48 scalar images, 36 scalar minima and ten metric comparisons.
The 56 selected forms and their complete lifts are retained as exact inputs.
Quick mode checks only the source identities, rational-root counterexample,
three scalar images, and the smallest two-free P2 system; it is not full coverage.
These are author checks. Neither mode proves a cofinal height estimate.
"""

# ruff: noqa: E402
import gzip
import json
from pathlib import Path
import runpy
import sys
from time import monotonic

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
sys.set_int_max_str_digits(0)

from checks import require
import automatic_pade
import check_saved
import folded
import folded_identity
import free_images
import mixed_pade
import repairs
import scalar_folded
import structural_tests
import transport


def load(name):
    return json.loads((HERE / "output" / f"{name}.json").read_text())


def witness(name, row):
    data = json.loads(
        gzip.decompress((HERE / "assets" / f"{name}.json.gz").read_bytes())
    )
    require(
        all(row[k] == value for k, value in data.items()),
        f"complete exact witness {name}",
    )


def script(name):
    runpy.run_path(str(HERE / "util" / f"{name}.py"), run_name="__main__")


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    start = monotonic()
    (HERE / "output").mkdir(exist_ok=True)
    structural_tests.guard_counterexample()
    structural_tests.tm_identities()
    checker.check("source decomposition and guarded rational zero", True)
    if args.quick:
        print(
            "QUICK: omits larger images, all scalar minima, negative grids and metric comparisons"
        )
        for anchor in (12, 20, 40):
            folded_identity.case(anchor, 2, 1)
        free_images.case("p2", 0, 2)
        for form in load("p2_0_2")["forms"]:
            witness(f"p2_0_2_{form['kind']}", form)
        checker.check("three scalar images and complete smallest P2 image", True)
        return checker.finish()

    repairs.rectangular()
    structural_tests.rectangular_formula()
    repairs.two_point()
    mixed_pade.main()
    automatic_pade.main()
    structural_tests.single_orbit()
    script("failed_checks")
    for name, expected in [
        ("rectangular", 2565),
        ("two_point", 1190),
        ("mixed_pade", 168),
        ("automatic_pade", 5),
    ]:
        rows = load(name)
        require(len(rows) == expected, f"{name} complete parameter domain")
        live = [r for r in rows if not r.get("zero_image", False)]
        require(
            all((1 << r["prec"]) < abs(int(r["A"])) + abs(int(r["B"])) for r in live),
            f"{name} exact negative surplus",
        )
    checker.check("specified sparse, uneven and one-direction negative families", True)

    for kind, level, degree in [
        ("p2", 0, 2),
        ("p2", 0, 4),
        ("p2", 0, 8),
        ("tm", 0, 1),
        ("tm", 0, 2),
        ("tm", 0, 3),
        ("tm", 1, 1),
    ]:
        free_images.case(kind, level, degree)
    for length in (2, 3, 4):
        folded.case(length, length)
    checker.check("ten full two-free contact systems and exhaustive minima", True)
    folded_identity.main()
    require(len(load("folded_identity")) == 48, "complete scalar image domain")
    rows = [
        scalar_folded.case(a, m, length)
        for a in (12, 20, 40)
        for m in (2, 4, 8)
        for length in (1, 2, 4, 8)
    ]
    (HERE / "output" / "scalar_folded.json").write_text(json.dumps(rows))
    checker.check("48 saturated scalar images and 36 complete-prefix paid minima", True)

    names = [
        "p2_0_2",
        "p2_0_4",
        "p2_0_8",
        "tm_0_1",
        "tm_0_2",
        "tm_0_3",
        "tm_1_1",
        "folded_2_2",
        "folded_3_3",
        "folded_4_4",
    ]
    for name in names:
        for form in load(name)["forms"]:
            witness(f"{name}_{form['kind']}", form)
    saved = json.loads(
        gzip.decompress((HERE / "assets" / "scalar.json.gz").read_bytes())
    )
    require(len(saved) == len(rows) == 36, "complete scalar witness domain")
    for prior, row in zip(saved, rows):
        require(
            all(row[k] == value for k, value in prior.items()),
            "scalar complete lift witness",
        )
    checker.check(
        "56 retained primitive pairs, full coefficient lifts and both roots", True
    )

    transport.main()
    script("folded_transport")
    check_saved.main()
    script("paid_summary")
    script("bound_checks")
    checker.check(
        "exact descent, same-cutoff comparison and ten whole-norm contractions", True
    )
    require(
        load("summary")["roots"]
        == {
            "forms": 56,
            "positive_rational": 7,
            "positive_integer": 0,
            "positive_local": 7,
        },
        "all retained roots including positive rationals",
    )
    require(
        len(load("checks")["controls"]) == 9,
        "three signed cycles at three block lengths",
    )
    require(
        repairs.Q(9) * (7 - 7) / 4096 == 0 and repairs.Q(9) * (8 - 7) / 4096 != 0,
        "seed-seven actual zero and slope",
    )
    checker.check("signed cycles, multiplier-five coordinate and seed-seven zero", True)
    print(f"Elapsed seconds: {monotonic() - start:.1f}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
