#!/usr/bin/env python3
"""Exact bounded probe of the window-chain one-block lift."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import deficit, h1_window  # noqa: E402


def lift(p: int, O: int, d: int, sign: int = 1) -> tuple[int, int]:
    M2 = 3 ** (O + d)
    return ((3**d * p + sign) * pow(2, -1, M2)) % M2, M2


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-O", type=int, required=True)
    ap.add_argument("--max-dprev", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()

    pair_checks = prune_checks = desuspend_checks = next_checks = 0
    sign_changes = drop_changes = 0
    samples = []
    strict_mutation = None
    for O in range(1, args.max_O + 1):
        M = 3**O
        for q in range(1, M):
            if q % 3 == 0:
                continue
            for dprev in range(2, args.max_dprev + 1):
                ds = list(h1_window(dprev))
                pins = {d: (q * pow(1 << d, -1, M)) % M for d in ds}
                deds = {d: deficit(M, pins[d]) for d in ds}
                for ia, d1 in enumerate(ds):
                    for d2 in ds[ia + 1 :]:
                        h = d2 - d1
                        k = min(deds[d1], deds[d2])
                        if h > k - 1:
                            # Hunt a counterexample to weakening h <= k.
                            if strict_mutation is None and h == k and pins[d1] != (1 << h) * pins[d2]:
                                strict_mutation = {
                                    "O": O,
                                    "q": q,
                                    "d1": d1,
                                    "d2": d2,
                                    "k": k,
                                    "p1": pins[d1],
                                    "p2": pins[d2],
                                }
                            continue
                        pair_checks += 1
                        assert pins[d1] == (1 << h) * pins[d2]
                        assert pins[d1] % 2 == 0
                        Q1, M1 = lift(pins[d1], O, d1)
                        Q2, M2 = lift(pins[d2], O, d2)
                        assert 2 * Q1 > M1
                        assert deficit(M1, Q1) <= 1
                        prune_checks += 1
                        for e in h1_window(d1):
                            child_pin = (Q1 * pow(1 << e, -1, M1)) % M1
                            assert deficit(M1, child_pin) <= e + 1
                            next_checks += 1
                        # Canonical Q makes the congruence divisible in Z.
                        assert (2 * Q1 - 1) % (3**d1) == 0
                        assert ((2 * Q1 - 1) // (3**d1)) % M == pins[d1]
                        assert (2 * Q2 - 1) % (3**d2) == 0
                        assert ((2 * Q2 - 1) // (3**d2)) % M == pins[d2]
                        desuspend_checks += 2
                        Q1neg, _ = lift(pins[d1], O, d1, sign=-1)
                        sign_changes += Q1neg != Q1
                        Q1drop = (3**d1 * pins[d1] * pow(2, -1, M1)) % M1
                        drop_changes += Q1drop != Q1
                        if len(samples) < 8:
                            samples.append(
                                {
                                    "O": O,
                                    "q": q,
                                    "depths": [d1, d2],
                                    "pins": [pins[d1], pins[d2]],
                                    "input_deficits": [deds[d1], deds[d2]],
                                    "lifted_addresses": [Q1, Q2],
                                    "lifted_address_deficits": [
                                        deficit(M1, Q1),
                                        deficit(M2, Q2),
                                    ],
                                }
                            )
    result = {
        "bounds": {"O": [1, args.max_O], "dprev": [2, args.max_dprev]},
        "arithmetic": "exact integers",
        "eligible_chain_pairs": pair_checks,
        "shallow_pruning_checks": prune_checks,
        "next_window_non_super_ceiling_checks": next_checks,
        "desuspension_checks": desuspend_checks,
        "carry_sign_output_changes": sign_changes,
        "dropped_plus_one_output_changes": drop_changes,
        "strict_h_le_k_mutation_counterexample": strict_mutation,
        "samples": samples,
        "assertions": {
            "nonvacuous": pair_checks > 0,
            "all_shallow_members_pruned": prune_checks == pair_checks,
            "desuspension_exact": desuspend_checks == 2 * pair_checks,
            "carry_sign_mutation_fires": sign_changes == pair_checks,
            "drop_plus_one_mutation_fires": drop_changes == pair_checks,
            "strict_separation_is_load_bearing": strict_mutation is not None,
        },
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if all(result["assertions"].values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())

