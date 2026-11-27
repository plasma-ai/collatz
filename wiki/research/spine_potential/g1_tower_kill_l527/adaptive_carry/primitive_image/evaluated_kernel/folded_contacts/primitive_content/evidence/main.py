"""Reconstruct primitive content, full-source paid forms and failed repairs.

The default run checks 17 saturated two-free kernels and 170 directions,
34 retained complete witnesses, 63 one-direction replacement forms, 46
certified successive-minimum pairs, eight divisibility bounds, 57 root-cone
norms, the modular-dividend counterexample, and the signed cycle controls.
All outputs are regenerated. Checks remain active under python -O.
Quick mode checks only the full-kernel 665 counterexample, its ten directions,
two retained witnesses, its root-cone bound, and signed controls.
Neither mode establishes an asymptotic height estimate or L527.
"""

# ruff: noqa: E402
import gzip
import json
import math
from pathlib import Path
import sys
from time import monotonic

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / "util"), str(HERE.parents[1] / "evidence/util")]
sys.set_int_max_str_digits(0)

from checks import require
import candidates
import charge
import divisibility
import minima
import modular_flux
import nonrecurrent
import root_cone
import structure_controls
import summarize
import two_free


def load(name):
    return json.loads((HERE / "output" / f"{name}.json").read_text())


def retained(record, summary, inputs):
    item = next(
        x
        for x in inputs
        if x["family"] == summary["family"]
        and (x["m"], x["N"]) == (record["m"], record["N"])
    )
    for key in ("starts", "depths", "H"):
        require(record[key] == item[key], f"retained exact input {key}")
    for key in ("best_certified", "independent_certified"):
        require(summary[key] == item[key], f"displayed exact gain {key}")
    for name in item["witnesses"]:
        saved = json.loads(gzip.decompress((HERE / "assets" / name).read_bytes()))
        actual = next(d for d in record["directions"] if d["label"] == saved["label"])
        require(
            all(actual[k] == value for k, value in saved.items()),
            f"complete original-source witness {name}",
        )
    require(summary["positive_rational_roots"] == 0, "retain and check all roots")


def one_free_counterexample():
    row = next(x for x in load("strong_modular") if (x["m"], x["N"]) == (2, 6))
    require(row["starts"] == [26, 30, 34], "one-free boundary input")
    require(two_free.away6(int(row["image_content"])) == 5, "one-free content five")
    a, _ = candidates.series(row["depths"], 0, len(row["depths"]) - 1)
    rows = []
    for s, t in zip(row["starts"], row["starts"][1:]):
        contact = [sum(a[k - i] for k in range(s, t)) for i in range(3)]
        primitive, _, _ = candidates.primitive(contact)
        rows.append(primitive)
    cofactors = [
        (-1) ** i
        * int(
            two_free.fmpz_mat([[r[j] for j in range(3) if j != i] for r in rows]).det()
        )
        for i in range(3)
    ]
    common = math.gcd(*cofactors)
    require(two_free.away6(common) % 133 == 0, "lost coefficient content 133")
    b = list(map(int, row["polynomial_lift"]))
    primitive = [x // common for x in cofactors]
    require(primitive == b or primitive == [-x for x in b], "cofactor witness")


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    start = monotonic()
    (HERE / "output").mkdir(exist_ok=True)
    inputs = json.loads((HERE / "assets/inputs.json").read_text())
    controls = structure_controls.controls()
    require(len(controls["cycles"]) == 3, "three signed cycles")
    checker.check("signed resets, multiplier-five coordinate and seed-seven zero", True)
    if args.quick:
        print("QUICK: only the quadratic-depth (m,N)=(2,6) kernel and controls")
        source = next(
            x
            for x in inputs
            if x["family"] == "nonrecurrent" and (x["m"], x["N"]) == (2, 6)
        )
        record = two_free.build(source)
        summary = summarize.check(record, "nonrecurrent")
        retained(record, summary, inputs)
        (HERE / "output/nonrecurrent.json").write_text(json.dumps([record]))
        modular_flux.main()
        root_cone.study(record, "nonrecurrent")
        checker.check(
            "full-kernel counterexample, ten directions and two exact witnesses", True
        )
        return checker.finish()

    candidates.quadratic()
    candidates.modular()
    candidates.strong_modular()
    charge.main()
    structure_controls.structure()
    one_free_counterexample()
    all_forms = [
        r
        for name in ("quadratic", "modular", "strong_modular")
        for r in load(name)
        if "missing_through" not in r
    ]
    require(len(all_forms) == 63, "complete one-direction parameter domain")
    require(
        all(not r["positive_integer_roots"] for r in all_forms),
        "all original roots retained",
    )
    linear = [r for r in all_forms if len(r["coefficients"]) == 2]
    require(len(linear) == 47, "complete linear replacement domain")
    require(
        all(all(candidates.Q(root) < 0 for root in r["original_roots"]) for r in linear),
        "all linear replacement rational roots are negative",
    )
    checker.check(
        "63 fully paid polynomial/modular replacements and one-free divisor loss", True
    )

    two_free.main()
    nonrecurrent.main()
    summarize.main()
    summaries = load("summary")
    require(len(summaries) == 17, "eleven plus six two-free systems")
    require(
        sum(s["checked_directions"] for s in summaries) == 170,
        "complete sampled domain",
    )
    for family in ("two_free", "nonrecurrent"):
        for record in load(family):
            summary = next(
                s
                for s in summaries
                if s["family"] == family
                and (s["m"], s["N"]) == (record["m"], record["N"])
            )
            retained(record, summary, inputs)
    modular_flux.main()
    checker.check(
        "mixed-minor quotient, 170 directions, 34 witnesses and full-kernel divisor loss",
        True,
    )

    minima.main()
    values = load("minima")
    require(len(values) == 46, "ten plus thirty-six minima")
    require(
        max(x["enumeration_bound"] for x in values) <= 2,
        "complete finite enumeration bound",
    )
    for value in values:
        product = (
            candidates.Q(value["lambda1"])
            * candidates.Q(value["lambda2"])
            * candidates.Q(value["area"])
        )
        require(2 <= product <= 4, "exact successive-minimum product")
    checker.check(
        "46 independently enumerated successive minima at the original source", True
    )
    divisibility.main()
    require(len(load("divisibility")) == 8, "eight coefficient-divisibility repairs")
    for value in load("divisibility"):
        require(
            candidates.Q(value["area"]) * candidates.Q(value["lower"]) * 2 ** value["H"]
            < 8,
            "coordinate-divisibility sufficient gain is negative",
        )
    root_cone.main()
    require(len(load("root_cone")) == 17, "all actual paid root-cone norms")
    checker.check("coordinate bound failure and exact area/root-cone obstruction", True)
    print(f"Elapsed seconds: {monotonic() - start:.1f}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
