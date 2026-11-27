"""Run every finite auxiliary check with fresh intermediate products.

All arithmetic checks raise explicitly under Python optimization. LLL only
finds witnesses; no shortest-vector or asymptotic coefficient claim is made.
"""

import json
from pathlib import Path

from util import (
    balanced,
    bank_controls,
    binary_macros,
    block_cost,
    diagonal_sources,
    diagonal_support,
    guard_repairs,
    minor_bound,
    nonlinear,
    nonlinear_sources,
    shift_cost,
    value_ideal,
)
from util.boundary import require


def main():
    output = Path(__file__).resolve().parent.parent / "output" / "auxiliaries"
    output.mkdir(parents=True, exist_ok=True)
    functions = (
        nonlinear,
        balanced,
        guard_repairs,
        nonlinear_sources,
        shift_cost,
        block_cost,
        diagonal_support,
        diagonal_sources,
        value_ideal,
        binary_macros,
        minor_bound,
        bank_controls,
    )
    for module in functions:
        module.main()

    def read(name):
        return json.loads((output / (name + ".json")).read_text())

    require(len(read("balanced")) == 17, "balanced-order sample coverage")
    quotient = read("value_ideal")
    require(len(quotient["actual"]) == 12, "all twelve fixed-source ideals")
    for row in quotient["actual"]:
        u, v = row["alphabet"]
        from util import boundary

        delta = boundary.data(u)[2] - boundary.data(v)[2]
        require(row["evaluation_index_over_bm"] == 1, "full evaluation lattice")
        require(row["g_over_bm"] == delta, "next-guard ideal factor")
    require(
        len(read("nonlinear_sources")) == len(read("diagonal_sources")) == 6,
        "same six unchanged original powers",
    )
    binary = read("binary_macros")
    for source in binary["balanced_first_tests"]:
        require(
            any(row["balanced"] for row in source["tests"]), "nonempty balanced tests"
        )
        require(
            all(row["C_le_8m"] for row in source["tests"] if row["balanced"]),
            "finite binary coefficient threshold",
        )
    banks = read("bank_controls")
    require(
        len(banks["powers"]) == 12
        and len(banks["nonpowers"]) == 6
        and len(banks["periodic"]) == 7,
        "mandatory source coverage",
    )
    return {
        "finite_legs": len(functions),
        "balanced_tests": 16,
        "actual_source_cuts": 12,
        "ordinary_binary_exclusion": "open",
        "coefficient_supplier": "open",
    }
