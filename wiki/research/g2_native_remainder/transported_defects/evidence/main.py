"""Exact controls for transported native defects and original prices.

From the repository root:
uv run --no-sync python wiki/research/g2_native_remainder/transported_defects/evidence/main.py

Integer/Fraction arithmetic only. Default and --quick have the same coverage:
three complete retained return graphs; direct r=28/448 banks; two block
dictionaries; specified one-symbol recodings; all dyadic recoding scales
A/128^d < 17/32 for 1 <= d <= 5 using necessary period filters and exact
state consistency; original carry, cancellation, forcing and inverse-price
controls. No infinite supplier, sign theorem for K, arbitrary-H2 extraction,
or denominator-grid conclusion beyond d=5 is checked. Inputs are explicit
constants in util/, reconstructed on each run. The native_returns/evidence
helpers are read from their repository paths. Expected runtime: under one
minute, under 4 GiB. Disposable detail is written to ignored output/.
"""

import json
from pathlib import Path

from util import (
    obligations,
    periodic_scales,
    recodings,
    scale_constraints,
    structure,
    windows,
)
from util.obligations import require

from tools import Checker, evidence_parser


def finite_windows():
    graphs = windows.graph_tests()
    require(
        [row["windows"] for row in graphs] == [1001, 2298, 52724],
        "all raw defect triples",
    )
    return dict(
        graphs=graphs,
        direct=windows.direct_tests(),
        inverse=windows.inverse_tests(),
        arithmetic=windows.compression_tests(),
        added_languages=windows.additional_languages(),
    )


def recoding_checks():
    result = recodings.run()
    require(
        [row["accepted_count"] for row in result["searches"]] == [4, 0],
        "complete stated one-symbol search",
    )
    specified = []
    for d in range(1, 9):
        A = 76 * pow(128, d, 115) % 115
        row = scale_constraints.solve(d, A)
        if d == 1:
            require(row["status"] == "feasible", "known 17/32 recoding")
        else:
            require(
                row["status"].startswith("infeasible"),
                "specified shrinking family fails",
            )
            pairs = [
                (e, f)
                for e in scale_constraints.DEPOSITS
                for f in scale_constraints.DEPOSITS
                if (128**d * (243 * e + 128 * f) - A * 59204) % 42665 == 0
            ]
            require(not pairs, "period-two obstruction for specified family")
        specified.append(row)
    grid = periodic_scales.run()
    require(
        [len(row["candidates"]) for row in grid["rows"]] == [0, 0, 0, 10, 1577],
        "complete period-filtered grids through d=5",
    )
    for row in grid["rows"]:
        require(
            all(
                item["status"] == "infeasible by exact arc consistency"
                for item in row["results"]
            ),
            "no capped case reported as exclusion",
        )
    return dict(one_symbol=result, specified_family=specified, complete_grid=grid)


def structural_checks():
    coupled = structure.coupled_cancellation()
    result = dict(
        periodic_evasion=structure.periodic_evasion(),
        bounded_run_prices=structure.bounded_run_prices(),
        bridge_logs={
            str(x): structure.inverse_bridge_log(x, 10)
            for x in [72, 108, 1535, 693, 808]
        },
        source_short_bridges=structure.source_short_bridges(),
        forcing_price=structure.forcing_price(),
        deep_formal_word=structure.deep_formal_word(),
        coupled_cancellation=coupled,
        switched_carry_price=structure.switched_carry_price(coupled),
        rational_lag=structure.rational_lag_control(),
    )
    require(
        result["periodic_evasion"]["order"] == 7617324, "finite-period evasion exponent"
    )
    require(
        [row["complete_bank_states"] for row in result["bounded_run_prices"]]
        == [34, 93, 94, 653],
        "complete small ancestor banks",
    )
    require(
        result["deep_formal_word"]["native_prefix_length"] == 945,
        "single finite lift of the formal depth control",
    )
    require(
        all(
            row["first_failed_block"] == 2
            for row in result["deep_formal_word"]["coupled_source_first_test"]
        ),
        "formal bad tape leaves both coupled source languages in block two",
    )
    return result


def main():
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    data = {}
    for name, run in [
        ("raw windows, exact transports and arithmetic prices", finite_windows),
        ("literal recodings and complete specified scale grids", recoding_checks),
        ("original carry, cancellation, forcing and delayed prices", structural_checks),
    ]:
        try:
            data[name] = run()
        except Exception as error:
            checks.check(name, False, f"{type(error).__name__}: {error}")
        else:
            checks.check(name, True)
    checks.check("all internal exact obligations", obligations.checks.passed)
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    (output / "details.json").write_text(json.dumps(data, indent=2, default=str) + "\n")
    return checks.finish()


if __name__ == "__main__":
    raise SystemExit(main())
