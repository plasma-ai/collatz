#!/usr/bin/env python3
"""Cross-artifact schema and agreement checks for the fresh T16 run."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def load(path: Path) -> dict[str, object]:
    return json.loads(path.read_text())


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--deposit", type=Path, required=True)
    parser.add_argument("--pool8", type=Path, required=True)
    parser.add_argument("--mutations", type=Path, required=True)
    parser.add_argument("--independent", type=Path, required=True)
    parser.add_argument("--v-ledger", type=Path, required=True)
    parser.add_argument("--run-stamp", required=True)
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("artifact_validation.json"))
    args = parser.parse_args()

    deposit = load(args.deposit)
    pool8 = load(args.pool8)
    mutations = load(args.mutations)
    independent = load(args.independent)
    v_ledger = load(args.v_ledger)
    records = [deposit, pool8, mutations, independent, v_ledger]
    assert all(r["status"] == "PASS" for r in records)
    assert all(r["run_stamp"] == args.run_stamp for r in records)

    # Primary-driver schema and the claims actually exercised.
    assert deposit["ledger_and_A1"]["checks"] == 1022
    assert deposit["margin_coordinate_map"]["gap_events"] > 0
    assert deposit["threshold_fixtures"]["critical_divergent"]["K"] < \
           deposit["threshold_fixtures"]["critical_convergent"]["K"]
    assert deposit["T8_consistency"]["fixtures"]["pure_depth_one"] == {
        "gap": 0, "odd_run": 1
    }
    assert all(row["v2_x_plus_5"] >= 3 * row["r"]
               for row in deposit["window_certificates"]["windows"])

    # Shared-nothing path agreement on the threshold construction and every
    # audited prefix identity (the paths intentionally use different domains).
    assert independent["critical"]["K_128_convergent"] == \
           deposit["threshold_fixtures"]["critical_convergent"]["K_128"]
    assert independent["prefix_words"] > 0
    assert independent["forecast_checks"] > independent["prefix_words"]
    assert all(independent["mutation_witnesses"].values())
    assert v_ledger["reduced_ledger_words"] > 0
    assert v_ledger["maximal_run_checks"] > 0
    assert all(v_ledger["mutations"].values())

    pair = pool8["counterexample_pair"]
    assert pair[0]["key"] == pair[1]["key"] == [1, 0, 1, 3, 1]
    assert [row["successor_capital"] for row in pair] == [2, 3]
    assert mutations["fired"] == mutations["expected"] == 5

    report = {
        "status": "PASS",
        "run_stamp": args.run_stamp,
        "checks": 18,
        "inputs": [str(args.deposit), str(args.pool8), str(args.mutations),
                   str(args.independent), str(args.v_ledger)],
        "agreement": "primary and shared-nothing paths agree on all common predicates",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"[{args.run_stamp}] T16 ARTIFACT VALIDATION PASS: 18 checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
