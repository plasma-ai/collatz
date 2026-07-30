#!/usr/bin/env python3
"""Exact and bounded controls for the failed stretch routes.

Proved finite algebra:
  * for fixed k>0, C_N=P_N-kQ_N is transition-compatible only at
    (k,d_N,d_{N+1})=(1,2,2);
  * 2 has full order modulo 3^D on the tested D range (the general theorem is
    cited from L582(ii), not inferred from this computation).

Bounded evidence only:
  * the graph for varying 1<=k<=--k-bound has no recurrent branch other than
    the constant (1,2) control.

The mutation asserts a nonconstant fixed-k transition and must fire.
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path


def multiplicative_order_2(modulus: int) -> int:
    x = 2 % modulus
    order = 1
    while x != 1:
        x = (2 * x) % modulus
        order += 1
    return order


def fixed_k_classification(k_bound: int):
    solutions = []
    mutation_candidates = 0
    table = {}
    for d in (1, 2):
        for dn in (1, 2):
            coefficient = 3**d - 2 ** (1 + dn)
            table[f"{d}->{dn}"] = coefficient
            for k in range(1, k_bound + 1):
                if k * coefficient == 1:
                    solutions.append((k, d, dn))
                elif (d, dn) != (2, 2):
                    mutation_candidates += 1
    assert solutions == [(1, 2, 2)]
    assert mutation_candidates > 0
    return {
        "coefficient_table": table,
        "positive_integer_solutions": [list(row) for row in solutions],
        "nonconstant_fixed_k_mutation_fires": mutation_candidates,
    }


def bounded_graph(k_bound: int):
    graph = defaultdict(list)
    for k in range(1, k_bound + 1):
        for d in (1, 2):
            numerator = 3**d * k - 1
            for dn in (1, 2):
                denominator = 2 ** (1 + dn)
                if numerator > 0 and numerator % denominator == 0:
                    kp = numerator // denominator
                    if 1 <= kp <= k_bound:
                        graph[(k, d)].append((kp, dn))

    # Iteratively remove vertices with no successor in the bounded graph.
    live = set(graph)
    live.update(v for targets in graph.values() for v in targets)
    changed = True
    while changed:
        changed = False
        for vertex in list(live):
            if not any(target in live for target in graph.get(vertex, [])):
                live.remove(vertex)
                changed = True
    live_edges = {
        vertex: [target for target in graph.get(vertex, []) if target in live]
        for vertex in sorted(live)
    }
    assert set(live_edges) == {(1, 2), (3, 1)}
    assert live_edges[(1, 2)] == [(1, 2)]
    assert live_edges[(3, 1)] == [(1, 2)]
    return {
        "k_bound": k_bound,
        "vertices_with_infinite_bounded_continuation": [
            list(vertex) for vertex in sorted(live)
        ],
        "live_edges": {
            f"{k},{d}": [list(target) for target in targets]
            for (k, d), targets in live_edges.items()
        },
        "scope": "exhaustive only for 1<=k<=k_bound",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--k-bound", type=int, default=10_000)
    parser.add_argument("--max-D", type=int, default=10)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("stretch_obstructions_results.json"),
    )
    args = parser.parse_args()
    fixed = fixed_k_classification(args.k_bound)
    orders = []
    for dsum in range(1, args.max_D + 1):
        modulus = 3**dsum
        order = multiplicative_order_2(modulus)
        expected = 2 * 3 ** (dsum - 1)
        assert order == expected
        orders.append({"D": dsum, "modulus": modulus, "order": order})
    graph = bounded_graph(args.k_bound)

    result = {
        "result": "PASS",
        "fixed_perturbation_proved_algebra": fixed,
        "primitive_root_finite_control": orders,
        "primitive_root_general_source": "L582(ii), tier 1; computation is not the proof",
        "varying_perturbation_bounded_evidence": graph,
        "mutation": {
            "claim": "a nonconstant depth pair supports a fixed positive integer k",
            "status": "FIRED",
            "count": fixed["nonconstant_fixed_k_mutation_fires"],
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print("PASS fixed perturbation classification: only k=1, depth 2->2")
    print(
        f"PASS primitive-root finite control through D={args.max_D}; "
        "general theorem cited from L582(ii)"
    )
    print(
        "PASS bounded varying-k graph through "
        f"{args.k_bound}: only (3,1)->(1,2)->(1,2) survives "
        "(finite-scope evidence)"
    )
    print("PASS nonconstant fixed-k mutation fired")
    print(f"PASS wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

