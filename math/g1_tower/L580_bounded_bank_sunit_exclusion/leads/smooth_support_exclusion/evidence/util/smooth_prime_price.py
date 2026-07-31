#!/usr/bin/env python3
"""Exact finite checks for the smooth-support hop exclusion.

This driver checks the lead's algebraic reduction on a deduplicated
standard battery of actual shortcut-T anchor hops:

* THEOREM U with the positive Mersenne carry;
* all fourteen proper nonempty subsums of its four signed terms;
* the finite reconstruction of a hop from a pinned term quadruple;
* the pd/clearance/J bookkeeping on positive-demand pd sources;
* exact prime supports and radical heights on those sources;
* the nested-source injection seam and the ESS rank specialization.

The imported Evertse and ESS theorems are deliberately NOT "tested" by this
finite program.  The JSON says that explicitly.  Five mutations must fire.

The output destination is an argument and defaults beside this script.
Only Python's standard library is used.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from collections import Counter
from functools import lru_cache
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError("v2 expects a positive integer")
    return (n & -n).bit_length() - 1


def v3(n: int) -> int:
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def orbit_to_one(seed: int, cap: int = 500_000) -> list[int]:
    xs = [seed]
    x = seed
    while x != 1:
        x = T(x)
        xs.append(x)
        if len(xs) > cap:
            raise RuntimeError(f"orbit cap for seed {seed}")
    # One 1,2,1 tail is enough to certify that all later cycle scores are
    # strictly lower still.
    xs.extend([2, 1])
    return xs


def anchor_rows(xs: list[int]) -> list[dict[str, int | bool]]:
    a = [v2(x + 1) for x in xs]
    B_all = [3 * a[k] - 2 * k for k in range(len(xs))]
    suffix = [0] * len(xs)
    run = -(10**100)
    for k in range(len(xs) - 1, -1, -1):
        run = max(run, B_all[k])
        suffix[k] = run

    rows: list[dict[str, int | bool]] = []
    for k, x in enumerate(xs):
        if a[k] >= 1 and (k == 0 or a[k - 1] == 0):
            rows.append(
                {
                    "r": k,
                    "d": a[k],
                    "e": k + a[k],
                    "m": (x + 1) >> a[k],
                    "B": B_all[k],
                    "pd": B_all[k] == suffix[k],
                }
            )

    # Closed clearance, recomputed over all later ordinary anchors.
    for i, row in enumerate(rows):
        e = int(row["e"])
        vals = [
            3 * int(other["d"]) - 2 * (int(other["r"]) - e)
            for other in rows[i + 1 :]
        ]
        row["Q"] = max([0, *vals])
    return rows


@lru_cache(maxsize=None)
def factor_tuple(n: int) -> tuple[int, ...]:
    """Distinct prime divisors, exact trial division (battery integers only)."""
    if n < 1:
        raise ValueError(n)
    out: list[int] = []
    while n % 2 == 0:
        if not out or out[-1] != 2:
            out.append(2)
        n //= 2
    p = 3
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 2
    if n > 1:
        out.append(n)
    return tuple(out)


def radical_from_support(support: set[int]) -> int:
    r = 1
    for p in support:
        r *= p
    return r


def proper_subsum_zero(terms: tuple[int, int, int, int]) -> list[int]:
    bad = []
    for mask in range(1, (1 << 4) - 1):
        if sum(terms[i] for i in range(4) if mask & (1 << i)) == 0:
            bad.append(mask)
    return bad


def hop_certificate(src: dict[str, int | bool], dst: dict[str, int | bool]) -> dict:
    d, dp = int(src["d"]), int(dst["d"])
    m, mp = int(src["m"]), int(dst["m"])
    g = int(dst["r"]) - int(src["e"])
    A = m * 3**d
    B = 2**g
    C = mp * 2 ** (dp + g)
    terms = (A, B, -C, -1)

    # Finite reconstruction from one pinned S-unit tuple.  d need not be
    # v3(A), because the odd mantissa may itself contain powers of three.
    dp_rec = v2(C) - g
    mp_rec = C >> (dp_rec + g)
    d_choices = list(range(1, v3(A) + 1))
    reconstructed = [(q, A // 3**q) for q in d_choices]
    candidate_sources = [(2**q * (A // 3**q) - 1) for q in d_choices]
    nested_source_chain = all(
        # One odd shortcut step sends x_q to x_(q-1).
        T(candidate_sources[i]) == candidate_sources[i - 1]
        for i in range(1, len(candidate_sources))
    )

    source_support = set(factor_tuple(m))
    target_support = set(factor_tuple(mp))
    support = source_support | target_support
    rad = radical_from_support(support)
    pplus = max(support, default=1)

    return {
        "d": d,
        "g": g,
        "dp": dp,
        "m": m,
        "mp": mp,
        "A": A,
        "B": B,
        "C": C,
        "equation": sum(terms) == 0,
        "proper_subsum_masks": proper_subsum_zero(terms),
        "dp_recovered": dp_rec == dp,
        "mp_recovered": mp_rec == mp,
        "actual_source_in_finite_decompositions": (d, m) in reconstructed,
        "finite_decomposition_count": len(reconstructed),
        "nested_source_chain": nested_source_chain,
        "source_support": sorted(source_support),
        "target_support": sorted(target_support),
        "support": sorted(support),
        "radical": rad,
        "pplus": pplus,
        # Mutations:
        "wrong_carry_sign_detected": C != A - (B - 1),
        "dropped_constant_detected": A + B - C != 0,
        "false_unique_d_detected": d != v3(A),
        "target_support_omission_detected": not target_support <= source_support,
    }


def int_digest(n: int) -> str:
    b = n.to_bytes((n.bit_length() + 7) // 8 or 1, "big")
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, default=3000)
    ap.add_argument("--output", type=Path, default=None)
    args = ap.parse_args()
    out_path = args.output or Path(__file__).with_name(
        "smooth_prime_price_results.json"
    )

    seeds = list(range(1, args.seed_max + 1, 2))
    seeds += [27, 703, 26623, 2**20 - 1, 2**20 - 3, 2**20 - 5]

    # Dedupe merged orbits by the source anchor value.  This is a check
    # battery, not a frequency experiment, but dedup keeps all printed counts
    # honest under the corpus's merged-orbit rule.
    hop_by_source: dict[int, dict] = {}
    pd_event_by_source: dict[int, dict] = {}
    orbits = 0
    tuple_injection_collisions = 0
    for seed in seeds:
        xs = orbit_to_one(seed)
        rows = anchor_rows(xs)
        orbits += 1
        seen_tuples_this_orbit: set[tuple[int, int, int]] = set()
        next_pd_index: dict[int, int] = {}
        nxt: int | None = None
        for i in range(len(rows) - 1, -1, -1):
            if bool(rows[i]["pd"]):
                if nxt is not None:
                    next_pd_index[i] = nxt
                nxt = i

        for i in range(len(rows) - 1):
            src, dst = rows[i], rows[i + 1]
            source_value = (int(src["m"]) << int(src["d"])) - 1
            local = hop_certificate(src, dst)
            tuple_key = (int(local["A"]), int(local["B"]), int(local["C"]))
            # Ignore the repeated terminal 1-cycle source.  On the nonperiodic
            # prefix, the nested-source argument predicts occurrence->tuple
            # injectivity even though tuple->(d,m) is not algebraically unique.
            if source_value != 1:
                tuple_injection_collisions += int(
                    tuple_key in seen_tuples_this_orbit
                )
                seen_tuples_this_orbit.add(tuple_key)
            if source_value not in hop_by_source:
                cert = local
                cert["source_value"] = source_value
                cert["source_digest"] = int_digest(source_value)
                hop_by_source[source_value] = cert

            if not bool(src["pd"]) or i not in next_pd_index:
                continue
            j = next_pd_index[i]
            pd_dst = rows[j]
            Q = int(src["Q"])
            Q_attained = 3 * int(pd_dst["d"]) - 2 * (
                int(pd_dst["r"]) - int(src["e"])
            )
            if Q <= 0:
                continue
            J = int(src["d"]) - ((Q + 4) // 5)
            if J <= 0:
                continue
            cert = hop_by_source[source_value]
            pd_event_by_source.setdefault(
                source_value,
                {
                    "source": source_value,
                    "J": J,
                    "Q": Q,
                    "Q_next_pd_attainment": Q_attained,
                    "attainment_exact": Q == Q_attained,
                    "pplus": cert["pplus"],
                    "radical": cert["radical"],
                    "d": cert["d"],
                    "g": cert["g"],
                    "dp": cert["dp"],
                },
            )

    hops = list(hop_by_source.values())
    pd_events = list(pd_event_by_source.values())
    algebra_checks = {
        "theorem_u_all": all(bool(h["equation"]) for h in hops),
        "all_proper_subsums_nonzero": all(
            not h["proper_subsum_masks"] for h in hops
        ),
        "target_recovery_all": all(
            bool(h["dp_recovered"]) and bool(h["mp_recovered"]) for h in hops
        ),
        "source_in_finite_decomposition_all": all(
            bool(h["actual_source_in_finite_decompositions"]) for h in hops
        ),
        "nested_source_chain_all": all(bool(h["nested_source_chain"]) for h in hops),
        "occurrence_to_tuple_injective_on_nonperiodic_battery": (
            tuple_injection_collisions == 0
        ),
        "pd_attainment_all": all(bool(e["attainment_exact"]) for e in pd_events),
    }
    mutations = {
        "wrong_carry_sign": sum(
            bool(h["wrong_carry_sign_detected"]) for h in hops
        ),
        "drop_constant_minus_one": sum(
            bool(h["dropped_constant_detected"]) for h in hops
        ),
        "false_unique_d_equals_v3A": sum(
            bool(h["false_unique_d_detected"]) for h in hops
        ),
        "omit_target_primes_from_S": sum(
            bool(h["target_support_omission_detected"]) for h in hops
        ),
        "degenerate_tuple_rejected_by_subsum_scan": int(
            bool(proper_subsum_zero((3, 2, -3, -2)))
        ),
    }
    checks = {
        **algebra_checks,
        "nonempty_hop_battery": len(hops) > 100,
        "nonempty_positive_J_pd_battery": len(pd_events) > 0,
        "all_mutations_fire": all(n > 0 for n in mutations.values()),
    }

    support_hist = Counter()
    for e in pd_events:
        support_hist[int(e["pplus"])] += 1
    samples = sorted(pd_events, key=lambda e: (int(e["J"]), int(e["pplus"])))
    if len(samples) > 12:
        samples = samples[:6] + samples[-6:]

    forced_support = {
        p
        for e in pd_events
        for p in factor_tuple(int(e["radical"]))
        if p & 1
    }
    forced_support.add(3)
    support_size = len(forced_support)
    ess_rank_bound = 2 * support_size + 2
    ess_log_bound = 18**9 * (ess_rank_bound + 1)

    payload = {
        "all_pass": all(checks.values()),
        "arithmetic": "exact integers; printed logarithms are absent",
        "scope": (
            "Finite deduplicated battery checking the algebraic reduction. "
            "The Evertse finiteness import is cited from L580 and is not a "
            "finite computation."
        ),
        "import_audit": {
            "evertse_theorem_computed": False,
            "ess_theorem_computed": False,
            "reason": (
                "published qualitative/count theorems; source fidelity and "
                "hypothesis audits are textual dependencies"
            ),
        },
        "domain": {
            "seed_max": args.seed_max,
            "input_seed_count": len(seeds),
            "orbits_run": orbits,
            "deduplicated_hops": len(hops),
            "positive_J_pd_events": len(pd_events),
        },
        "checks": checks,
        "mutations": mutations,
        "decomposition_count_max": max(
            int(h["finite_decomposition_count"]) for h in hops
        ),
        "tuple_injection_collisions": tuple_injection_collisions,
        "ess_specialization": {
            "n": 3,
            "support_size_including_3": support_size,
            "rank_bound": ess_rank_bound,
            "log_count_bound": ess_log_bound,
            "generator_count": 2 * support_size + 2,
            "finite_battery_count_below_log_bound": len(pd_events)
            < ess_log_bound,
        },
        "false_unique_d_witnesses": [
            {
                k: h[k]
                for k in ("source_value", "d", "m", "A", "finite_decomposition_count")
            }
            for h in hops
            if h["false_unique_d_detected"]
        ][:5],
        "pd_event_samples": samples,
        "pplus_histogram_on_pd_events": dict(sorted(support_hist.items())),
    }
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")

    for name, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    for name, count in mutations.items():
        print(f"{'PASS' if count else 'FAIL'}  mutation:{name} fires={count}")
    print(
        "DOMAIN "
        f"seeds={len(seeds)} dedup_hops={len(hops)} "
        f"positive_J_pd_events={len(pd_events)}"
    )
    print(f"WROTE {out_path}")
    print("RESULT", "GREEN" if payload["all_pass"] else "RED")
    return 0 if payload["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
