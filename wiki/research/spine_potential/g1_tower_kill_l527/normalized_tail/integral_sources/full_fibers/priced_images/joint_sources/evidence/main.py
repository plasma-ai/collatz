"""Check literal joint sources, exact image projections and repair controls.

Domain: the declared finite cuts and seven retained integer witnesses.
Arithmetic: Python integers, Fraction and python-flint exact matrices.
Run from the repository root with uv run --no-sync python followed by
this repository-relative path. Expected runtime: under one minute and
4 GiB. Default is the complete check; no quick mode or cached output.
The written infinite proofs are not consequences of the finite tables.
"""

from __future__ import annotations

from util import lattice, monomials, projection, specialized, windows, witnesses
from util.checks import CHECKER, ck

from tools import evidence_parser


def main() -> int:
    """Reconstruct every required source and propagate any failed obligation."""
    evidence_parser(__doc__, quick=False).parse_args()
    records = lattice.run()
    expected = {
        (32, 1): 10,
        (32, 2): 0,
        (32, 4): 0,
        (32, 8): 0,
        (64, 1): 18,
        (64, 2): 0,
        (64, 4): 0,
        (64, 8): 0,
        (187, 1): 112,
        (187, 2): 36,
        (187, 4): 0,
        (187, 8): 0,
    }
    relaxed = {
        (32, 2): (42, 15, 52, 0),
        (32, 4): (38, 17, 45, 1),
        (64, 2): (85, 25, 97, 0),
        (64, 4): (76, 21, 88, 0),
        (187, 2): (249, 66, 268, 0),
        (187, 4): (224, 44, 241, 0),
    }
    for rec in records:
        if rec["kind"] == "joint":
            ck(
                rec["source_rank"] == expected[rec["D"], rec["blocks"]],
                "declared common-polynomial rank",
            )
            if (rec["D"], rec["blocks"]) == (187, 2):
                ck(
                    rec["W"] == 286 and rec["excess"] == 0,
                    "two-component common-polynomial survivor has the full image",
                )
                ck(
                    (1 << 286) > (1 << 141) * int(rec["price"]),
                    "two-component common-polynomial survivor saves more than 141 bits",
                )
        elif rec["kind"] == "relaxed_joint":
            ck(
                tuple(rec[key] for key in ("L", "source_rank", "W", "excess"))
                == relaxed[rec["D"], rec["blocks"]],
                "declared relaxed-contact rank, order and excess",
            )
        elif rec["kind"] == "product_repair":
            ck(
                rec["W"] == {64: 129, 187: 281}[rec["D"]],
                "independent minima product precision",
            )
            price = int(rec["price"])
            ck(
                (1 << rec["W"]) > 4 * price
                if rec["D"] == 64
                else (1 << rec["W"]) < price,
                "mixed product outcome is retained",
            )
    control = windows.run()
    ck(
        sum(x["cylinders"] for x in control["cylinders"]) == 1249,
        "exact peak-cylinder test domain",
    )
    ck(
        control["rational_ceilings"]["stabilised_integer_formula_cases"] == 468,
        "stabilized integer-price test domain",
    )
    witnesses.run(records)
    projected = projection.run(records)
    gaussian = {
        ("paired", 16): (7, 346),
        ("odd_quadratic", 16): (7, 367),
        ("thue", 16): (7, 264),
        ("paired", 32): (7, 1085),
        ("odd_quadratic", 32): (7, 1085),
        ("thue", 32): (189, 827),
        ("paired", 64): (64141, 3682),
        ("odd_quadratic", 64): (4682293, 3737),
        ("thue", 64): (33, 2843),
    }
    for rec in projected:
        if rec["kind"] == "signed_component_projection":
            ck(
                rec["excess"] == 0
                and rec["W"] == rec["actual_W"] == {64: 126, 187: 281}[rec["D"]],
                "projected image is the full stated congruence lattice",
            )
            points = {
                64: (8128313000973510525, 7685752373179404608),
                187: (
                    388634407411291584847303226421836294201051,
                    7831442748615676201570877235676272904320192,
                ),
            }
            ck(
                tuple(map(int, rec["point"])) == points[rec["D"]],
                "declared projected positive witness",
            )
            ck(
                int(rec["signed_triple"][1]) * int(rec["signed_triple"][2]) < 0,
                "component numerators have opposite signs",
            )
            ck(
                (1 << rec["W"])
                > (1 << {64: 62, 187: 138}[rec["D"]]) * int(rec["price"]),
                "declared signed-projection saving",
            )
        elif rec["kind"] == "gaussian_value_content":
            ck(
                (int(rec["common_odd"]), rec["W"]) == gaussian[rec["source"], rec["j"]],
                "declared full Gaussian content and actual precision",
            )
    monomials.run()
    operator = specialized.run()
    ck(
        operator["theta_rank"] == 120 and operator["total_rank"] == 285,
        "specialized operator ranks with theta exceptions",
    )
    print(
        "Checked joint source lifts, priced witnesses, monomial images and exact controls."
    )
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
