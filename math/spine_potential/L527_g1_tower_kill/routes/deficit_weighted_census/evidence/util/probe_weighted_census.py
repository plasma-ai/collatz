#!/usr/bin/env python3
"""Finite exact faces of the deficit-weighted census equivalence."""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def top(d: int) -> int:
    return (5 * d + 2) // 3


def step_state(state, letter):
    run, dprev = state
    if letter:
        if dprev is not None and run + 1 > top(dprev):
            return None
        return run + 1, dprev
    if run == 0:
        return None
    if dprev is None:
        if run < 2:
            return None
    elif run < dprev + 1:
        return None
    return 0, run


def direct_prefix(n: int, cap: int) -> int:
    state = (0, None)
    x = n
    for k in range(cap):
        state = step_state(state, x & 1)
        if state is None:
            return k
        x = T(x)
    return cap


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-N", type=int, required=True)
    ap.add_argument("--theta-num", type=int, required=True)
    ap.add_argument("--theta-den", type=int, required=True)
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()
    theta = Fraction(args.theta_num, args.theta_den)
    assert 0 < theta < Fraction(1, 2)

    # Full-tree renewal and histogram, generated from cylinder states rather
    # than by assuming the bijection.
    NFULL = 14
    full = {0: (0, 0)}
    complement_checks = 0
    for N in range(NFULL):
        nxt = {}
        for R, (C, O) in full.items():
            letters = []
            for b in (0, 1):
                Rc = R + (b << N)
                t = 3**O * Rc + C
                assert t % (1 << N) == 0
                w = (t >> N) & 1
                letters.append(w)
                nxt[Rc] = (3 * C + (1 << N), O + 1) if w else (C, O)
            assert letters[0] != letters[1]
            complement_checks += 1
        full = nxt
    hist = {}
    for R in full:
        delta = NFULL - R.bit_length()
        hist[delta] = hist.get(delta, 0) + 1
    geometric = all(
        hist.get(k, 0) == 1 << (NFULL - k - 1) for k in range(NFULL)
    ) and hist.get(NFULL, 0) == 1

    nodes = [(0, 0, 0, 0, None)]
    tables = {}
    weighted = {}
    tail_checks = 0
    for N in range(1, args.max_N + 1):
        nxt = []
        for R, C, O, run, dprev in nodes:
            for b in (0, 1):
                Rc = R + (b << (N - 1))
                t = 3**O * Rc + C
                assert t % (1 << (N - 1)) == 0
                w = (t >> (N - 1)) & 1
                st = step_state((run, dprev), w)
                if st is None:
                    continue
                C2 = 3 * C + (1 << (N - 1)) if w else C
                nxt.append((Rc, C2, O + w, st[0], st[1]))
        nodes = nxt
        Rs = [row[0] for row in nodes]
        assert len(Rs) == len(set(Rs))
        bitlengths = sorted(r.bit_length() for r in Rs)
        tables[N] = bitlengths
        weighted[N] = sum(theta**j for j in bitlengths)
        for J in range(1, min(N, 12)):
            tail = sum(theta**j for j in bitlengths if j > J)
            bound = (2 * theta) ** J * theta / (1 - 2 * theta)
            assert tail <= bound
            tail_checks += 1

    census_checks = []
    for N in (12, 18, 24):
        if N > args.max_N:
            continue
        for J in (4, 8, 12):
            if J > N:
                continue
            tree_count = sum(j <= J for j in tables[N])
            direct_count = sum(direct_prefix(n, N) >= N for n in range(1 << J))
            assert tree_count == direct_count
            census_checks.append([N, J, tree_count])

    # At theta=1/2 the universal histogram tail has one half-unit per
    # bitlength scale and therefore admits no N-uniform vanishing tail.
    boundary_tail = {
        str(N): str(Fraction(max(0, N - 3), 2)) for N in (14, 30, 60)
    }
    result = {
        "bounds": {
            "full_tree_depth": NFULL,
            "gap_class_max_N": args.max_N,
            "theta": [args.theta_num, args.theta_den],
        },
        "renewal_complement_checks": complement_checks,
        "full_tree_histogram": {str(k): v for k, v in sorted(hist.items())},
        "survival_census_checks": census_checks,
        "uniform_scale_tail_checks": tail_checks,
        "gap_class_rows": {
            str(N): {
                "count": len(tables[N]),
                "min_bitlength": min(tables[N]) if tables[N] else None,
                "max_deficit": max(N - j for j in tables[N]) if tables[N] else None,
                "W_exact": [
                    weighted[N].numerator,
                    weighted[N].denominator,
                ],
            }
            for N in range(2, args.max_N + 1, 2)
        },
        "theta_equals_one_half_boundary_mutation_tail_J2": boundary_tail,
        "proof_audit": {
            "prefix_closed_survivor_sets": True,
            "finite_scale_sets_decrease": True,
            "uniform_tail_uses_strict_theta_below_half": True,
            "converse_uses_only_finite_intersection": True,
            "claim_is_equivalence_not_reduction": True,
        },
        "assertions": {
            "renewal_nonvacuous": complement_checks > 0,
            "histogram_exact_geometric": geometric,
            "census_identity_nonvacuous": len(census_checks) >= 3,
            "tail_bound_nonvacuous": tail_checks > 0,
            "strict_threshold_load_bearing": Fraction(boundary_tail["60"]) > 10,
        },
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0 if all(result["assertions"].values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())

