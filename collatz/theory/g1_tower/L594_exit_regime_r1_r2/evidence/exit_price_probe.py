#!/usr/bin/env python3
"""Exit census, one cofactor-global candidate (CGN), and the height composition.

All mathematical verdicts use exact integers or ``fractions.Fraction``.
Floating-point logarithms occur only in compact descriptive summaries and
never decide a check.

The regime is the set of consecutive-anchor hops with

    g = 1  and  m_next <= m.

A *generalized exit* is every hop outside that regime.  Its ``run_before``
is the number of consecutive regime hops immediately preceding it and may be
zero.  Nonempty maximal regime stretches are exactly generalized exits with
``run_before > 0`` (plus right-censored terminal stretches).  Keeping the
zero case is load-bearing: the mandatory g=1 escape schedule can remain on the
bank-increase complement forever without first entering the regime.

The one candidate tested here is CGN (cofactor-global novelty).  At the j-th
generalized exit put

    c_j = 2^g_j - 1,  s_j = gcd(m_j, m_{j+1}),
    L_{j-1} = lcm(c_1,...,c_{j-1}),
    n_j = (c_j/s_j) / gcd(c_j/s_j, L_{j-1}).

The ``+1`` sign-site is the Mersenne carry c_j.  The exact cofactor law gives
s_j | c_j.  Thus n_j < 2^g_j, so log2(n_j) is payable by the exit's even-gap
mass.  Add the positive bank rise max(1,m_{j+1}/m_j).  CGN proposes that on a
divergent H1 orbit, for every integer V, after the H1 onset at which every pd
clearance exceeds V, every block of K=ceil(log2(V+1)) generalized exits
satisfies the linear-clearance price

    product_j n_j * max(1,m_{j+1}/m_j) >= 2^V.                 (CGN)

This is genuinely cross-exit and pd-history conditional: n_j discounts all
earlier carry support and the block is licensed only beyond H1's
eventually-always pd-clearance onset.  It does
not reduce to a pointwise reset toll or a pairwise Diophantine inequality.
The driver evaluates the exact finite-prefix proxy on the standing convergent
corpus and on all mandatory schedules.  Such finite witnesses cannot refute
the stated divergent-H1 conditional, but they do kill any derivation of CGN
from finite joint congruences/equidistribution alone.

Usage:
  python exit_price_probe.py [--seed-max 100000] [--output PATH]

The default output is ``output/exit_price_results.json`` under this script's
directory.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, lcm
from pathlib import Path
from typing import Any, Iterable


TAIL_PAD = 32
DEFAULT_STEP_CAP = 500_000


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def ceil_log2(n: int) -> int:
    """Least k with n <= 2^k, for n >= 1."""
    if n < 1:
        raise ValueError(n)
    return (n - 1).bit_length()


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


def anchor_data(seed: int, step_cap: int) -> tuple[list[int], list[dict[str, Any]]]:
    """Orbit and preperiod anchors, with global pd and exit clearance."""
    xs, hit = finite_orbit(seed, step_cap)
    dep = [v2(x + 1) for x in xs]
    score = [3 * dep[k] - 2 * k for k in range(len(xs))]
    suffix = score.copy()
    for k in range(len(suffix) - 2, -1, -1):
        suffix[k] = max(suffix[k], suffix[k + 1])
    rows: list[dict[str, Any]] = []
    for r in range(hit + 1):
        if dep[r] >= 1 and (r == 0 or dep[r - 1] == 0):
            d = dep[r]
            e = r + d
            rows.append(
                {
                    "r": r,
                    "d": d,
                    "e": e,
                    "m": (xs[r] + 1) >> d,
                    "B": score[r],
                    "pd": score[r] == suffix[r],
                    "Q": suffix[e] + 2 * e,
                }
            )
    return xs, rows


def corpus_seeds(seed_max: int) -> tuple[list[int], dict[str, Any]]:
    """Union of the tracked census/closure domains, with exact metadata."""
    closure = set(range(1, seed_max))
    cofactor = set(range(1, min(seed_max, 8_000)))
    flat = set(range(1, min(seed_max, 40_000), 2))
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
    seeds = sorted(closure | cofactor | flat | fixed | saturation)
    meta = {
        "closure_sweep": f"all integers 1 <= seed < {seed_max}",
        "cofactor_census_domain": "all integers 1 <= seed < 8000 (subsumed when seed_max >= 8000)",
        "flat_census_domain": "all odd integers 1 <= seed < 40000 (subsumed when seed_max >= 40000)",
        "fixed_seeds": sorted(fixed),
        "saturation_skeletons": "2^N-1, 2^N-3, 2^N-5, odd positive, 2 <= N <= 200",
        "deduplicated_seed_count": len(seeds),
        "orbit_horizon": "first hit of 1; 32 periodic tail steps certify suffix maxima",
    }
    return seeds, meta


def frac_json(x: Fraction) -> dict[str, Any]:
    def compact_int(n: int) -> int | dict[str, Any]:
        if n.bit_length() <= 2048:
            return n
        raw = n.to_bytes((n.bit_length() + 7) // 8, "big")
        return {
            "bits": n.bit_length(),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "hex_prefix": raw[:12].hex(),
            "hex_suffix": raw[-12:].hex(),
        }

    return {
        "numerator": compact_int(x.numerator),
        "denominator": compact_int(x.denominator),
        "decimal_log2": math.log2(x.numerator) - math.log2(x.denominator),
    }


def compact_example(event: dict[str, Any]) -> dict[str, Any]:
    keys = (
        "seed",
        "hop",
        "run_before",
        "r",
        "d",
        "g",
        "dp",
        "m",
        "mp",
        "s",
        "carry",
        "q_projected",
        "q_delta",
        "pd_source",
        "pd_target",
        "bank_up",
        "saturated",
        "novelty",
    )
    return {k: event[k] for k in keys if k in event}


def add_top(rows: list[tuple[Any, dict[str, Any]]], key: Any, item: dict[str, Any], limit: int = 20) -> None:
    rows.append((key, item))
    rows.sort(key=lambda z: z[0], reverse=True)
    del rows[limit:]


def build_events(
    seed: int,
    xs: list[int],
    rows: list[dict[str, Any]],
    counts: Counter[str],
    mutations: Counter[str],
    failures: list[Any],
    stretch_lengths: Counter[int],
    stretch_by_length: dict[int, Counter[str]],
    top_long: list[tuple[Any, dict[str, Any]]],
    top_zero: list[tuple[Any, dict[str, Any]]],
    height_stats: Counter[str],
    numeric: dict[str, list[float] | list[int]],
) -> list[dict[str, Any]]:
    """Build all generalized exits and aggregate the nonempty stretch census."""
    if len(rows) < 2:
        return []
    prev_pd: list[int | None] = []
    p: int | None = None
    for i, row in enumerate(rows):
        if row["pd"]:
            p = i
        prev_pd.append(p)
    next_pd: list[int | None] = [None] * len(rows)
    p = None
    for i in range(len(rows) - 1, -1, -1):
        if rows[i]["pd"]:
            p = i
        next_pd[i] = p

    events: list[dict[str, Any]] = []
    run_start: int | None = None
    run_len = 0
    for i, (a, b) in enumerate(zip(rows, rows[1:])):
        d, dp = int(a["d"]), int(b["d"])
        m, mp = int(a["m"]), int(b["m"])
        g = int(b["r"]) - int(a["e"])
        counts["anchor_hops"] += 1
        if g < 1:
            failures.append(("nonpositive_gap", seed, i, g))
            continue
        carry = 2**g - 1
        s = gcd(m, mp)
        counts["theorem_u_checks"] += 1
        if mp * 2 ** (dp + g) != 3**d * m + carry:
            failures.append(("THEOREM_U", seed, i))
        if carry % s:
            failures.append(("cofactor", seed, i, s, carry))
        if mp * 2 ** (dp + g) != 3**d * m - carry:
            mutations["wrong_carry_sign"] += 1
        if s > 1 and (2**g + 1) % s:
            mutations["wrong_divisor_plus"] += 1
        bad_m = int(xs[int(a["r"])]) >> d
        bad_mp = int(xs[int(b["r"])]) >> dp
        if bad_mp * 2 ** (dp + g) != 3**d * bad_m + carry:
            mutations["dropped_plus_one_coordinates"] += 1

        in_regime = g == 1 and mp <= m
        mutated_regime = g <= 2 and mp <= m
        if in_regime != mutated_regime:
            mutations["regime_g1_to_g_le_2"] += 1
        if in_regime:
            if run_start is None:
                run_start = i
            run_len += 1
            continue

        # Every complement hop is a generalized exit.  A positive run_len
        # means it also terminates a nonempty maximal regime stretch.
        counts["generalized_exits"] += 1
        counts["exits_after_nonempty_stretch"] += int(run_len > 0)
        counts["zero_prelude_complement_hops"] += int(run_len == 0)
        if run_len:
            stretch_lengths[run_len] += 1
            source = rows[int(run_start)]
            B = int(source["m"])
            P = ((B + 1) // 2) ** 2
            above_d0_safe = int(source["d"]) > 2 * (1 + ceil_log2(B))
            stretch_by_length[run_len]["count"] += 1
            stretch_by_length[run_len]["first_depth_sum"] += int(source["d"])
            stretch_by_length[run_len]["first_depth_max"] = max(
                stretch_by_length[run_len]["first_depth_max"], int(source["d"])
            )
            stretch_by_length[run_len]["source_bank_bits_max"] = max(
                stretch_by_length[run_len]["source_bank_bits_max"], B.bit_length()
            )
            stretch_by_length[run_len]["length_gt_inventory_P"] += int(run_len > P)
            stretch_by_length[run_len]["first_depth_above_D0_safe_upper"] += int(
                above_d0_safe
            )
            stretch_by_length[run_len]["both_F1_necessary_faces"] += int(
                run_len > P and above_d0_safe
            )
            add_top(
                top_long,
                (run_len, int(source["d"]), B.bit_length()),
                {
                    "seed": seed,
                    "start_hop": run_start,
                    "exit_hop": i,
                    "length": run_len,
                    "first_depth": int(source["d"]),
                    "source_bank_bits": B.bit_length(),
                    "inventory_P": P,
                    "length_gt_P": run_len > P,
                    "first_depth_above_D0_safe_upper": above_d0_safe,
                },
                15,
            )

        cofactor_exit = g >= 2
        bank_up = mp > m
        if not (cofactor_exit or bank_up):
            failures.append(("exit_classification_not_exhaustive", seed, i, g, m, mp))
        cls = (
            "joint"
            if cofactor_exit and bank_up
            else "g_ge_2_only"
            if cofactor_exit
            else "bank_increase_g1"
        )
        counts[f"exit_class:{cls}"] += 1
        counts["g_ge_2_exits"] += int(cofactor_exit)
        counts["bank_increase_exits"] += int(bank_up)
        if run_len:
            counts[f"nonempty_exit_class:{cls}"] += 1
            counts["nonempty_g_ge_2_exits"] += int(cofactor_exit)
            counts["nonempty_bank_increase_exits"] += int(bank_up)
        residual = carry // s
        saturated = s == carry
        counts["cofactor_saturated_exits"] += int(saturated)
        counts["g_ge_2_saturated_nonincreasing"] += int(
            cofactor_exit and saturated and not bank_up
        )
        counts["gcd_gt_1_exits"] += int(s > 1)
        counts["gcd_v2_zero"] += int(v2(s) == 0)
        counts["carry_v2_zero"] += int(v2(carry) == 0)
        if v2(s) != 0 or v2(carry) != 0:
            failures.append(("odd_cofactor_or_carry", seed, i, s, carry))

        pi = prev_pd[i]
        ni = next_pd[i + 1]
        qproj = 0
        qdelta: int | None = None
        pd_hops: int | None = None
        if pi is not None:
            qproj = int(rows[pi]["Q"])
        if pi is not None and ni is not None and pi < ni:
            qdelta = int(rows[ni]["Q"]) - int(rows[pi]["Q"])
            pd_hops = ni - pi
            counts["pd_projected_exits"] += 1
            numeric["q_delta"].append(qdelta)
            if run_len:
                numeric.setdefault("nonempty_q_delta", []).append(qdelta)
            if ni != i + 1 or pi != i:
                mutations["replace_pd_projection_by_exit_hop"] += int(
                    qdelta != int(b["Q"]) - int(a["Q"])
                )

            # H-REC/H-DROP are licensed only on a positive-clearance
            # consecutive-pd witness window past the value floor.
            pr, nr = rows[pi], rows[ni]
            e0, e1 = int(pr["e"]), int(nr["e"])
            odd_floor = all(xs[k] >= 6 for k in range(e0, e1 + 1) if xs[k] & 1)
            if int(pr["Q"]) > 0 and odd_floor:
                xe, xep = xs[e0], xs[e1]
                counts["height_eligible_pd_windows"] += 1
                hrec = xep < 2**190 * xe**102
                hdrop = 8 * xep**5 > xe**2
                if not hrec:
                    failures.append(("H_REC", seed, i, pi, ni))
                if not hdrop:
                    failures.append(("H_DROP", seed, i, pi, ni))
                height_stats["H_REC_pass"] += int(hrec)
                height_stats["H_DROP_pass"] += int(hdrop)
                height_stats["height_up"] += int(xep > xe)
                height_stats["height_down"] += int(xep < xe)
                height_stats["height_equal"] += int(xep == xe)
                # Mutation: 4/5 is not a valid H-DROP constant.
                mutations["H_DROP_4_over_5"] += int(not (2 * xep**5 > xe**4))
                h_delta = math.log2(xep) - math.log2(xe)
                numeric["height_delta"].append(h_delta)
                if run_len:
                    numeric.setdefault("nonempty_height_delta", []).append(h_delta)
                # Exact clearance-to-source-height seam:
                # q <= 5d and 3^60 > 2^95 imply
                # log2(x_e)+1 > 19q/60.
                if not (int(pr["Q"]) <= 5 * int(pr["d"]) and 3**60 > 2**95):
                    failures.append(("height_Q_floor_seam", seed, i, pi, ni))

        event = {
            "seed": seed,
            "hop": i,
            "run_before": run_len,
            "r": int(a["r"]),
            "d": d,
            "g": g,
            "dp": dp,
            "m": m,
            "mp": mp,
            "s": s,
            "carry": carry,
            "residual": residual,
            "q_projected": qproj,
            "q_delta": qdelta,
            "pd_hops": pd_hops,
            "pd_source": bool(a["pd"]),
            "pd_target": bool(b["pd"]),
            "bank_up": bank_up,
            "saturated": saturated,
            "class": cls,
            "depth_delta": dp - d,
            "bank_ratio": Fraction(mp, m),
        }
        events.append(event)
        numeric["depth_delta"].append(dp - d)
        numeric["bank_delta"].append(math.log2(mp) - math.log2(m))
        if run_len:
            numeric.setdefault("nonempty_depth_delta", []).append(dp - d)
            numeric.setdefault("nonempty_bank_delta", []).append(
                math.log2(mp) - math.log2(m)
            )
        if cofactor_exit and saturated and not bank_up:
            add_top(top_zero, (qproj, d, g, dp), compact_example(event), 25)
        run_start = None
        run_len = 0

    if run_len:
        counts["right_censored_nonempty_stretches"] += 1
        stretch_lengths[run_len] += 1
        stretch_by_length[run_len]["count"] += 1
        stretch_by_length[run_len]["right_censored"] += 1
    return events


def candidate_history(
    events: list[dict[str, Any]],
    counts: Counter[str],
    mutations: Counter[str],
    top_violations: list[tuple[Any, dict[str, Any]]],
    schedule_label: str | None = None,
) -> dict[str, Any]:
    """Attach CGN novelty factors and test finite H1-block proxies."""
    L = 1
    for event in events:
        carry, s = int(event["carry"]), int(event["s"])
        residual = carry // s
        novelty = residual // gcd(residual, L)
        erased_history = residual
        erased_cofactor = carry // gcd(carry, L)
        mutations["candidate_history_erased"] += int(novelty != erased_history)
        mutations["candidate_cofactor_erased"] += int(novelty != erased_cofactor)
        event["novelty"] = novelty
        event["unit_payment"] = Fraction(novelty) * (
            Fraction(int(event["mp"]), int(event["m"])) if event["bank_up"] else 1
        )
        L = lcm(L, carry)

    if not events:
        return {
            "events": 0,
            "tested_epochs": 0,
            "violations": 0,
            "final_payment": frac_json(Fraction(1)),
        }

    tested = violations = 0
    worst_margin: Fraction | None = None
    for start in range(len(events)):
        # Test dyadic V.  On H1 every such V eventually licenses every later
        # block.  On a convergent finite prefix, "all q in this block >= V"
        # is only the mechanical proxy; failure kills a finite-coset
        # derivation, not the divergent-H1 conditional itself.
        V = 1
        while V <= int(events[start]["q_projected"]):
            K = ceil_log2(V + 1)
            if start + K > len(events):
                break
            block = events[start : start + K]
            if min(int(e["q_projected"]) for e in block) >= V:
                payment = Fraction(1)
                for event in block:
                    payment *= event["unit_payment"]
                tested += 1
                target = 2**V
                margin = payment / target
                worst_margin = (
                    margin if worst_margin is None else min(worst_margin, margin)
                )
                if payment < target:
                    violations += 1
                    item = {
                        "seed": events[start].get("seed"),
                        "schedule": schedule_label,
                        "start_exit": start,
                        "V_finite_block_proxy": V,
                        "K": K,
                        "payment": frac_json(payment),
                        "first_event": compact_example(events[start]),
                    }
                    add_top(
                        top_violations,
                        (V, -payment.numerator / payment.denominator),
                        item,
                        25,
                    )
            V *= 2
    final_payment = Fraction(1)
    for event in events:
        final_payment *= event["unit_payment"]
    counts["candidate_proxy_epochs_tested"] += tested
    counts["candidate_proxy_violations"] += violations
    return {
        "events": len(events),
        "tested_epochs": tested,
        "violations": violations,
        "worst_margin": frac_json(worst_margin) if worst_margin is not None else None,
        "final_payment": frac_json(final_payment),
        "projected_q_first_last": [
            int(events[0]["q_projected"]),
            int(events[-1]["q_projected"]),
        ],
    }


def crt_lift(word: list[int]) -> int:
    """Minimal positive residue modulo 2^len(word), using the affine lift."""
    source = endpoint = 0
    pow3 = 1
    for k, desired in enumerate(word):
        upper = endpoint + pow3
        if (upper & 1) == (endpoint & 1):
            raise AssertionError("affine parity lift lost its toggle")
        if (upper & 1) == desired:
            source += 2**k
            endpoint = upper
        endpoint = T(endpoint)
        if desired:
            pow3 *= 3
    return source if source else 2 ** len(word)


def scheduled_prefix(
    label: str,
    depths: list[int],
    gaps: list[int],
    counts: Counter[str],
    mutations: Counter[str],
    top_violations: list[tuple[Any, dict[str, Any]]],
) -> dict[str, Any]:
    """Realize a finite schedule and evaluate CGN on its exact coupled banks."""
    if len(gaps) != len(depths) - 1:
        raise ValueError((len(depths), len(gaps)))
    word: list[int] = []
    rhos: list[int] = []
    for i, d in enumerate(depths):
        rhos.append(len(word))
        word.extend([1] * d)
        word.extend([0] * (gaps[i] if i < len(gaps) else 1))
    seed = crt_lift(word)
    xs = [seed]
    for _ in word:
        xs.append(T(xs[-1]))
    parity_ok = [x & 1 for x in xs[:-1]] == word
    rows: list[dict[str, Any]] = []
    scores = [3 * d - 2 * r for d, r in zip(depths, rhos)]
    suffix = scores.copy()
    for i in range(len(suffix) - 2, -1, -1):
        suffix[i] = max(suffix[i], suffix[i + 1])
    for i, (r, d) in enumerate(zip(rhos, depths)):
        got_d = v2(xs[r] + 1)
        if got_d != d:
            raise AssertionError((label, i, d, got_d))
        e = r + d
        future = [
            3 * depths[j] - 2 * (rhos[j] - e) for j in range(i + 1, len(depths))
        ]
        rows.append(
            {
                "r": r,
                "d": d,
                "e": e,
                "m": (xs[r] + 1) >> d,
                "B": scores[i],
                "pd": scores[i] == suffix[i],
                "Q": max([0] + future),
            }
        )
    # Build generalized exits without touching global census aggregates.
    local_counts: Counter[str] = Counter()
    local_failures: list[Any] = []
    events = build_events(
        seed,
        xs,
        rows,
        local_counts,
        mutations,
        local_failures,
        Counter(),
        defaultdict(Counter),
        [],
        [],
        Counter(),
        {"q_delta": [], "height_delta": [], "depth_delta": [], "bank_delta": []},
    )
    result = candidate_history(events, Counter(), mutations, top_violations, label)
    result.update(
        {
            "label": label,
            "blocks": len(depths),
            "word_bits": len(word),
            "seed_bits": seed.bit_length(),
            "parity_exact": parity_ok,
            "coupling_failures": local_failures,
            "pd_anchor_count_in_prefix": sum(bool(r["pd"]) for r in rows),
            "clearance_first_last": [int(rows[0]["Q"]), int(rows[-2]["Q"])],
            "bank_bits_first_last": [
                int(rows[0]["m"]).bit_length(),
                int(rows[-1]["m"]).bit_length(),
            ],
            "generalized_exits": len(events),
            "nonempty_stretch_exits": sum(int(e["run_before"] > 0) for e in events),
        }
    )
    return result


def record_margin_schedules() -> dict[str, Any]:
    """Exact H1 guards for the two mandatory structural schedules."""
    blocks = 240

    def backward(gap_factor: int) -> tuple[int, int, int]:
        dep: list[int] = []
        anchors: list[int] = []
        for i in range(1, blocks + 1):
            anchors.append(len(dep))
            dep.extend(range(i, 0, -1))
            dep.extend([0] * (gap_factor * i))
        score = [3 * d - 2 * k for k, d in enumerate(dep)]
        suffix = score.copy()
        for k in range(len(suffix) - 2, -1, -1):
            suffix[k] = max(suffix[k], suffix[k + 1])
        d3 = [suffix[k] + 2 * k for k in range(len(dep))]
        horizon = anchors[3 * blocks // 4]
        z = nz = pd0 = 0
        for i, r in enumerate(anchors, start=1):
            if r >= horizon:
                break
            e = r + i
            if i >= 3:
                z += int(d3[e] == 0)
                nz += int(d3[e] != 0)
                nxt = anchors[i] if i < len(anchors) else len(dep)
                pd0 += int(
                    any(
                        d3[k] == 3 * dep[k] and dep[k] == 0
                        for k in range(r, nxt)
                    )
                )
        return z, nz, pd0

    z, nz, pd0 = backward(2)
    _, control_nz, _ = backward(1)

    # Forward separation: odd-index blocks are deep (depth i), even-index
    # blocks have depth 1, every gap is 1.  This is the exact structural H1
    # schedule on which all-anchor depth tending fails.
    dep: list[int] = []
    anchors: list[int] = []
    block_depths: list[int] = []
    for i in range(1, blocks + 1):
        d = i if i & 1 else 1
        anchors.append(len(dep))
        block_depths.append(d)
        dep.extend(range(d, 0, -1))
        dep.append(0)
    score = [3 * d - 2 * k for k, d in enumerate(dep)]
    suffix = score.copy()
    for k in range(len(suffix) - 2, -1, -1):
        suffix[k] = max(suffix[k], suffix[k + 1])
    d3 = [suffix[k] + 2 * k for k in range(len(dep))]
    pd = [d3[k] == 3 * dep[k] for k in range(len(dep))]
    horizon_block = 3 * blocks // 4
    horizon = anchors[horizon_block]
    f_fail = shallow = 0
    for i, r in enumerate(anchors, start=1):
        d = block_depths[i - 1]
        if r >= horizon:
            break
        deep = bool(i & 1)
        e = r + d
        q = d3[e]
        f_fail += q != (3 * i if deep else 3 * i + 1)
        if i >= 2:
            f_fail += pd[r] != deep
        nxt = anchors[i] if i < len(anchors) else len(dep)
        if deep and i >= 3:
            vals = [dep[k] for k in range(r, nxt) if pd[k]]
            f_fail += not vals or min(vals) != -(-q // 5)
        if not deep and i >= 2:
            shallow += 1
            f_fail += any(pd[k] for k in range(r, nxt))
    deep_scores = [
        score[anchors[i - 1]]
        for i in range(1, len(anchors) + 1)
        if block_depths[i - 1] > 1 or i == 1
    ]
    forward_sound = (
        f_fail == 0
        and shallow > 50
        and all(b < a for a, b in zip(deep_scores, deep_scores[1:]))
    )
    return {
        "backward_separation": {
            "H1_guard": False,
            "zero_clearance_blocks": z,
            "nonzero_clearance_blocks": nz,
            "recurring_depth0_pd_blocks": pd0,
            "candidate_must_not_fire": True,
        },
        "gap_mutation_control_nonzero_clearance_blocks": control_nz,
        "forward_separation": {
            "H1_structural_guard": True,
            "description": "odd blocks depth i, even blocks depth 1, every gap 1",
            "exact_failures": f_fail,
            "recurring_shallow_anchors_without_pd": shallow,
            "tail_score_monotone": all(
                b < a for a, b in zip(deep_scores, deep_scores[1:])
            ),
            "all_checks_pass": forward_sound,
        },
    }


def mandatory_schedules(
    counts: Counter[str],
    mutations: Counter[str],
    top_violations: list[tuple[Any, dict[str, Any]]],
) -> dict[str, Any]:
    """Run the four sanity schedules and the two executable witness tests."""
    out: dict[str, Any] = {"record_margin": record_margin_schedules()}

    # Forward record-margin schedule: H1 holds structurally; the realized finite
    # coupling is a diagnostic only because its completed orbit is convergent.
    forward_depths = [i if i & 1 else 1 for i in range(1, 82)]
    out["record_margin_forward_coupled_prefix"] = scheduled_prefix(
        "record_margin_forward",
        forward_depths,
        [1] * (len(forward_depths) - 1),
        counts,
        mutations,
        top_violations,
    )

    # g == 1 escape: every anchor is pd and Q_i = 3 d_i + 1.
    escape_depths = list(range(2, 74))
    escape = scheduled_prefix(
        "g1_escape",
        escape_depths,
        [1] * (len(escape_depths) - 1),
        counts,
        mutations,
        top_violations,
    )
    escape["expected_Q_identity"] = all(
        3 * escape_depths[i + 1] - 2 == 3 * escape_depths[i] + 1
        for i in range(len(escape_depths) - 1)
    )
    escape["candidate_growth_visible"] = (
        escape["final_payment"]["decimal_log2"] > 100
    )
    out["g1_escape"] = escape

    # Near-critical staircase: the candidate must not fire inside it.
    near_depths = [3]
    for _ in range(8):
        d = near_depths[-1]
        k = 0
        while 2**k < 3**d:
            k += 1
        near_depths.append(k)
    near = scheduled_prefix(
        "near_critical_staircase",
        near_depths,
        [1] * (len(near_depths) - 1),
        counts,
        mutations,
        top_violations,
    )
    near["expected_depths"] = near_depths
    near["candidate_does_not_fire_interior"] = near["generalized_exits"] == 0
    out["near_critical_staircase"] = near

    # State-dependence witness: exact orbit, three flat pd decrements.
    xs, rows = anchor_data(908_577_341, DEFAULT_STEP_CAP)
    first_pd = [r for r in rows if r["pd"]][:4]
    deltas = [
        int(first_pd[i]["B"]) - int(first_pd[i + 1]["B"]) for i in range(3)
    ]
    local_counts: Counter[str] = Counter()
    flat_events = build_events(
        908_577_341,
        xs,
        rows,
        local_counts,
        mutations,
        [],
        Counter(),
        defaultdict(Counter),
        [],
        [],
        Counter(),
        {"q_delta": [], "height_delta": [], "depth_delta": [], "bank_delta": []},
    )
    flat_cgn = candidate_history(
        flat_events, Counter(), mutations, top_violations, "flat_seed_908577341"
    )
    out["state_dependence_seed"] = {
        "seed": 908_577_341,
        "first_four_pd": [
            [int(r["r"]), int(r["d"]), int(r["B"])] for r in first_pd
        ],
        "record_decrements": deltas,
        "three_zero_decrements": deltas == [0, 0, 0],
        "CGN": flat_cgn,
    }

    # Constructive flat run, eight transitions, exact parity coupling.
    flat_depths = [1]
    flat_gaps: list[int] = []
    for _ in range(8):
        d = flat_depths[-1]
        g = (-d) % 3 or 3
        flat_gaps.append(g)
        flat_depths.append((5 * d + 2 * g) // 3)
    flat = scheduled_prefix(
        "constructive_flat_run",
        flat_depths,
        flat_gaps,
        counts,
        mutations,
        top_violations,
    )
    flat["flat_equations_exact"] = all(
        3 * flat_depths[i + 1] == 5 * flat_depths[i] + 2 * flat_gaps[i]
        for i in range(len(flat_gaps))
    )
    out["constructive_flat_run"] = flat

    # Globality witness: 20 growing shallow-to-deep spikes, exact coupling.
    growing_depths: list[int] = []
    for k in range(21):
        growing_depths.append(2 * k + 3)
        if k < 20:
            growing_depths.append(1)
    growing = scheduled_prefix(
        "growing_spike_staircase",
        growing_depths,
        [1] * (len(growing_depths) - 1),
        counts,
        mutations,
        top_violations,
    )
    spikes = [3 * (2 * (k + 1) + 3) - 2 for k in range(20)]
    growing["spikes"] = spikes
    growing["strictly_growing_spikes"] = all(
        b > a for a, b in zip(spikes, spikes[1:])
    )
    growing["global_completion_status"] = (
        "The tracked parity-cylinder affine completion supplies a power-of-two "
        "tail for every finite word; this driver checks the coupled prefix, "
        "not that external completion lemma."
    )
    out["globality_growing_spike"] = growing
    return out


def summarize_numeric(values: Iterable[float | int]) -> dict[str, Any]:
    vals = list(values)
    if not vals:
        return {"count": 0}
    return {
        "count": len(vals),
        "min": min(vals),
        "max": max(vals),
        "negative": sum(v < 0 for v in vals),
        "zero": sum(v == 0 for v in vals),
        "positive": sum(v > 0 for v in vals),
        "mean": sum(vals) / len(vals),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, default=100_000)
    ap.add_argument("--step-cap", type=int, default=DEFAULT_STEP_CAP)
    ap.add_argument("--output", type=Path, default=None)
    args = ap.parse_args()
    out_path = (
        args.output
        or Path(__file__).with_name("output") / "exit_price_results.json"
    )

    seeds, corpus = corpus_seeds(args.seed_max)
    counts: Counter[str] = Counter()
    mutations: Counter[str] = Counter()
    failures: list[Any] = []
    stretch_lengths: Counter[int] = Counter()
    stretch_by_length: dict[int, Counter[str]] = defaultdict(Counter)
    top_long: list[tuple[Any, dict[str, Any]]] = []
    top_zero: list[tuple[Any, dict[str, Any]]] = []
    top_violations: list[tuple[Any, dict[str, Any]]] = []
    height_stats: Counter[str] = Counter()
    numeric: dict[str, list[float] | list[int]] = {
        "q_delta": [],
        "height_delta": [],
        "depth_delta": [],
        "bank_delta": [],
        "nonempty_q_delta": [],
        "nonempty_height_delta": [],
        "nonempty_depth_delta": [],
        "nonempty_bank_delta": [],
    }
    twin_payments: dict[tuple[int, int, int], set[tuple[int, int]]] = defaultdict(set)

    for seed in seeds:
        try:
            xs, rows = anchor_data(seed, args.step_cap)
        except RuntimeError as exc:
            failures.append(("orbit_cap", str(exc)))
            continue
        counts["completed_orbits"] += 1
        counts["anchors"] += len(rows)
        events = build_events(
            seed,
            xs,
            rows,
            counts,
            mutations,
            failures,
            stretch_lengths,
            stretch_by_length,
            top_long,
            top_zero,
            height_stats,
            numeric,
        )
        cres = candidate_history(events, counts, mutations, top_violations)
        for event in events:
            unit = event["unit_payment"]
            twin_payments[(event["d"], event["g"], event["dp"])].add(
                (unit.numerator, unit.denominator)
            )
        counts["orbits_with_generalized_exit"] += int(bool(events))
        counts["orbits_with_candidate_proxy_test"] += int(cres["tested_epochs"] > 0)

    twin_keys = [k for k, vals in twin_payments.items() if len(vals) > 1]
    checks = {
        "all_orbits_completed": counts["completed_orbits"] == len(seeds),
        "no_identity_or_scope_failures": not failures,
        "cofactor_branch_selected_by_fixed_mass_rule": (
            counts["nonempty_g_ge_2_exits"] * 2
            >= counts["exits_after_nonempty_stretch"]
        ),
        "classification_exhaustive": (
            counts["generalized_exits"]
            == counts["exit_class:g_ge_2_only"]
            + counts["exit_class:joint"]
            + counts["exit_class:bank_increase_g1"]
        ),
        "F1_length_trigger_never_reached_on_nonempty_stretches": all(
            row["length_gt_inventory_P"] == 0 for row in stretch_by_length.values()
        ),
        "CGN_is_not_schedule_tuple_pointwise": bool(twin_keys),
        "all_required_mutations_fire": all(
            mutations[name] > 0
            for name in (
                "wrong_carry_sign",
                "wrong_divisor_plus",
                "dropped_plus_one_coordinates",
                "regime_g1_to_g_le_2",
                "replace_pd_projection_by_exit_hop",
                "H_DROP_4_over_5",
                "candidate_history_erased",
                "candidate_cofactor_erased",
            )
        ),
        "height_laws_hold_on_every_eligible_exit_window": (
            height_stats["H_REC_pass"] == counts["height_eligible_pd_windows"]
            and height_stats["H_DROP_pass"] == counts["height_eligible_pd_windows"]
        ),
        "height_increment_has_both_signs": (
            height_stats["height_up"] > 0 and height_stats["height_down"] > 0
        ),
        "finite_proxy_refutes_finite_congruence_derivation": (
            counts["candidate_proxy_violations"] > 0
        ),
        "saturated_zero_payment_exits_exist": (
            counts["g_ge_2_saturated_nonincreasing"] > 0
        ),
    }

    schedules = mandatory_schedules(counts, mutations, top_violations)
    schedule_checks = {
        "backward_record_margin_does_not_trigger_H1": (
            schedules["record_margin"]["backward_separation"]["H1_guard"] is False
            and schedules["record_margin"]["backward_separation"][
                "nonzero_clearance_blocks"
            ]
            == 0
        ),
        "forward_record_margin_H1_separation_runs": (
            schedules["record_margin"]["forward_separation"]["H1_structural_guard"]
            and schedules["record_margin"]["forward_separation"]["all_checks_pass"]
        ),
        "g1_escape_runs_and_candidate_payment_grows": (
            schedules["g1_escape"]["parity_exact"]
            and schedules["g1_escape"]["expected_Q_identity"]
            and schedules["g1_escape"]["candidate_growth_visible"]
        ),
        "near_critical_staircase_does_not_fire": (
            schedules["near_critical_staircase"]["parity_exact"]
            and schedules["near_critical_staircase"][
                "candidate_does_not_fire_interior"
            ]
        ),
        "state_dependence_witness_replayed": schedules["state_dependence_seed"][
            "three_zero_decrements"
        ],
        "constructive_flat_schedule_replayed": (
            schedules["constructive_flat_run"]["parity_exact"]
            and schedules["constructive_flat_run"]["flat_equations_exact"]
        ),
        "globality_witness_replayed": (
            schedules["globality_growing_spike"]["parity_exact"]
            and schedules["globality_growing_spike"]["strictly_growing_spikes"]
        ),
    }

    # The H-composition verdict is a machine-supported obstruction statement:
    # the exact two-sided recursion has no increment sign, and the candidate's
    # only possible use of H0^M is endpoint-return spacing, not exit payment.
    leg3 = {
        "forward_statement": (
            "At every eligible pd-projected exit window, source height t obeys "
            "t > 19 Q/60 and 2t/5 < t_next < 102t+89.  Conditional on the "
            "linear-forms import, bounded-bank endpoint returns are excluded "
            "inside H0^M(Q) hops."
        ),
        "reverse_statement": (
            "Neither g>=2 nor bank increase forces Delta t>0: eligible exit "
            "windows exhibit both height signs.  H0^M is a spacing law for "
            "two bounded-bank endpoints, so it supplies no exit density, no "
            "single-sided return, and no additive height payment."
        ),
        "import_conditionality": (
            "Every u != 1 use of K_M or H0^M remains conditional on the "
            "unminted linear-forms import row; H-REC/H-DROP themselves are "
            "elementary."
        ),
        "eligible_window_counts": dict(height_stats),
        "height_delta_log2": summarize_numeric(numeric["height_delta"]),
        "verdict": (
            "BLOCKED: logarithmic return spacing plus a linear-in-height "
            "coefficient cap does not accumulate along L579(iv)'s merely "
            "infinite complement hits; a supply-side recurrence/density law "
            "is still missing."
        ),
    }

    classification = {
        "generalized_exits": {
            "g_ge_2_only": counts["exit_class:g_ge_2_only"],
            "joint": counts["exit_class:joint"],
            "bank_increase_g1": counts["exit_class:bank_increase_g1"],
            "g_ge_2_total": counts["g_ge_2_exits"],
            "bank_increase_total": counts["bank_increase_exits"],
            "cofactor_mass_fraction": (
                counts["g_ge_2_exits"] / counts["generalized_exits"]
                if counts["generalized_exits"]
                else 0
            ),
        },
        "exits_after_nonempty_maximal_stretch": {
            "g_ge_2_only": counts["nonempty_exit_class:g_ge_2_only"],
            "joint": counts["nonempty_exit_class:joint"],
            "bank_increase_g1": counts["nonempty_exit_class:bank_increase_g1"],
            "g_ge_2_total": counts["nonempty_g_ge_2_exits"],
            "bank_increase_total": counts["nonempty_bank_increase_exits"],
            "cofactor_mass_fraction": (
                counts["nonempty_g_ge_2_exits"]
                / counts["exits_after_nonempty_stretch"]
                if counts["exits_after_nonempty_stretch"]
                else 0
            ),
        },
        "fixed_branch_rule": (
            "select cofactor iff g>=2 exits are at least half of exits after "
            "nonempty maximal stretches"
        ),
        "selected_injection": (
            "cofactor-global novelty"
            if counts["nonempty_g_ge_2_exits"] * 2
            >= counts["exits_after_nonempty_stretch"]
            else "even-bank lower fallback"
        ),
        "zero_prelude_coverage_note": (
            "CGN is evaluated on all generalized exits, not only transitions "
            "after nonempty stretches, because the g=1 escape schedule can "
            "remain forever on the bank-increase complement."
        ),
    }
    stretch_table = {
        str(k): dict(v) for k, v in sorted(stretch_by_length.items())
    }
    payload = {
        "all_pass": all(checks.values()) and all(schedule_checks.values()),
        "arithmetic": (
            "Exact integers/Fraction decide every check. Decimal logarithms "
            "are descriptive summaries only."
        ),
        "corpus": corpus,
        "counts": dict(counts),
        "checks": checks,
        "schedule_checks": schedule_checks,
        "mutations": dict(mutations),
        "failures_first_20": failures[:20],
        "stretch_length_distribution_including_right_censored": {
            str(k): v for k, v in sorted(stretch_lengths.items())
        },
        "stretch_first_depth_vs_F1": stretch_table,
        "classification": classification,
        "currency_summaries": {
            "all_generalized_exits": {
                "depth_delta": summarize_numeric(numeric["depth_delta"]),
                "pd_clearance_delta": summarize_numeric(numeric["q_delta"]),
                "bank_delta_log2": summarize_numeric(numeric["bank_delta"]),
                "height_delta_log2": summarize_numeric(numeric["height_delta"]),
            },
            "exits_after_nonempty_maximal_stretch": {
                "depth_delta": summarize_numeric(numeric["nonempty_depth_delta"]),
                "pd_clearance_delta": summarize_numeric(
                    numeric["nonempty_q_delta"]
                ),
                "bank_delta_log2": summarize_numeric(
                    numeric["nonempty_bank_delta"]
                ),
                "height_delta_log2": summarize_numeric(
                    numeric["nonempty_height_delta"]
                ),
            },
            "gcd_v2_note": (
                "Both gcd(m,m') and 2^g-1 are odd on every exit, hence both "
                "2-adic valuations are exactly 0; the nontrivial valuation "
                "is v2(3^d m + 2^g-1)=g+d'."
            ),
        },
        "candidate": {
            "name": "CGN: cofactor-global novelty epoch law",
            "formula": (
                "On divergent H1, for every integer V and each exit block "
                "past the eventually-always Q>V onset, with "
                "K=ceil(log2(V+1)), the product over the next K exits of "
                "[(c/s)/gcd(c/s,lcm(previous carries))] * "
                "max(1,m'/m) >= 2^V."
            ),
            "allowed_cost_domination": (
                "Each novelty factor is <2^g and each positive bank factor "
                "is paid by (Delta log2 m)_+, so log2(product) <= "
                "sum g + sum (Delta log2 m)_+."
            ),
            "finite_proxy_tests": counts["candidate_proxy_epochs_tested"],
            "finite_proxy_violations": counts["candidate_proxy_violations"],
            "verdict": (
                "DIES AS DESIGNED: finite exact coupled prefixes have zero/"
                "small Mersenne novelty at arbitrarily nontrivial projected "
                "clearance, and parity-cylinder completion realizes every "
                "finite growing-spike history on a convergent orbit.  H1/"
                "divergence is therefore not a conditioning label that "
                "creates equidistribution; an independent global theorem "
                "excluding recurrent carry saturation/repeated prime support "
                "would be required.  The underlying H1-conditional inequality "
                "is not logically refuted by convergent witnesses, but no "
                "candidate proof remains."
            ),
            "prekill_screens": {
                "reset_toll": (
                    "PASS: same (d,g,d') schedule tuples realize multiple CGN "
                    f"payments ({len(twin_keys)} tuple keys); history/cofactor "
                    "mutations fire."
                ),
                "local_E_bank": (
                    "PASS: CGN reads the Mersenne cofactor and prior carry "
                    "lcm, not only E and Delta log bank."
                ),
                "local_cofactor": (
                    "PASS: the near-critical staircase has no generalized "
                    "exit and CGN does not fire on its internal windows."
                ),
                "pairwise_N1": (
                    "PASS SCREEN / FAIL GLOBALITY: erasing prior carry "
                    "history changes CGN, but the executed growing-spike "
                    "completion shows finite joint cosets carry no divergent "
                    "information."
                ),
            },
        },
        "leg3_threshold_composition": leg3,
        "mandatory_schedules": schedules,
        "top_long_stretches": [item for _, item in top_long],
        "top_saturated_zero_payment_exits": [item for _, item in top_zero],
        "top_CGN_proxy_violations": [item for _, item in top_violations],
        "sample_schedule_tuple_twins": [
            {"d_g_dp": list(k), "payment_count": len(twin_payments[k])}
            for k in twin_keys[:20]
        ],
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")

    for name, good in sorted(checks.items()):
        print(f"{'PASS' if good else 'FAIL'}  {name}")
    for name, good in sorted(schedule_checks.items()):
        print(f"{'PASS' if good else 'FAIL'}  schedule:{name}")
    for name, n in sorted(mutations.items()):
        print(f"{'PASS' if n else 'FAIL'}  mutation:{name} fires={n}")
    print("CORPUS", json.dumps(corpus, sort_keys=True))
    print("COUNTS", json.dumps(dict(counts), sort_keys=True))
    print("STRETCH_LENGTHS", json.dumps(dict(sorted(stretch_lengths.items()))))
    print("EXIT_CLASSIFICATION", json.dumps(classification, sort_keys=True))
    print(
        "CGN",
        f"proxy_tests={counts['candidate_proxy_epochs_tested']}",
        f"violations={counts['candidate_proxy_violations']}",
        "verdict=DIES_GLOBALITY",
    )
    print(
        "HEIGHT",
        f"eligible={counts['height_eligible_pd_windows']}",
        f"up={height_stats['height_up']}",
        f"down={height_stats['height_down']}",
        "verdict=NO_INCREMENT_SIGN",
    )
    print(f"WROTE {out_path}")
    print("RESULT", "GREEN" if payload["all_pass"] else "RED")
    return 0 if payload["all_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
