#!/usr/bin/env python3
"""Exact bounded census probe for iteration 2.6.

This is a scratch descendant of the tracked shared-prefix mini-port and uses
the affine state

    n = n0 + 2^k a,       T^k(n) = m + 3^f a.

It adds four *exact integer* predicates: finite-band descent, the path-merging
predecessor, the corner prefix-budget cut, and the mod-9 predecessor sieve.
No floating-point value enters a pruning decision.

The path-merging predicate and recurrence are attributed to Angeltveit,
arXiv:2602.10466v1, Lemmas 2.3 and 2.7--2.8, and to the scout port at commit
e3e0197.  The corner-budget predicate is the new object tested here.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import platform
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


FLOOR_T = 11235001691093021257301
XSTAR = 17233559145553948757361
D = XSTAR - FLOOR_T
CORNER_K = 205632218873398596256
FULL_LIVE_ODD_MINIMA = 2999134612042387894158

SURVIVOR = 0
DESCENT = 1
PATHMERGE = 2
COEFFICIENT = 3
BUDGET = 4
MOD9 = 5
REASON_NAMES = {
    SURVIVOR: "survivor",
    DESCENT: "descent",
    PATHMERGE: "pathmerge",
    COEFFICIENT: "coefficient",
    BUDGET: "budget",
    MOD9: "mod9",
}
MOD9_BAD = frozenset((2, 4, 5, 8))


@dataclass(frozen=True)
class Config:
    name: str
    pathmerge: bool = False
    coefficient: bool = False
    budget: bool = False
    mod9: bool = False


CONFIGS = (
    Config("miniport"),
    Config("pathmerge", pathmerge=True),
    Config("corner_budget", pathmerge=True, coefficient=True, budget=True),
    Config(
        "integrated",
        pathmerge=True,
        coefficient=True,
        budget=True,
        mod9=True,
    ),
)


def shortcut(n: int) -> int:
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def endpoint_max(c0: int, slope: int, amin: int, amax: int) -> int:
    """Maximum of c0+slope*a on the integer interval [amin,amax]."""
    return max(c0 + slope * amin, c0 + slope * amax)


def state_reason(
    *,
    n0: int,
    m: int,
    k: int,
    f: int,
    b: int,
    N: int,
    base: int,
    config: Config,
) -> int:
    """Return a reason applying to *every* member of this finite class.

    `base` is divisible by 2^N.  Thus the state's lift parameter ranges over
    a = base/2^k, ..., base/2^k + 2^(N-k)-1.
    """
    assert base % (1 << N) == 0
    amin = base >> k
    amax = amin + (1 << (N - k)) - 1
    p2 = 1 << k
    p3 = 3**f

    # T^k(n)-n = (m-n0) + (3^f-2^k)a.  Endpoint maximization makes this
    # exact for a finite band; the older mini-port used only a=0.
    if endpoint_max(m - n0, p3 - p2, amin, amax) < 0:
        return DESCENT

    # If y=T^k(n) is 2 mod 3, p=(2y-1)/3 is an odd predecessor with T(p)=y.
    # Since f>0, y mod 3 is m mod 3 throughout the class.
    if config.pathmerge and f > 0 and m % 3 == 2:
        r0 = (2 * m - 1) // 3
        rslope = 2 * 3 ** (f - 1)
        if endpoint_max(r0 - n0, rslope - p2, amin, amax) < 0:
            return PATHMERGE

    # A minimum of a cycle cannot have a coefficient descent.  On the
    # corner window and k<=122, L588's candidate frame identifies this
    # word predicate with actual integer descent.
    if config.coefficient and p2 > p3:
        return COEFFICIENT

    # B_k=b/3^f is the accumulated +1 budget.  The proved safety cap in the
    # accompanying dossier is B_k < (D+1)/FLOOR_T for every prefix k<=122
    # of a corner-cycle equality point.  Strict integer comparison leaves
    # the boundary alive.
    if config.budget and b * FLOOR_T > (D + 1) * p3:
        return BUDGET

    # The mod-9 cut is deliberately applied only at a singleton leaf, so
    # there is no residue-uniformity assumption hidden in the class cut.
    if config.mod9 and k == N:
        n = base + n0
        if n % 9 in MOD9_BAD:
            return MOD9

    return SURVIVOR


def write_class_reason(
    reasons: bytearray, n0: int, k: int, N: int, reason: int
) -> int:
    count = 1 << (N - k)
    first = (n0 - 3) >> 2
    stride = 1 << (k - 2)
    reasons[first::stride] = bytes((reason,)) * count
    return count


def classify(
    N: int, base: int, config: Config, deadline: float
) -> tuple[bytearray, dict[str, object]]:
    """Classify all base+n, n==3 mod 4 and 0<=n<2^N."""
    domain = 1 << (N - 2)
    reasons = bytearray(domain)
    # n=3+4a; after two odd shortcut steps, T^2(n)=8+9a.
    # The budget numerator is zero because no even step has occurred.
    stack = [(3, 8, 2, 2, 0)]
    nodes = branches = leaves = 0
    prune_nodes = {name: 0 for code, name in REASON_NAMES.items() if code}
    weighted = {name: 0 for code, name in REASON_NAMES.items() if code}
    max_stack = 1
    t0 = time.monotonic()
    while stack:
        if nodes & 65535 == 0 and time.monotonic() > deadline:
            raise TimeoutError((config.name, "classify", N, base, nodes))
        n0, m, k, f, b = stack.pop()
        nodes += 1
        assert 0 <= n0 < (1 << k) and n0 % 4 == 3
        reason = state_reason(
            n0=n0,
            m=m,
            k=k,
            f=f,
            b=b,
            N=N,
            base=base,
            config=config,
        )
        if reason:
            name = REASON_NAMES[reason]
            prune_nodes[name] += 1
            weighted[name] += write_class_reason(reasons, n0, k, N, reason)
            continue
        if k == N:
            leaves += 1
            continue

        p3 = 3**f
        bit = 1 << k
        if m % 2 == 0:
            # Low lift: current value is even, hence B gains 2^k/3^f.
            low = (n0, m // 2, k + 1, f, b + bit)
            numerator = 3 * (m + p3) + 1
            assert numerator % 2 == 0
            # High lift: current value is odd; B is unchanged but its
            # numerator at denominator 3^(f+1) triples.
            high = (n0 + bit, numerator // 2, k + 1, f + 1, 3 * b)
        else:
            numerator = 3 * m + 1
            assert numerator % 2 == 0
            low = (n0, numerator // 2, k + 1, f + 1, 3 * b)
            assert (m + p3) % 2 == 0
            high = (n0 + bit, (m + p3) // 2, k + 1, f, b + bit)
        stack.extend((high, low))
        branches += 1
        max_stack = max(max_stack, len(stack))

    survivors = reasons.count(SURVIVOR)
    assert survivors == leaves
    assert survivors + sum(weighted.values()) == domain
    return reasons, {
        "config": config.name,
        "N": N,
        "base": base,
        "domain": domain,
        "nodes": nodes,
        "branches": branches,
        "prune_nodes": prune_nodes,
        "weighted_reasons": weighted,
        "weighted_pruned": sum(weighted.values()),
        "survivors": survivors,
        "max_stack": max_stack,
        "seconds": time.monotonic() - t0,
        "states_per_input_num": nodes,
        "states_per_input_den": domain,
    }


def individual_reason(
    n: int, N: int, config: Config
) -> tuple[int, dict[str, object]]:
    """Direct T-iteration version of exactly the finite predicates above."""
    m = shortcut(shortcut(n))
    k = 2
    f = 2
    b = 0
    steps = 2
    discrepancy_points = 0
    threshold_equalities = 0
    coefficient_equalities = 0
    safe_budget_equalities = 0
    raw_budget_equalities = 0
    first_discrepancy = None
    first_equality = None

    while True:
        integer_descent = m < n
        word_descent = (1 << k) > 3**f
        if integer_descent != word_descent:
            discrepancy_points += 1
            if first_discrepancy is None:
                first_discrepancy = {
                    "n": n,
                    "k": k,
                    "f": f,
                    "iterate": m,
                    "word_descent": word_descent,
                }
        if m == n:
            threshold_equalities += 1
            if first_equality is None:
                first_equality = {"n": n, "k": k, "f": f}
        if (1 << k) == 3**f:
            coefficient_equalities += 1
        lhs = b * FLOOR_T
        safe_rhs = (D + 1) * 3**f
        raw_rhs = D * 3**f
        if lhs == safe_rhs:
            safe_budget_equalities += 1
        if lhs == raw_rhs:
            raw_budget_equalities += 1

        if integer_descent:
            reason = DESCENT
            break
        if config.pathmerge and f > 0 and m % 3 == 2:
            predecessor = (2 * m - 1) // 3
            assert predecessor % 2 == 1 and shortcut(predecessor) == m
            if predecessor < n:
                reason = PATHMERGE
                break
        if config.coefficient and word_descent:
            reason = COEFFICIENT
            break
        if config.budget and lhs > safe_rhs:
            reason = BUDGET
            break
        if k == N:
            reason = MOD9 if config.mod9 and n % 9 in MOD9_BAD else SURVIVOR
            break

        if m % 2:
            m = (3 * m + 1) // 2
            b *= 3
            f += 1
        else:
            m //= 2
            b += 1 << k
        k += 1
        steps += 1

    diagnostics = {
        "steps": steps,
        "discrepancy_points": discrepancy_points,
        "threshold_equalities": threshold_equalities,
        "coefficient_equalities": coefficient_equalities,
        "safe_budget_equalities": safe_budget_equalities,
        "raw_budget_equalities": raw_budget_equalities,
        "first_discrepancy": first_discrepancy,
        "first_equality": first_equality,
        "budget_pruned_with_discrepancy": int(
            reason == BUDGET and discrepancy_points > 0
        ),
        "budget_pruned_with_threshold_equality": int(
            reason == BUDGET and threshold_equalities > 0
        ),
    }
    return reason, diagnostics


def validate_direct(
    N: int,
    base: int,
    reasons: bytearray,
    config: Config,
    deadline: float,
) -> dict[str, object]:
    t0 = time.monotonic()
    mismatches = 0
    first_mismatches: list[dict[str, object]] = []
    direct_reason_counts = {name: 0 for name in REASON_NAMES.values()}
    totals = {
        "direct_steps": 0,
        "prefix_word_integer_discrepancies": 0,
        "threshold_equalities": 0,
        "coefficient_equalities": 0,
        "safe_budget_equalities": 0,
        "raw_budget_equalities": 0,
        "budget_pruned_with_discrepancy": 0,
        "budget_pruned_with_threshold_equality": 0,
    }
    first_discrepancy = None
    first_equality = None
    survivor_sum_mod_2_64 = 0
    survivor_xor = 0

    for idx, got in enumerate(reasons):
        if idx & 65535 == 0 and time.monotonic() > deadline:
            raise TimeoutError((config.name, "direct", N, base, idx))
        n = base + 3 + 4 * idx
        expected, diag = individual_reason(n, N, config)
        direct_reason_counts[REASON_NAMES[expected]] += 1
        totals["direct_steps"] += int(diag["steps"])
        totals["prefix_word_integer_discrepancies"] += int(
            diag["discrepancy_points"]
        )
        for key in (
            "threshold_equalities",
            "coefficient_equalities",
            "safe_budget_equalities",
            "raw_budget_equalities",
            "budget_pruned_with_discrepancy",
            "budget_pruned_with_threshold_equality",
        ):
            totals[key] += int(diag[key])
        if first_discrepancy is None and diag["first_discrepancy"] is not None:
            first_discrepancy = diag["first_discrepancy"]
        if first_equality is None and diag["first_equality"] is not None:
            first_equality = diag["first_equality"]
        # Class and direct predicates may choose different first reasons when
        # several exclusions overlap.  Exactness is equality of survivor sets.
        if (got == SURVIVOR) != (expected == SURVIVOR):
            mismatches += 1
            if len(first_mismatches) < 10:
                first_mismatches.append(
                    {
                        "n": n,
                        "class_reason": REASON_NAMES[got],
                        "direct_reason": REASON_NAMES[expected],
                    }
                )
        if expected == SURVIVOR:
            survivor_sum_mod_2_64 = (
                survivor_sum_mod_2_64 + n
            ) & ((1 << 64) - 1)
            survivor_xor ^= n

    return {
        **totals,
        "direct_reason_counts": direct_reason_counts,
        "direct_survivors": direct_reason_counts["survivor"],
        "mismatches": mismatches,
        "first_mismatches": first_mismatches,
        "first_discrepancy": first_discrepancy,
        "first_equality": first_equality,
        "survivor_sum_mod_2_64": survivor_sum_mod_2_64,
        "survivor_xor": survivor_xor,
        "seconds": time.monotonic() - t0,
    }


def aligned_corner_base(N: int) -> int:
    width = 1 << N
    low = FLOOR_T + 2  # first odd integer strictly above T
    base = ((low + width - 1) // width) * width
    assert base % width == 0
    assert base + 3 >= low and base + width - 1 <= XSTAR
    return base


def audit_full_prefix_fidelity(
    N: int, base: int, deadline: float
) -> dict[str, object]:
    """Audit every shortcut prefix, even after an exclusion has fired.

    This is intentionally separate from `validate_direct`: the latter stops at
    the first census exclusion, while this routine adversarially checks the
    statement-strength boundary on the entire N-step prefix.
    """
    domain = 1 << (N - 2)
    discrepancy_points = 0
    discrepancy_inputs = 0
    first_descent_disagreement_inputs = 0
    threshold_equalities = 0
    coefficient_equalities = 0
    safe_budget_equalities = 0
    first_discrepancy = None
    first_equality = None
    max_threshold_num = -1
    max_threshold_den = 1
    max_threshold_fixture = None
    pathmerge_uniformity_checks = 0
    pathmerge_boundary_crossings = 0
    pathmerge_endpoint_equalities = 0
    first_pathmerge_boundary = None
    steps = 0
    t0 = time.monotonic()
    for idx in range(domain):
        if idx & 65535 == 0 and time.monotonic() > deadline:
            raise TimeoutError(("full-prefix-audit", N, base, idx))
        n = base + 3 + 4 * idx
        m = n
        f = 0
        b = 0
        input_discrepancy = False
        first_word_descent = None
        first_integer_descent = None
        for k in range(1, N + 1):
            if m % 2:
                m = (3 * m + 1) // 2
                b *= 3
                f += 1
            else:
                m //= 2
                b += 1 << (k - 1)
            steps += 1
            word_descent = (1 << k) > 3**f
            integer_descent = m < n
            if word_descent:
                # From 2^k T^k(n)=3^f n+rho, integer descent is exactly
                # n > rho/(2^k-3^f).  Terras's parity bijection makes this
                # exhaustive over all initial-11 words of length N.
                carry = (1 << k) * m - 3**f * n
                denominator = (1 << k) - 3**f
                assert carry > 0 and denominator > 0
                if carry * max_threshold_den > max_threshold_num * denominator:
                    max_threshold_num = carry
                    max_threshold_den = denominator
                    max_threshold_fixture = {
                        "residue_representative": n,
                        "k": k,
                        "f": f,
                        "carry": carry,
                        "denominator": denominator,
                    }
            if k >= 2 and m % 3 == 2:
                # For every start sharing this parity word,
                # p=(2*T^k(x)-1)/3 satisfies p<x exactly when
                # alpha*x+beta<0.  Checking both global corner endpoints
                # certifies that pathmerge precedence is block-invariant.
                carry = (1 << k) * m - 3**f * n
                alpha = 2 * 3**f - 3 * (1 << k)
                beta = 2 * carry - (1 << k)
                at_low = alpha * (FLOOR_T + 2) + beta
                at_high = alpha * XSTAR + beta
                pathmerge_uniformity_checks += 1
                if at_low == 0 or at_high == 0:
                    pathmerge_endpoint_equalities += 1
                if (at_low < 0) != (at_high < 0):
                    pathmerge_boundary_crossings += 1
                    if first_pathmerge_boundary is None:
                        first_pathmerge_boundary = {
                            "residue_representative": n,
                            "k": k,
                            "f": f,
                            "carry": carry,
                            "alpha": alpha,
                            "beta": beta,
                            "at_low": at_low,
                            "at_high": at_high,
                        }
            if word_descent and first_word_descent is None:
                first_word_descent = k
            if integer_descent and first_integer_descent is None:
                first_integer_descent = k
            if word_descent != integer_descent:
                discrepancy_points += 1
                input_discrepancy = True
                if first_discrepancy is None:
                    first_discrepancy = {
                        "n": n,
                        "k": k,
                        "f": f,
                        "iterate": m,
                        "word_descent": word_descent,
                        "integer_descent": integer_descent,
                    }
            if m == n:
                threshold_equalities += 1
                if first_equality is None:
                    first_equality = {"n": n, "k": k, "f": f}
            if (1 << k) == 3**f:
                coefficient_equalities += 1
            if b * FLOOR_T == (D + 1) * 3**f:
                safe_budget_equalities += 1
        discrepancy_inputs += int(input_discrepancy)
        first_descent_disagreement_inputs += int(
            first_word_descent != first_integer_descent
        )
    return {
        "inputs": domain,
        "steps": steps,
        "discrepancy_points": discrepancy_points,
        "discrepancy_inputs": discrepancy_inputs,
        "first_descent_disagreement_inputs": first_descent_disagreement_inputs,
        "threshold_equalities": threshold_equalities,
        "coefficient_equalities": coefficient_equalities,
        "safe_budget_equalities": safe_budget_equalities,
        "first_discrepancy": first_discrepancy,
        "first_equality": first_equality,
        "max_descent_threshold_num": max_threshold_num,
        "max_descent_threshold_den": max_threshold_den,
        "max_descent_threshold_fixture": max_threshold_fixture,
        "max_descent_threshold_below_corner_low": (
            max_threshold_num < (FLOOR_T + 2) * max_threshold_den
        ),
        "pathmerge_uniformity_checks": pathmerge_uniformity_checks,
        "pathmerge_boundary_crossings": pathmerge_boundary_crossings,
        "pathmerge_endpoint_equalities": pathmerge_endpoint_equalities,
        "first_pathmerge_boundary": first_pathmerge_boundary,
        "seconds": time.monotonic() - t0,
    }


def run_band(N: int, base: int, kind: str, deadline: float) -> dict[str, object]:
    configs: dict[str, dict[str, object]] = {}
    integrated_reasons = None
    for config in CONFIGS:
        reasons, stats = classify(N, base, config, deadline)
        configs[config.name] = stats
        if config.name == "integrated":
            integrated_reasons = reasons
    assert integrated_reasons is not None
    direct = validate_direct(
        N, base, integrated_reasons, CONFIGS[-1], deadline
    )
    assert direct["mismatches"] == 0
    assert (
        direct["direct_survivors"]
        == configs["integrated"]["survivors"]
    )
    full_prefix_audit = None
    if kind == "corner":
        # This is the executable statement-strength check promised by the
        # dossier.  It is empirical support on this finite aligned band; the
        # universal implication is supplied by L588 at candidate standing.
        assert direct["prefix_word_integer_discrepancies"] == 0
        assert direct["threshold_equalities"] == 0
        assert direct["coefficient_equalities"] == 0
        assert direct["safe_budget_equalities"] == 0
        assert direct["budget_pruned_with_discrepancy"] == 0
        assert direct["budget_pruned_with_threshold_equality"] == 0
        full_prefix_audit = audit_full_prefix_fidelity(N, base, deadline)
        assert full_prefix_audit["discrepancy_points"] == 0
        assert full_prefix_audit["first_descent_disagreement_inputs"] == 0
        assert full_prefix_audit["threshold_equalities"] == 0
        assert full_prefix_audit["coefficient_equalities"] == 0
        assert full_prefix_audit["safe_budget_equalities"] == 0
        assert full_prefix_audit["max_descent_threshold_below_corner_low"]
        assert full_prefix_audit["pathmerge_boundary_crossings"] == 0
        assert full_prefix_audit["pathmerge_endpoint_equalities"] == 0

    mini = configs["miniport"]
    path = configs["pathmerge"]
    corner = configs["corner_budget"]
    integrated = configs["integrated"]
    domain = 1 << (N - 2)
    budget_increment = int(path["survivors"]) - int(corner["survivors"])
    mod9_increment = int(corner["survivors"]) - int(integrated["survivors"])
    projected_log2_class_ops = 66.7 + math.log2(
        int(integrated["nodes"]) / int(mini["nodes"])
    )
    total_excluded = domain - int(integrated["survivors"])
    door_score_total = int(integrated["nodes"]) / (3.5 * total_excluded)
    budget_predicate_evaluations = int(corner["nodes"])
    door_score_budget = (
        budget_predicate_evaluations / (3.5 * budget_increment)
        if budget_increment
        else None
    )
    return {
        "kind": kind,
        "N": N,
        "base": base,
        "first_n": base + 3,
        "last_n": base + (1 << N) - 1,
        "domain": domain,
        "configs": configs,
        "direct_integrated": direct,
        "full_prefix_audit": full_prefix_audit,
        "marginals": {
            "pathmerge_added_exclusions": int(mini["survivors"])
            - int(path["survivors"]),
            "corner_budget_added_exclusions": budget_increment,
            "mod9_added_exclusions": mod9_increment,
        },
        "price": {
            "integrated_to_miniport_node_ratio_num": int(integrated["nodes"]),
            "integrated_to_miniport_node_ratio_den": int(mini["nodes"]),
            "projected_log2_class_ops_from_recorded_66_7": projected_log2_class_ops,
            "band_total_excluded": total_excluded,
            "band_total_excluded_fraction_num": total_excluded,
            "band_total_excluded_fraction_den": domain,
            "door_bar_total_cost_ratio": door_score_total,
            "corner_budget_predicate_evaluations": budget_predicate_evaluations,
            "corner_budget_incremental_exclusions": budget_increment,
            "door_bar_corner_budget_cost_ratio": door_score_budget,
            "bar_rule": "class_ops < 3.5 * excluded inputs",
            "full_live_odd_minima_bar_denominator": FULL_LIVE_ODD_MINIMA,
            "scope_warning": "band score only; full-window fraction is not inferred",
        },
    }


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def render_report(rows: Iterable[dict[str, object]]) -> str:
    lines = [
        "# Exact bounded census probe",
        "",
        "Every listed input was enumerated. All pruning comparisons used exact "
        "integers. `mismatches` compares the class survivor set with direct "
        "shortcut-map iteration plus the same predecessor/budget predicates.",
        "",
    ]
    for row in rows:
        cfg = row["configs"]["integrated"]
        direct = row["direct_integrated"]
        marg = row["marginals"]
        price = row["price"]
        lines.extend(
            [
                f"## {row['kind']} band, N={row['N']}",
                "",
                f"- Interval representatives: {row['first_n']} through "
                f"{row['last_n']}, restricted to `n == 3 (mod 4)`; "
                f"{row['domain']} inputs.",
                f"- Integrated class nodes: {cfg['nodes']}; survivors: "
                f"{cfg['survivors']}; direct steps: {direct['direct_steps']}; "
                f"mismatches: **{direct['mismatches']}**.",
                f"- Marginal exclusions: pathmerge "
                f"{marg['pathmerge_added_exclusions']}, corner budget "
                f"{marg['corner_budget_added_exclusions']}, mod-9 "
                f"{marg['mod9_added_exclusions']}.",
                f"- Prefix word/integer discrepancy points: "
                f"{direct['prefix_word_integer_discrepancies']}; actual return "
                f"equalities: {direct['threshold_equalities']}; safe-budget "
                f"boundary equalities: {direct['safe_budget_equalities']}.",
                f"- Band-only door ratio (all integrated exclusions): "
                f"{price['door_bar_total_cost_ratio']:.9g}; corner-budget "
                f"incremental ratio: {price['door_bar_corner_budget_cost_ratio']}. "
                "A ratio below 1 passes the stated local price inequality.",
                f"- Projected class-operation exponent from the recorded "
                f"`2^66.7` baseline: "
                f"{price['projected_log2_class_ops_from_recorded_66_7']:.6f}. "
                "This is a projection, not a full-window result.",
                "",
            ]
        )
        if row["full_prefix_audit"] is not None:
            audit = row["full_prefix_audit"]
            lines.extend(
                [
                    f"- Independent full-prefix audit after ignoring all early "
                    f"cuts: {audit['steps']} prefix points, "
                    f"{audit['discrepancy_points']} word/integer discrepancies, "
                    f"{audit['first_descent_disagreement_inputs']} first-descent "
                    f"disagreements, {audit['threshold_equalities']} return "
                    f"equalities, and {audit['safe_budget_equalities']} "
                    f"safe-budget boundary equalities.",
                    f"- Exhaustive parity-word descent threshold envelope: "
                    f"{audit['max_descent_threshold_num']}/"
                    f"{audit['max_descent_threshold_den']} < "
                    f"{FLOOR_T + 2}; exact comparison result "
                    f"`{audit['max_descent_threshold_below_corner_low']}`.",
                    f"- Pathmerge block-uniformity audit: "
                    f"{audit['pathmerge_uniformity_checks']} applicable "
                    f"prefix checks, {audit['pathmerge_boundary_crossings']} "
                    f"sign crossings over the full corner interval, and "
                    f"{audit['pathmerge_endpoint_equalities']} endpoint "
                    f"equalities.",
                    "",
                ]
            )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--Ns", default="20,22,24,25")
    parser.add_argument("--corner-N", type=int, default=25)
    parser.add_argument("--timeout-seconds", type=int, default=900)
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("output"),
        help="output directory (defaults beside this driver)",
    )
    args = parser.parse_args()
    Ns = [int(x) for x in args.Ns.split(",") if x]
    if not Ns or any(N < 8 or N > 27 for N in Ns):
        raise SystemExit("bounded below-origin N range refused")
    if not 8 <= args.corner_N <= 27:
        raise SystemExit("bounded corner N range refused")
    args.out.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + args.timeout_seconds
    rows: list[dict[str, object]] = []
    for N in Ns:
        rows.append(run_band(N, 0, "below-origin", deadline))
    corner_base = aligned_corner_base(args.corner_N)
    rows.append(run_band(args.corner_N, corner_base, "corner", deadline))

    result = {
        "status": "completed exact bounded computation",
        "source_lineage": {
            "recurrence": "tracked shared_prefix_miniport; Angeltveit arXiv:2602.10466v1 Algorithm 2",
            "pathmerge_engineering": "scout commit e3e0197; this probe supplies finite-band endpoint proof checks",
            "new_component": "corner +1 budget identity and strict rational cap",
        },
        "constants": {
            "floor_T": FLOOR_T,
            "Xstar": XSTAR,
            "D": D,
            "corner_K": CORNER_K,
            "safe_budget_cap": f"{D + 1}/{FLOOR_T}",
            "mod9_bad": sorted(MOD9_BAD),
        },
        "runtime": {
            "python": platform.python_version(),
            "implementation": platform.python_implementation(),
            "timeout_seconds": args.timeout_seconds,
        },
        "scope": {
            "below_origin": "all n == 3 mod 4 below each 2^N; predicate-transcription test, not a corner-cycle theorem",
            "corner": "one complete 2^N-aligned sub-band inside the certified corner window",
            "no_sampling": True,
            "arithmetic": "Python arbitrary-precision integers; no float pruning",
        },
        "rows": rows,
    }
    result_path = args.out / "result.json"
    result_path.write_text(json.dumps(result, indent=2) + "\n")

    csv_path = args.out / "scaling.csv"
    fields = [
        "kind",
        "N",
        "base",
        "domain",
        "miniport_nodes",
        "integrated_nodes",
        "integrated_survivors",
        "mismatches",
        "pathmerge_added_exclusions",
        "corner_budget_added_exclusions",
        "mod9_added_exclusions",
        "word_integer_discrepancies",
        "threshold_equalities",
        "safe_budget_equalities",
        "projected_log2_class_ops",
        "door_bar_total_cost_ratio",
        "door_bar_corner_budget_cost_ratio",
    ]
    with csv_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    "kind": row["kind"],
                    "N": row["N"],
                    "base": row["base"],
                    "domain": row["domain"],
                    "miniport_nodes": row["configs"]["miniport"]["nodes"],
                    "integrated_nodes": row["configs"]["integrated"]["nodes"],
                    "integrated_survivors": row["configs"]["integrated"]["survivors"],
                    "mismatches": row["direct_integrated"]["mismatches"],
                    "pathmerge_added_exclusions": row["marginals"][
                        "pathmerge_added_exclusions"
                    ],
                    "corner_budget_added_exclusions": row["marginals"][
                        "corner_budget_added_exclusions"
                    ],
                    "mod9_added_exclusions": row["marginals"][
                        "mod9_added_exclusions"
                    ],
                    "word_integer_discrepancies": row["direct_integrated"][
                        "prefix_word_integer_discrepancies"
                    ],
                    "threshold_equalities": row["direct_integrated"][
                        "threshold_equalities"
                    ],
                    "safe_budget_equalities": row["direct_integrated"][
                        "safe_budget_equalities"
                    ],
                    "projected_log2_class_ops": row["price"][
                        "projected_log2_class_ops_from_recorded_66_7"
                    ],
                    "door_bar_total_cost_ratio": row["price"][
                        "door_bar_total_cost_ratio"
                    ],
                    "door_bar_corner_budget_cost_ratio": row["price"][
                        "door_bar_corner_budget_cost_ratio"
                    ],
                }
            )

    report_path = args.out / "REPORT.md"
    report_path.write_text(render_report(rows))
    sums_path = args.out / "SHA256SUMS"
    checked = (Path(__file__), result_path, csv_path, report_path)
    sums_path.write_text(
        "".join(
            f"{sha256(path)}  "
            f"{Path(os.path.relpath(path.resolve(), args.out.resolve())).as_posix()}\n"
            for path in checked
        )
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
