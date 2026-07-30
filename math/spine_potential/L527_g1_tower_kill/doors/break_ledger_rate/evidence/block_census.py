#!/usr/bin/env python3
"""Exact block-level census for the G1 stretch-exit route.

The authoritative regime is the one on the rank-1 door:

    gap g = 1 and landing mantissa m' <= source mantissa m.

A nonempty block consists of a maximal run of such hops followed by its
first complement hop.  For every block this driver:

* checks the expanded L580(b) bridge identity;
* checks the strict ordering of all expanded 2-adic term valuations;
* factors the exit carry 2^g-1 exactly;
* follows each exit-carry prime through later mantissas on the same finite
  orbit, recording persistence and re-minting gap words;
* records the exact 3-adic valuation dictionary, including the equal-
  valuation collision case omitted by the proposed shorthand;
* stratifies exit types and gaps by stretch length and entry coset.

It also reruns the scout pilot on its original odd-seed/400-hop domain and
tests the two percentages quoted in the 3.5 pose.  All verdicts use integers.
Decimal ratios in JSON/TSV are descriptions of exact fractions only.

Usage:
  python block_census.py --output /tmp/results.json
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from math import gcd
from pathlib import Path
from typing import Any, Iterable

from sympy import factorint


TAIL_PAD = 32
STAMP = "3.5"


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def vp(n: int, p: int) -> int:
    if n == 0:
        raise ValueError("vp(0)")
    n = abs(n)
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def finite_orbit(seed: int, step_cap: int) -> tuple[list[int], int]:
    xs = [seed]
    while xs[-1] != 1 and len(xs) <= step_cap:
        xs.append(T(xs[-1]))
    if xs[-1] != 1:
        raise RuntimeError(f"step cap {step_cap} hit by seed {seed}")
    hit = len(xs) - 1
    for _ in range(TAIL_PAD):
        xs.append(T(xs[-1]))
    return xs, hit


def anchors(seed: int, step_cap: int) -> tuple[list[int], list[dict[str, int | bool]]]:
    xs, hit = finite_orbit(seed, step_cap)
    dep = [v2(x + 1) for x in xs]
    score = [3 * dep[k] - 2 * k for k in range(len(xs))]
    suffix = score.copy()
    for k in range(len(suffix) - 2, -1, -1):
        suffix[k] = max(suffix[k], suffix[k + 1])
    rows: list[dict[str, int | bool]] = []
    for r in range(hit + 1):
        if dep[r] >= 1 and (r == 0 or dep[r - 1] == 0):
            d = dep[r]
            e = r + d
            rows.append(
                {
                    "r": r,
                    "e": e,
                    "d": d,
                    "m": (xs[r] + 1) >> d,
                    "x": xs[r],
                    "pd": score[r] == suffix[r],
                    "Q": suffix[e] + 2 * e,
                }
            )
    return xs, rows


def corpus_seeds(seed_max: int) -> tuple[list[int], dict[str, Any]]:
    closure = set(range(1, seed_max))
    fixed = {
        27,
        703,
        26_623,
        908_577_341,
        670_617_279,
        2**20 - 1,
        2**20 - 3,
        2**20 - 5,
        2**24 - 3,
        2**24 - 5,
        2**31 - 1,
        2**61 - 1,
        2**89 - 1,
        2**101 - 1,
        2**127 - 1,
        46_856_990_301_342_269,
    }
    saturation = {
        2**n - off
        for n in range(2, 201)
        for off in (1, 3, 5)
        if 2**n - off >= 1 and (2**n - off) & 1
    }
    seeds = sorted(closure | fixed | saturation)
    return seeds, {
        "closure": f"all 1 <= seed < {seed_max}",
        "fixed": sorted(fixed),
        "saturation": "odd positive 2^N-1, 2^N-3, 2^N-5, 2 <= N <= 200",
        "deduplicated_seed_count": len(seeds),
        "orbit_horizon": "first hit of 1; 32 tail steps only certify suffix maxima",
    }


def ratio_json(n: int, d: int) -> dict[str, Any]:
    q = Fraction(n, d) if d else Fraction(0)
    return {
        "numerator": q.numerator,
        "denominator": q.denominator,
        "decimal": float(q) if d else None,
    }


def order_mod_2(p: int) -> int:
    """Multiplicative order of 2 modulo an odd prime p."""
    if p == 2:
        raise ValueError(p)
    phi = p - 1
    order = phi
    for q, exponent in factorint(phi).items():
        for _ in range(int(exponent)):
            if pow(2, order // int(q), p) == 1:
                order //= int(q)
            else:
                break
    if pow(2, order, p) != 1:
        raise AssertionError((p, order))
    return order


@dataclass(frozen=True)
class Hop:
    i: int
    d: int
    g: int
    dp: int
    m: int
    mp: int


def hop_rows(rows: list[dict[str, int | bool]]) -> list[Hop]:
    out = []
    for i, (a, b) in enumerate(zip(rows, rows[1:])):
        out.append(
            Hop(
                i=i,
                d=int(a["d"]),
                g=int(b["r"]) - int(a["e"]),
                dp=int(b["d"]),
                m=int(a["m"]),
                mp=int(b["m"]),
            )
        )
    return out


def bridge_check(
    rows: list[dict[str, int | bool]], hops: list[Hop], start: int, exit_i: int
) -> dict[str, Any]:
    """Check the W-hop bridge over [start, exit_i], inclusive."""
    block_hops = hops[start : exit_i + 1]
    W = len(block_hops)
    depths = [int(rows[start + j]["d"]) for j in range(W + 1)]
    mantissas = [int(rows[start + j]["m"]) for j in range(W + 1)]
    gaps = [h.g for h in block_hops]
    A = [0]
    for j in range(W):
        A.append(A[-1] + depths[j + 1] + gaps[j])
    suffix_depth = [0] * (W + 1)
    for j in range(W - 1, -1, -1):
        suffix_depth[j] = suffix_depth[j + 1] + depths[j]
    rhs = mantissas[0] * 3 ** suffix_depth[0]
    for j in range(W):
        rhs += (2 ** gaps[j] - 1) * 2 ** A[j] * 3 ** suffix_depth[j + 1]
    lhs = mantissas[-1] * 2 ** A[-1]

    expanded_valuations: list[int] = []
    for j in range(W):
        expanded_valuations.extend([A[j], A[j] + gaps[j]])
    expanded_valuations.append(A[-1])
    strictly_ordered = all(
        a < b for a, b in zip(expanded_valuations, expanded_valuations[1:])
    )
    return {
        "identity": lhs == rhs,
        "strict_valuation_order": strictly_ordered,
        "mutated_drop_exit_carry_fails": lhs
        != rhs - (2 ** gaps[-1] - 1) * 2 ** A[-2],
        "W": W,
        "A_final": A[-1],
        "D_total": suffix_depth[0],
    }


def add_counter(counter: Counter[str], prefix: str, values: Iterable[Any]) -> None:
    counter[prefix + "|" + "|".join(map(str, values))] += 1


def census(
    seed_max: int, step_cap: int
) -> tuple[dict[str, Any], Counter[str], Counter[str], Counter[str]]:
    seeds, seed_meta = corpus_seeds(seed_max)
    counts: Counter[str] = Counter()
    failures: list[Any] = []
    mutations: Counter[str] = Counter()
    factor_cache: dict[int, dict[int, int]] = {}
    order_cache: dict[int, int] = {}

    v3_table: Counter[str] = Counter()
    exit_tree: Counter[str] = Counter()
    ord_memory: Counter[str] = Counter()
    prime_summary: dict[int, Counter[str]] = defaultdict(Counter)
    gap_word_summary: Counter[str] = Counter()
    unique_blocks: set[tuple[int, ...]] = set()
    representative_failures: list[Any] = []
    v3_shorthand_counterexamples: list[dict[str, Any]] = []
    max_examples: list[dict[str, Any]] = []

    for seed in seeds:
        xs, rows = anchors(seed, step_cap)
        hops = hop_rows(rows)
        counts["orbits"] += 1
        # `xs` contains the finite prefix through the first hit of 1 followed
        # by exactly TAIL_PAD certification steps.  Record both the underlying
        # T-state breadth (the quantity used by the prior census comparison)
        # and the anchor-hop breadth.
        counts["T_transitions_to_first_1"] += len(xs) - 1 - TAIL_PAD
        counts["T_states_through_first_1"] += len(xs) - TAIL_PAD
        counts["anchor_hops"] += len(hops)
        run_start: int | None = None
        run_len = 0
        for h in hops:
            regime = h.g == 1 and h.mp <= h.m
            if regime:
                if run_start is None:
                    run_start = h.i
                run_len += 1
                continue

            counts["generalized_exits"] += 1
            if run_len == 0:
                counts["zero_prelude_exits"] += 1
                continue
            assert run_start is not None
            counts["nonempty_blocks_raw"] += 1
            counts[f"stretch_length:{run_len}"] += 1
            block = bridge_check(rows, hops, run_start, h.i)
            counts["bridge_checks"] += 1
            if not block["identity"]:
                failures.append(("bridge", seed, run_start, h.i))
            if not block["strict_valuation_order"]:
                failures.append(("valuation_order", seed, run_start, h.i))
            mutations["drop_exit_carry"] += int(block["mutated_drop_exit_carry_fails"])

            # The deterministic block key deduplicates merged-orbit copies while
            # retaining the complete preceding stretch, which can differ before
            # an orbit merge occurring inside a regime.
            key = tuple(int(rows[j]["x"]) for j in range(run_start, h.i + 2))
            is_unique = key not in unique_blocks
            if is_unique:
                unique_blocks.add(key)
                counts["nonempty_blocks_unique"] += 1

            exit_type = "A_g_ge_2" if h.g >= 2 else "B_g1_bank_rise"
            if h.g == 1 and h.mp <= h.m:
                failures.append(("noncomplement_exit", seed, h.i))
            entry = rows[run_start]
            add_counter(
                exit_tree,
                "raw",
                (
                    run_len,
                    int(entry["d"]) % 2,
                    int(entry["m"]) % 8,
                    exit_type,
                    h.g,
                ),
            )
            if is_unique:
                add_counter(
                    exit_tree,
                    "unique",
                    (
                        run_len,
                        int(entry["d"]) % 2,
                        int(entry["m"]) % 8,
                        exit_type,
                        h.g,
                    ),
                )

            carry = 2**h.g - 1
            if h.g not in factor_cache:
                fs = {int(p): int(e) for p, e in factorint(carry).items()}
                if_carry = 1
                for p, e in fs.items():
                    if_carry *= p**e
                if if_carry != carry:
                    failures.append(("factorization", h.g, carry, fs))
                factor_cache[h.g] = fs
            fs = factor_cache[h.g]

            # Exact 3-adic dictionary.  The route shorthand w=a is valid
            # precisely on b>a; b<a retains the source term's smaller
            # valuation, and b=a is a cancellation/collision case.
            a = vp(carry, 3)
            b = h.d + vp(h.m, 3)
            w = vp(h.mp, 3)
            relation = "b_gt_a" if b > a else "b_lt_a" if b < a else "b_eq_a"
            advertised = w == a
            add_counter(
                v3_table,
                "raw",
                (
                    run_len,
                    h.g % 2,
                    relation,
                    a,
                    w,
                    int(advertised),
                ),
            )
            if is_unique:
                add_counter(
                    v3_table,
                    "unique",
                    (
                        run_len,
                        h.g % 2,
                        relation,
                        a,
                        w,
                        int(advertised),
                    ),
                )
            counts["v3_advertised_matches"] += int(advertised)
            counts["v3_advertised_failures"] += int(not advertised)
            if not advertised and len(v3_shorthand_counterexamples) < 20:
                v3_shorthand_counterexamples.append(
                    {
                        "seed": seed,
                        "hop_index": h.i,
                        "stretch_length": run_len,
                        "d_g_dp": [h.d, h.g, h.dp],
                        "m_mp": [h.m, h.mp],
                        "carry": carry,
                        "a_carry_v3": a,
                        "b_source_v3": b,
                        "landing_v3": w,
                        "valuation_relation": relation,
                    }
                )
            if b > a and w != a:
                failures.append(("v3_separated_gt", seed, h.i, a, b, w))
            if b < a and w != b:
                failures.append(("v3_separated_lt", seed, h.i, a, b, w))
            if b == a and w < a:
                failures.append(("v3_collision", seed, h.i, a, b, w))
            mutations["wrong_even_gap_always_writes"] += int(h.g % 2 == 0 and w != a)
            # Mutation: omit LTE's leading +1.
            mutations["wrong_even_lte_drops_one"] += int(
                h.g % 2 == 0 and a != vp(h.g, 3)
            )

            if is_unique:
                # Carry-prime memory is computed once per deterministic block.
                for p, exponent in fs.items():
                    if p not in order_cache:
                        order_cache[p] = order_mod_2(p)
                    order = order_cache[p]
                    if h.g % order:
                        failures.append(("order", p, order, h.g))
                    source_touch = h.m % p == 0
                    target_touch = h.mp % p == 0
                    # For p != 3, reduction of THEOREM U modulo p makes
                    # source and target divisibility equivalent.  At p=3
                    # the 3^d source term vanishes regardless of m: this is
                    # precisely the exceptional write channel tabulated
                    # separately by the 3-adic dictionary.
                    if p != 3 and source_touch != target_touch:
                        failures.append(("cofactor_equivalence", seed, h.i, p))
                    if p == 3 and not target_touch:
                        failures.append(("three_write_missing", seed, h.i, p))
                    first_later: int | None = None
                    for j in range(h.i + 2, len(rows)):
                        if int(rows[j]["m"]) % p == 0:
                            first_later = j
                            break
                    prime_summary[p]["exit_blocks"] += 1
                    prime_summary[p]["source_and_target_touch"] += int(source_touch)
                    prime_summary[p]["target_touch"] += int(target_touch)
                    prime_summary[p]["later_retouch"] += int(first_later is not None)
                    prime_summary[p]["no_later_retouch_before_1"] += int(
                        first_later is None
                    )
                    prime_summary[p]["exponent_mass"] += exponent
                    if first_later is None:
                        add_counter(
                            ord_memory,
                            "prime",
                            (p, order, "no_retouch", -1, int(target_touch)),
                        )
                    else:
                        word = tuple(hops[j].g for j in range(h.i + 1, first_later))
                        continuous = all(
                            int(rows[j]["m"]) % p == 0
                            for j in range(h.i + 1, first_later + 1)
                        )
                        if continuous and not all(g % order == 0 for g in word):
                            failures.append(
                                ("continuous_order_word", seed, h.i, p, order, word)
                            )
                        kind = "continuous" if continuous else "reminted"
                        add_counter(
                            ord_memory,
                            "prime",
                            (p, order, kind, len(word), int(target_touch)),
                        )
                        gap_word_summary[
                            f"p={p}|ord={order}|{kind}|word="
                            + ",".join(map(str, word))
                        ] += 1

            if len(max_examples) < 20 or run_len > min(
                int(z["stretch_length"]) for z in max_examples
            ):
                max_examples.append(
                    {
                        "seed": seed,
                        "stretch_length": run_len,
                        "entry_depth": int(entry["d"]),
                        "entry_m_bits": int(entry["m"]).bit_length(),
                        "exit": [h.d, h.g, h.dp],
                        "factorization": fs,
                        "v3": {"a_carry": a, "b_source": b, "landing": w},
                    }
                )
                max_examples.sort(
                    key=lambda z: (
                        int(z["stretch_length"]),
                        int(z["entry_depth"]),
                        int(z["entry_m_bits"]),
                    ),
                    reverse=True,
                )
                del max_examples[20:]
            run_start = None
            run_len = 0

    prime_rows = []
    for p in sorted(prime_summary):
        row = {"prime": p, "ord_p_2": order_cache[p]}
        row.update(prime_summary[p])
        prime_rows.append(row)
    result = {
        "stamp": STAMP,
        "status": "PASS" if not failures else "FAIL",
        "domain": seed_meta,
        "counts": dict(counts),
        "failure_count": len(failures),
        "representative_failures": (failures + representative_failures)[:30],
        "mutation_counts": dict(mutations),
        "factorizations": {
            str(g): {"carry": 2**g - 1, "factors": fs}
            for g, fs in sorted(factor_cache.items())
        },
        "ord_memory_prime_summary": prime_rows,
        "v3_shorthand_counterexamples": v3_shorthand_counterexamples,
        "ord_memory_gap_words_top": [
            {"key": k, "count": v}
            for k, v in gap_word_summary.most_common(100)
        ],
        "longest_block_examples": max_examples,
    }
    return result, ord_memory, v3_table, exit_tree


def direct_hop(d: int, m: int) -> tuple[int, int, int]:
    base = 3**d * m
    g = v2(base - 1)
    z = base + 2**g - 1
    k = v2(z)
    return g, k - g, z >> k


def pilot(seed_max: int = 100_000, hops_max: int = 400) -> dict[str, Any]:
    """Reproduce the scout's original strict-regime pilot exactly."""
    by_length: dict[int, Counter[int]] = defaultdict(Counter)
    type_a: Counter[int] = Counter()
    all_exits: Counter[int] = Counter()
    stretches: Counter[int] = Counter()
    for x in range(3, seed_max, 2):
        d = v2(x + 1)
        m = (x + 1) >> d
        run = 0
        for _ in range(hops_max):
            if d == 1 and m == 1:
                break
            g, dp, mp = direct_hop(d, m)
            floor = (3**d).bit_length() - 1
            strict_regime = g == 1 and mp <= m and dp in (floor, floor + 1)
            if strict_regime:
                run += 1
            else:
                if run:
                    stretches[run] += 1
                    all_exits[run] += 1
                    if g >= 2:
                        type_a[run] += 1
                        by_length[run][g] += 1
                run = 0
            d, m = dp, mp
    rows = {}
    for length in sorted(stretches):
        A = type_a[length]
        rows[str(length)] = {
            "stretches": stretches[length],
            "type_A": A,
            "type_A_gap_counts": dict(sorted(by_length[length].items())),
            "g2_share_among_type_A": ratio_json(by_length[length][2], A),
            "g3_share_among_type_A": ratio_json(by_length[length][3], A),
        }
    quoted = {
        "pose_claim": "g=3 share 0.768 at length 2 versus 0.150 at length 1",
        "actual_g3_length_2": rows["2"]["g3_share_among_type_A"],
        "actual_g3_length_1": rows["1"]["g3_share_among_type_A"],
        "actual_source_of_0.150": {
            "quantity": "g=2 share among type-A exits at length 2",
            "value": rows["2"]["g2_share_among_type_A"],
        },
    }
    quoted["pose_pair_reproduced"] = (
        abs(quoted["actual_g3_length_2"]["decimal"] - 0.768) < 0.001
        and abs(quoted["actual_g3_length_1"]["decimal"] - 0.150) < 0.001
    )
    return {
        "domain": f"odd seeds 3 <= x < {seed_max}; at most {hops_max} anchor hops",
        "strict_regime": (
            "g=1, m'<=m, and d' in {floor(d log2 3), ceil(d log2 3)}"
        ),
        "rows": rows,
        "quoted_signal_audit": quoted,
    }


