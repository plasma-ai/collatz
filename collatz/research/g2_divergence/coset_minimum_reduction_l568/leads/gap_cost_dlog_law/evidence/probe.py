#!/usr/bin/env python3
"""Exact bounded census for the gap-cost discrete-log law."""

from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def T(n: int) -> int:
    return (3 * n + 1) // 2 if n & 1 else n // 2


def orbit_to_one(seed: int, cap: int) -> list[int]:
    xs = [seed]
    while xs[-1] != 1 and len(xs) - 1 < cap:
        xs.append(T(xs[-1]))
    if xs[-1] != 1:
        raise RuntimeError(f"bound hit for seed={seed}, cap={cap}")
    xs.extend([2, 1])
    return xs


def max_zero_run_between_ones(n: int, bits: int) -> int:
    positions = [i for i in range(bits) if (n >> i) & 1]
    return max((b - a - 1 for a, b in zip(positions, positions[1:])), default=0)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-k", type=int, default=64)
    ap.add_argument("--max-seed", type=int, default=5000)
    ap.add_argument("--max-steps", type=int, default=100_000)
    ap.add_argument("--max-d", type=int, default=1_000_000)
    ap.add_argument("--bits", type=int, default=64)
    ap.add_argument("--tame-W", type=int, default=2)
    args = ap.parse_args()
    if not (3 <= args.max_k <= 256):
        raise SystemExit("--max-k must lie in [3,256]")
    if not (1 <= args.max_seed <= 100_000):
        raise SystemExit("--max-seed must lie in [1,100000]")
    if not (1 <= args.max_steps <= 1_000_000):
        raise SystemExit("--max-steps must lie in [1,1000000]")
    if not (1 <= args.max_d <= 10_000_000):
        raise SystemExit("--max-d must lie in [1,10000000]")
    if not (8 <= args.bits <= 256):
        raise SystemExit("--bits must lie in [8,256]")

    order_control_witness = None
    for k in range(3, args.max_k + 1):
        mod = 1 << k
        order = 1 << (k - 2)
        assert pow(3, order, mod) == 1
        assert pow(3, order // 2, mod) != 1
        if order_control_witness is None:
            order_control_witness = {
                "k": k,
                "claimed_mutant_order": order // 2,
                "residue": pow(3, order // 2, mod),
            }

    hops = 0
    deep = 0
    dlog_classes = Counter()
    tame_hops = 0
    tame_small_rep = 0
    wrong_modulus_witness = None
    max_steps_seen = 0

    for seed in range(1, args.max_seed + 1):
        xs = orbit_to_one(seed, args.max_steps)
        max_steps_seen = max(max_steps_seen, len(xs) - 3)
        dep = [v2(x + 1) if x & 1 else 0 for x in xs]
        anchors = [
            i
            for i, d in enumerate(dep)
            if d >= 1 and (i == 0 or dep[i - 1] == 0)
        ]
        prefix_odd = [0]
        for x in xs[:-1]:
            prefix_odd.append(prefix_odd[-1] + (x & 1))
        for r, rp in zip(anchors, anchors[1:]):
            d = dep[r]
            m = (xs[r] + 1) >> d
            g = rp - (r + d)
            assert g == v2(pow(3, d) * m - 1)
            hops += 1
            if g >= 3:
                deep += 1
                assert m % 8 in (1, 3)
                period = 1 << (g - 2)
                assert pow(3, d + period, 1 << g) == pow(3, d, 1 << g)
                assert pow(3, d + period // 2, 1 << g) != pow(
                    3, d, 1 << g
                )
                dlog_classes[(g, d % period)] += 1
                if wrong_modulus_witness is None:
                    wrong_modulus_witness = {
                        "seed": seed,
                        "d": d,
                        "g": g,
                        "true_period": period,
                        "false_exponent": d + period // 2,
                    }

            tame = pow(3, prefix_odd[r]) <= pow(2, r + args.tame_W)
            if tame:
                tame_hops += 1
                if (1 << g) > m:
                    tame_small_rep += 1
                    assert m == pow(pow(3, d), -1, 1 << g)

    assert wrong_modulus_witness is not None

    modulus = 1 << args.bits
    inv3 = pow(3, -1, modulus)
    residue = 1
    bin_max: dict[int, tuple[int, int]] = defaultdict(lambda: (0, 0))
    global_max = (0, 0)
    benchmark_failures = 0
    mutation_failures = 0
    first_mutation_failure = None
    for d in range(1, args.max_d + 1):
        residue = (residue * inv3) % modulus
        run = max_zero_run_between_ones(residue, args.bits)
        dyadic_bin = d.bit_length() - 1
        if run > bin_max[dyadic_bin][0]:
            bin_max[dyadic_bin] = (run, d)
        if run > global_max[0]:
            global_max = (run, d)
        L = (d + 1 - 1).bit_length()  # ceil(log2(d+1))
        if run > 2 * L:
            benchmark_failures += 1
        if run > L:
            mutation_failures += 1
            if first_mutation_failure is None:
                first_mutation_failure = {"d": d, "run": run, "L": L}

    assert benchmark_failures == 0
    assert mutation_failures > 0 and first_mutation_failure is not None

    print(
        json.dumps(
            {
                "bounds": {
                    "order_k": f"3..{args.max_k}",
                    "orbit_seeds": f"1..{args.max_seed}",
                    "max_steps_per_seed": args.max_steps,
                    "largest_steps_to_one_seen": max_steps_seen,
                    "zero_run_d": f"1..{args.max_d}",
                    "zero_run_bits": args.bits,
                    "tame_W": args.tame_W,
                },
                "anchor_hops": hops,
                "g_ge_3_hops": deep,
                "distinct_observed_dlog_classes": len(dlog_classes),
                "tame_source_hops": tame_hops,
                "tame_small_representative_events": tame_small_rep,
                "zero_run_global_max": {
                    "run": global_max[0],
                    "d": global_max[1],
                },
                "zero_run_dyadic_bin_maxima": {
                    str(b): {"run": rd[0], "d": rd[1]}
                    for b, rd in sorted(bin_max.items())
                },
                "polylog_fit_diagnostic": {
                    "benchmark": "run <= 2*ceil(log2(d+1))",
                    "failures": benchmark_failures,
                    "analytic_claim": False,
                },
                "controls": {
                    "half_order_mutation_fired": True,
                    "half_order_witness": order_control_witness,
                    "half_dlog_modulus_mutation_fired": True,
                    "half_dlog_modulus_witness": wrong_modulus_witness,
                    "unit_log_fit_mutation_fired": True,
                    "unit_log_failure_count": mutation_failures,
                    "first_unit_log_failure": first_mutation_failure,
                },
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
