"""Replay exact pointwise paths, finite refutations and tree/flag controls.

The general algebraic statements require the prose proofs. This entry point
does not assert an infinite-path exclusion or an optimized general tree price.
"""

from __future__ import annotations

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util.controls import (algebra_controls, fixed_counterexamples,
                           flag_controls, interpolation_controls)
from util.model import IntegerPath, load_path
from util.normalization import normalization_tests
from util.packets import (packet_diagnostics, polynomial_controls,
                          scale_diagnostics, subset_diagnostics)
from util.relations import fixed_relation_controls, relation_tests
from util import cycle_scopes, dual_index, dual_witnesses, tail_controls, tail_stopping
from util import floor_cycles, place_separation, selective_trees, source_calibration, tree_prices
from util import small_source, clock_thresholds, join_prices, history_checks


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    here = Path(__file__).resolve().parent
    results = {}
    if args.quick:
        print("QUICK: legacy pair-packet/source-chain searches omitted; "
              "new tree checks retained, fewer random trees and flags.", flush=True)
    try:
        fixtures = {name: load_path(checker, here / "assets" / f"{name}.json")
                    for name in ("slow_256", "clock_120", "clock_160",
                                 "source_one", "source_113", "scaled_two_edge")}
        print("Replayed all six integer fixtures, pointwise floors and envelopes.", flush=True)
        results["counterexamples"] = fixed_counterexamples(checker, fixtures)
        print("Exact interval, noninterval, arity and real-tail controls checked.", flush=True)
        results["algebra"] = algebra_controls(checker, fixtures, args.quick)
        results["flags"] = flag_controls(checker, fixtures["slow_256"], args.quick)
        results["interpolation"] = interpolation_controls(checker, fixtures)
        results["scales"] = []
        for n in (32, 128, 256):
            p = IntegerPath(checker, 1, fixtures["slow_256"].seq[:n], f"scale_{n}")
            for cap in (2, 4, 8):
                results["scales"].append(scale_diagnostics(checker, p, cap))
        print("Block identities, source joins, native controls and subset flags checked.", flush=True)
        controls = polynomial_controls(checker)
        results["polynomial_controls"] = [row for _, row in controls]
        results["relation_controls"] = fixed_relation_controls(checker, fixtures)
        results["relations"] = relation_tests(checker, fixtures, args.quick)
        print("Exact segment loop, persistent relations and integral quotient controls checked.", flush=True)
        results["normalization"] = normalization_tests(checker, fixtures, controls, args.quick)
        print("Complete projection maps, block prices, wedge denominators and packet taxes checked.", flush=True)
        results["tail_controls"] = tail_controls.run(checker, here, fixtures)
        results["tail_stopping"] = tail_stopping.run(checker)
        results["cycle_scopes"] = cycle_scopes.run(checker)
        print("Tail identities, stopping prices, amplification and cycle scopes checked.", flush=True)
        results["signed_duals"] = dual_index.run(checker, fixtures)
        results["short_dual_rows"] = dual_witnesses.run(checker, here, fixtures)
        print("Complete signed frames, denominator/index prices and retained short rows checked.", flush=True)
        results["place_separation"] = place_separation.run(checker, here, fixtures)
        results["retained_tree_prices"] = tree_prices.replay_saved(checker, here, fixtures)
        results["complete_tree_rules"] = tree_prices.run(checker, here, fixtures)
        results["selective_tree_rule"] = selective_trees.run(checker, here, fixtures)
        results["source_calibration"] = source_calibration.run(checker, fixtures)
        results["floor_cycle_controls"] = floor_cycles.run(checker, here)
        results["small_source_controls"] = small_source.run(checker, here, fixtures)
        results["clock_thresholds"] = clock_thresholds.run(checker, here)
        results["join_prices"] = join_prices.run(checker, here)
        results["joint_history"] = history_checks.run(checker, here)
        print("Exact threshold witnesses, repetitions and complete joining prices checked.", flush=True)
        print("Shifted stopping, finite suppliers and local depletion/potential refutations checked.", flush=True)
        print("Source fibres, CRT controls, prime prices, harmonic spans and retained trees checked.", flush=True)
        if not args.quick:
            results["subsets"] = []
            for n in (4, 8, 12):
                p = IntegerPath(checker, 1, fixtures["slow_256"].seq[:n], f"subsets_{n}")
                row = subset_diagnostics(checker, p)
                results["subsets"].append(row)
                print(f"All-subset {n} edges: selected gain={row['selected_gain']:.6f}", flush=True)
            selected = [(name, fixtures[name]) for name in
                        ("slow_256", "clock_120", "clock_160", "source_one")]
            selected += [(row["name"], path) for path, row in controls]
            results["packets"] = []
            for name, path in selected:
                for rule in ("surplus", "price"):
                    row = packet_diagnostics(checker, path, rule)
                    row["path"] = name
                    results["packets"].append(row)
                    print(f"{name} / {rule}: price={row['complete_price_without_constants']:.6f}, "
                          f"gain={row['selective_gain']:.6f}, "
                          f"nonconsecutive={row['nonconsecutive_packets']}", flush=True)
        output = here / "output"
        output.mkdir(exist_ok=True)
        (output / ("quick.json" if args.quick else "diagnostics.json")).write_text(
            json.dumps(results, indent=2) + "\n")
    except Exception as exc:
        checker.check("evidence completed without an unchecked exception", False, str(exc))
        print(f"ERROR: {exc}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