def write_counter_tsv(path: Path, counter: Counter[str], columns: list[str]) -> None:
    with path.open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(columns + ["count"])
        for key, count in sorted(counter.items()):
            w.writerow(key.split("|") + [count])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, default=100_000)
    ap.add_argument("--step-cap", type=int, default=500_000)
    ap.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("block_census_results.json"),
    )
    args = ap.parse_args()
    result, ord_memory, v3_table, exit_tree = census(args.seed_max, args.step_cap)
    result["pilot"] = pilot()
    result["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    result["status"] = (
        "PASS"
        if result["status"] == "PASS"
        and not result["pilot"]["quoted_signal_audit"]["pose_pair_reproduced"]
        else "FAIL"
    )
    # The pilot mismatch is the expected falsification result, not a driver
    # failure.  The status remains PASS exactly when the exact census checks
    # pass and the quoted pair is shown not to be the stated same statistic.
    if (
        result["failure_count"] == 0
        and not result["pilot"]["quoted_signal_audit"]["pose_pair_reproduced"]
    ):
        result["status"] = "PASS"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    base = args.output.with_suffix("")
    write_counter_tsv(
        base.with_name(base.name + "_ord_memory.tsv"),
        ord_memory,
        ["scope", "prime", "ord_p_2", "kind", "distance", "target_touch"],
    )
    write_counter_tsv(
        base.with_name(base.name + "_v3_dictionary.tsv"),
        v3_table,
        [
            "scope",
            "stretch_length",
            "gap_parity",
            "valuation_relation",
            "carry_v3",
            "landing_v3",
            "advertised_match",
        ],
    )
    write_counter_tsv(
        base.with_name(base.name + "_exit_tree.tsv"),
        exit_tree,
        [
            "scope",
            "stretch_length",
            "entry_depth_parity",
            "entry_m_mod8",
            "exit_type",
            "exit_gap",
        ],
    )
    print(f"stamp={STAMP}")
    print(f"RESULT {result['status']}")
    print(f"output={args.output}")
    print(f"anchor_hops={result['counts']['anchor_hops']}")
    print(f"nonempty_blocks_raw={result['counts']['nonempty_blocks_raw']}")
    print(f"nonempty_blocks_unique={result['counts']['nonempty_blocks_unique']}")
    print(f"v3_advertised_failures={result['counts']['v3_advertised_failures']}")
    audit = result["pilot"]["quoted_signal_audit"]
    print(f"pilot_pose_pair_reproduced={audit['pose_pair_reproduced']}")
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
