#!/usr/bin/env python3
"""Exact evidence for the endpoint bridge-height partial law.

Mathematical decisions use integers only.  The real logarithmic lower bound is
an imported theorem and is not sampled as if sampling could verify it.  This
driver checks:

* arbitrary-hop endpoint bridge identities and telescope brackets;
* the u=1 exact-power consequence of L328;
* the multi-pd coefficient cap and minimum-window floor;
* required saturation skeletons through N=200;
* reversed-carry, dropped-+1, fake-import, and shuffled-ladder mutations;
* exact abstract budget countermodels exposing max-height nonuniformity;
* both record-margin schedules and the g=1 escape realizer;
* the tending-vs-unbounded H2 overlap schedules.

Phase A of the law consumes the import row (L591) at its interface C1, so
this driver re-runs L591's evidence/main.py as a subprocess and gates on
its exit code: the row's own checks (manifest pins, specialization
algebra, degeneracy exclusions, negative controls) execute live on every
run, and nothing is read back from a previously written summary -- a gate
over cached bytes would certify nothing.  The subprocess is chosen over
copying L591's constants into assets/ here because this leg consumes no
numerical value from the row's results, only the fact that its checks
pass; a copied constant would be a self-comparison, not a check of the
row.  --import-driver names the row's driver (default: the in-repo
sibling path); its fresh results land under this leg's output/.
--output defaults to output/results.json beside this file.
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
from pathlib import Path


HORIZON_PAD = 400
MAX_STEPS = 400_000
MAX_PAIR_HOPS = 10
LOW_BANK = 65
ESCAPE_BLOCKS = 72
RECORD_BLOCKS = 240


def v2(n: int) -> int:
    if n == 0:
        raise ValueError("v2(0)")
    n = abs(n)
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def finite_orbit(seed: int) -> tuple[list[int], int]:
    """Return orbit plus a periodic pad; lim is one past the first 1."""
    xs = [seed]
    while xs[-1] != 1 and len(xs) < MAX_STEPS:
        xs.append(T(xs[-1]))
    if xs[-1] != 1:
        raise AssertionError(f"orbit budget exceeded at seed {seed}")
    lim = len(xs)
    for _ in range(HORIZON_PAD):
        xs.append(T(xs[-1]))
    return xs, lim


def cases() -> list[tuple[str, int]]:
    out = [(f"seed:{s}", s) for s in range(1, 1000, 2)]
    out += [
        ("ord:27", 27), ("ord:703", 703), ("ord:26623", 26623),
        ("ord:670617279", 670617279),
        ("mers:2^61-1", 2**61 - 1), ("mers:2^89-1", 2**89 - 1),
        ("mers:2^101-1", 2**101 - 1), ("mers:2^127-1", 2**127 - 1),
    ]
    for n in range(2, 201):
        for off in (1, 3, 5):
            x = 2**n - off
            if x >= 1 and x & 1:
                out.append((f"sat:2^{n}-{off}", x))
    return out


def suffix_data(xs: list[int]) -> tuple[list[int], list[int], list[bool]]:
    dep = [v2(x + 1) for x in xs]
    score = [3 * dep[k] - 2 * k for k in range(len(xs))]
    suf = score.copy()
    for k in range(len(xs) - 2, -1, -1):
        suf[k] = max(suf[k], suf[k + 1])
    d3 = [suf[k] + 2 * k for k in range(len(xs))]
    pd = [score[k] == suf[k] for k in range(len(xs))]
    return dep, d3, pd


def anchors_of(dep: list[int]) -> list[int]:
    return [
        k for k in range(len(dep))
        if dep[k] >= 1 and (k == 0 or dep[k - 1] == 0)
    ]


def bridge(xs: list[int], dep: list[int],
           anchors: list[int], i: int, j: int) -> dict[str, object]:
    """Exact L580 bridge data for anchor indices i<j."""
    rs = anchors[i:j + 1]
    H = j - i
    ds = [dep[r] for r in rs]
    gs = [rs[k + 1] - (rs[k] + ds[k]) for k in range(H)]
    if not all(g >= 1 for g in gs):
        raise AssertionError("nonpositive even gap")
    A = [0]
    for k in range(H):
        A.append(A[-1] + ds[k + 1] + gs[k])
    O = sum(ds[:H])
    N = rs[-1] - rs[0]
    nu = N + ds[-1] - ds[0]
    if nu != A[-1]:
        raise AssertionError("nu/A mismatch")
    m0 = (xs[rs[0]] + 1) >> ds[0]
    mW = (xs[rs[-1]] + 1) >> ds[-1]
    carry_terms = []
    for k in range(H):
        D_next = sum(ds[k + 1:H])
        carry_terms.append((2**gs[k] - 1) * 2**A[k] * 3**D_next)
    carry = sum(carry_terms)
    lhs = 2**nu * mW
    base = 3**O * m0
    X = min(xs[r] for r in rs[1:])
    ladder = [gs[0]]
    for k in range(1, H):
        ladder.extend((A[k], A[k] + gs[k]))
    ladder.append(A[H])
    return {
        "H": H, "N": N, "O": O, "nu": nu, "m0": m0, "mW": mW,
        "carry": carry, "carry_terms": carry_terms, "lhs": lhs,
        "base": base, "X": X, "A": A, "ds": ds, "gs": gs,
        "ladder": ladder, "r0": rs[0], "rW": rs[-1],
    }


def exact_real_C_bound_is_vacuous_here(X: int) -> bool:
    """Certify X < 2^C_floor < (eB)^C_M without building 2^C_floor.

    On u!=1 with odd bounded endpoints, M>=3.  Thus
      C_M > 16*(7/5)*30^6*3^4.
    Also eB>2 and (14427/10000)H>1.
    """
    k3_lower = (7 * 30**6 * 3**4) // 5
    c_floor = 16 * k3_lower
    return X.bit_length() <= c_floor


def u1_bound_exact(X: int, H: int, O: int) -> bool:
    # X < 520 H O^(133/10), raised to the tenth power.
    return X**10 < (520 * H) ** 10 * O**133


def log_cap_153_exact(B: int, xes: list[int], J: int) -> bool:
    """B < 153 sum_i(log2 xe_i+1)+134J, exactly."""
    exponent = B - 287 * J
    if exponent <= 0:
        return True
    product = math.prod(xes)
    return 2**exponent < product**153


def floor_2_over_5_exact(X: int, min_xe: int) -> bool:
    # X > 2^((2/5)(log2 xe+1)-1) iff 8 X^5 > xe^2.
    return 8 * X**5 > min_xe**2


def record_margin_checks() -> dict[str, object]:
    """Rebuild both structural record-margin schedules in exact integers."""

    def build(gap_factor: int) -> tuple[list[int], list[int]]:
        depths: list[int] = []
        anchors: list[int] = []
        for i in range(1, RECORD_BLOCKS + 1):
            anchors.append(len(depths))
            depths.extend(range(i, 0, -1))
            depths.extend([0] * (gap_factor * i))
        return depths, anchors

    def analyse(gap_factor: int) -> dict[str, int | bool]:
        depths, anchors = build(gap_factor)
        score = [3 * d - 2 * k for k, d in enumerate(depths)]
        suf = score.copy()
        for k in range(len(suf) - 2, -1, -1):
            suf[k] = max(suf[k], suf[k + 1])
        d3 = [suf[k] + 2 * k for k in range(len(suf))]
        pd = [d3[k] == 3 * depths[k] for k in range(len(suf))]
        horizon_block = 3 * RECORD_BLOCKS // 4
        horizon = anchors[horizon_block]
        structural = all(
            depths[k + 1] == depths[k] - 1
            for k in range(len(depths) - 1) if depths[k] >= 1
        )
        zero_q = nonzero_q = recurring = 0
        for i, r in enumerate(anchors, start=1):
            if r >= horizon:
                break
            e = r + i
            if i >= 3:
                if d3[e] == 0:
                    zero_q += 1
                else:
                    nonzero_q += 1
                nxt = anchors[i] if i < len(anchors) else len(depths)
                recurring += int(any(
                    pd[k] and depths[k] == 0 for k in range(r, nxt)
                ))
        return {
            "structural": structural, "zero_q": zero_q,
            "nonzero_q": nonzero_q, "recurring_depth0_pd_blocks": recurring,
        }

    first = analyse(2)
    first_control = analyse(1)

    # Forward separation: deep odd-index blocks alternate with depth-1 blocks.
    depths: list[int] = []
    anchors: list[int] = []
    block_depths: list[int] = []
    for i in range(1, RECORD_BLOCKS + 1):
        d = i if i & 1 else 1
        anchors.append(len(depths))
        block_depths.append(d)
        depths.extend(range(d, 0, -1))
        depths.append(0)
    score = [3 * d - 2 * k for k, d in enumerate(depths)]
    suf = score.copy()
    for k in range(len(suf) - 2, -1, -1):
        suf[k] = max(suf[k], suf[k + 1])
    d3 = [suf[k] + 2 * k for k in range(len(suf))]
    pd = [d3[k] == 3 * depths[k] for k in range(len(suf))]
    horizon_block = 3 * RECORD_BLOCKS // 4
    forward_fail = 0
    shallow_anchors = 0
    for i, r in enumerate(anchors, start=1):
        if i > horizon_block:
            break
        d = block_depths[i - 1]
        deep = bool(i & 1)
        e = r + d
        q = d3[e]
        predicted = 3 * i if deep else 3 * i + 1
        forward_fail += q != predicted
        if i >= 2:
            forward_fail += pd[r] != deep
        nxt = anchors[i] if i < len(anchors) else len(depths)
        if deep and i >= 3:
            vals = [depths[k] for k in range(r, nxt) if pd[k]]
            forward_fail += not vals or min(vals) != -(-q // 5)
        if not deep and i >= 2:
            shallow_anchors += 1
            forward_fail += any(pd[k] for k in range(r, nxt))

    checks = {
        "backward_structural": bool(first["structural"]),
        "backward_clearance_vanishes": (
            int(first["zero_q"]) > 100 and int(first["nonzero_q"]) == 0
        ),
        "backward_depth0_pd_recurs": (
            first["recurring_depth0_pd_blocks"] == first["zero_q"]
        ),
        "backward_gap_mutation_differs": int(first_control["nonzero_q"]) > 0,
        "forward_H1_depths_but_shallow_anchors": (
            forward_fail == 0 and shallow_anchors > 50
        ),
    }
    return {
        "checks": checks, "backward": first,
        "backward_control": first_control,
        "forward_failures": forward_fail,
        "forward_shallow_anchors": shallow_anchors,
    }


def escape_schedule() -> dict[str, object]:
    """Exact parity-word realizer for g_i=1, d_i=i+2."""
    word: list[int] = []
    anchors: list[int] = []
    depths: list[int] = []
    for n in range(ESCAPE_BLOCKS):
        d = n + 2
        anchors.append(len(word))
        depths.append(d)
        word.extend([1] * d)
        word.append(0)

    src = endpoint = odd_count = 0
    for length, desired in enumerate(word):
        upper = endpoint + 3**odd_count
        if (upper % 2 == desired) == (endpoint % 2 == desired):
            raise AssertionError("parity lift failed")
        if upper % 2 == desired:
            src += 2**length
            endpoint = upper
        endpoint = T(endpoint)
        odd_count += desired

    xs = [src]
    for _ in word:
        xs.append(T(xs[-1]))
    ledger_fail = 0
    bank_bits = []
    cap_fail = 0
    for n in range(ESCAPE_BLOCKS - 1):
        r, rp = anchors[n], anchors[n + 1]
        d, dp = depths[n], depths[n + 1]
        m = (xs[r] + 1) >> d
        mp = (xs[rp] + 1) >> dp
        bank_bits.append(m.bit_length())
        carry = 2**1 - 1
        ledger_fail += 2**(1 + dp) * mp != 3**d * m + carry
        ledger_fail += not (carry > 0 and carry & 1)
        ledger_fail += 3 * dp - 2 != 3 * d + 1
        xe = xs[r + d]
        t_bit = xe.bit_length()
        # tau=1 is far below the L578 packing cap.
        cap_fail += 1 > 90 * t_bit + 80
    return {
        "blocks": ESCAPE_BLOCKS, "ledger_failures": ledger_fail,
        "budget_failures": cap_fail,
        "bank_bits_first": bank_bits[0], "bank_bits_last": bank_bits[-1],
        "growth_visible": bank_bits[-1] > bank_bits[0] + 100,
    }


def budget_countermodels() -> dict[str, object]:
    """Standing-budget tuples with fixed t_min,H and unbounded t_max,B."""
    rows = []
    checks = []
    for T0 in (20, 50, 100):
        previous_B = 0
        # Large enough to expose three orders of separation while keeping the
        # explicit exact powers cheap to reconstruct during audit.
        for R in (10**3, 10**4, 10**5):
            ts = [T0, R]
            xes = [2**(t - 1) for t in ts]
            Es = [(3 * t - 1) // 5 for t in ts]  # strictly < 3t/5
            Xs = [xe // 2**E for xe, E in zip(xes, Es)]
            # Q_i=3*d_{i+1}-2*tau_i is exactly T0 on both windows.
            # The second window can spend nearly its full packing allowance;
            # choose its additive residue to make the endpoint depth integral.
            residue = max(c for c in range(80) if (2 * c + T0) % 3 == 0)
            taus = [T0, 90 * R + residue]
            deltas = [T0 - 1, T0]
            d_last = (2 * taus[1] + T0) // 3
            clearances = [
                3 * deltas[1] - 2 * taus[0],
                3 * d_last - 2 * taus[1],
            ]
            B = sum(d + tau for d, tau in zip(deltas, taus)) + d_last
            cap = B < 153 * sum(ts) + 134 * 2
            packing = all(tau < 90 * t + 80 for tau, t in zip(taus, ts))
            pd_accounting = (
                clearances == [T0, T0]
                and all(q <= 5 * d for q, d in zip(clearances, deltas))
                and deltas[0] < ts[0] and deltas[1] < ts[1]
            )
            floor = all(
                E * 5 < 3 * t and E <= tau and X * 2**E >= xe
                and 8 * X**5 > xe**2
                for t, xe, E, X, tau in zip(ts, xes, Es, Xs, taus)
            )
            growing = B > previous_B
            previous_B = B
            # Four all-anchor hops are a fixed allowance compatible with two
            # pd windows containing one intervening non-pd odd run each.
            H = 4
            hop_budget = H <= sum(Es)
            checks.append(
                cap and packing and pd_accounting and floor
                and hop_budget and growing
            )
            rows.append({
                "t_min": T0, "t_max": R, "pd_windows": 2, "H": H,
                "B": B, "cap": cap, "packing": packing,
                "pd_accounting": pd_accounting, "clearances": clearances,
                "floor": floor,
                "global_X_bits": min(Xs).bit_length(),
            })
    return {
        "all_pass": all(checks),
        "rows": rows,
        "interpretation": ("fixed H and fixed t_min, but t_max and the "
                           "permitted endpoint coefficient are unbounded"),
    }


def h2_schedules() -> dict[str, object]:
    limit = 20_000
    unbounded = []
    tending = []
    squares = []
    for n in range(1, limit + 1):
        sq = math.isqrt(n) ** 2 == n
        if sq:
            squares.append(n)
        unbounded.append(n if sq else 0)
        tending.append(n**3 if sq else n)
    unbounded_not_tending = (
        max(unbounded) > 10_000
        and sum(q == 0 for q in unbounded[-1000:]) > 900
    )
    tending_eventually = all(q >= 10_000 for q in tending[9_999:])
    spike_reset = all(
        100 * tending[n] < tending[n - 1]
        for n in squares if 1000 <= n < limit  # list index n is Q_{n+1}
    )
    return {
        "checks": {
            "H2_unbounded_but_not_tending": unbounded_not_tending,
            "H1_tending_schedule": tending_eventually,
            "tending_has_unbounded_current_to_next_ratio": spike_reset,
        },
        "samples": {
            "unbounded_tail_zeros": sum(q == 0 for q in unbounded[-1000:]),
            "last_square": squares[-1],
            "tending_at_last_square": tending[squares[-1] - 1],
            "tending_after_last_square": tending[squares[-1]],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--import-driver", type=Path,
        default=Path(__file__).resolve().parent
        / "../../../L591_linear_forms_import_row/evidence/main.py",
    )
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    out_path = args.output or Path(__file__).with_name("output") / "results.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    failures = {
        "bridge_identity": 0, "carry_positive_odd": 0,
        "valuation_ladder": 0, "telescope_bracket": 0,
        "coefficient_elementary": 0, "u1_L328_consequence": 0,
        "real_C_sample_display": 0, "pd_window_budgets": 0,
        "multi_pd_height_cap": 0, "multi_pd_floor": 0,
    }
    controls = {
        "reversed_carry": 0, "dropped_plus_one": 0,
        "fake_import_constant": 0, "shuffled_valuation_ladder": 0,
    }
    work = {
        "cases": 0, "saturation_cases": 0, "anchors": 0,
        "low_endpoint_pairs": 0, "u_ne_1_pairs": 0, "u_eq_1_pairs": 0,
        "pd_windows": 0, "multi_pd_stretches": 0,
        "bounded_endpoint_multi_pd": 0, "max_pair_hops": 0,
        "max_X_bits": 0,
    }
    sample_pairs = []

    for label, seed in cases():
        xs, lim = finite_orbit(seed)
        dep, d3, pd = suffix_data(xs)
        anchors = [r for r in anchors_of(dep) if r < lim]
        work["cases"] += 1
        work["saturation_cases"] += label.startswith("sat:")
        work["anchors"] += len(anchors)

        # Arbitrary-hop low-endpoint bridges.
        for i in range(len(anchors) - 1):
            m0 = (xs[anchors[i]] + 1) >> dep[anchors[i]]
            if m0 > LOW_BANK:
                continue
            for j in range(i + 1, min(len(anchors), i + MAX_PAIR_HOPS + 1)):
                mW = (xs[anchors[j]] + 1) >> dep[anchors[j]]
                if mW > LOW_BANK:
                    continue
                z = bridge(xs, dep, anchors, i, j)
                H = int(z["H"])
                O, nu = int(z["O"]), int(z["nu"])
                lhs, base, carry = int(z["lhs"]), int(z["base"]), int(z["carry"])
                X = int(z["X"])
                work["low_endpoint_pairs"] += 1
                work["max_pair_hops"] = max(work["max_pair_hops"], H)
                work["max_X_bits"] = max(work["max_X_bits"], X.bit_length())
                failures["bridge_identity"] += lhs != base + carry
                failures["carry_positive_odd"] += not (carry > 0 and carry & 1)
                ladder = list(z["ladder"])
                ladder_ok = all(a < b for a, b in zip(ladder, ladder[1:]))
                failures["valuation_ladder"] += not ladder_ok
                failures["telescope_bracket"] += not (
                    lhs > base
                    and lhs * X**H <= base * (X + 1)**H
                )
                failures["coefficient_elementary"] += max(O, nu) > int(z["N"]) + int(z["ds"][-1])

                # Required mutation controls.
                controls["reversed_carry"] += lhs != base - carry
                r0, rW = int(z["r0"]), int(z["rW"])
                d0, dW = int(z["ds"][0]), int(z["ds"][-1])
                bad_m0, bad_mW = xs[r0] >> d0, xs[rW] >> dW
                controls["dropped_plus_one"] += (
                    2**nu * bad_mW != 3**O * bad_m0 + carry
                )
                shuffled = ladder.copy()
                shuffled[0], shuffled[1] = shuffled[1], shuffled[0]
                controls["shuffled_valuation_ladder"] += not all(
                    a < b for a, b in zip(shuffled, shuffled[1:])
                )

                if m0 == mW:
                    work["u_eq_1_pairs"] += 1
                    failures["u1_L328_consequence"] += not u1_bound_exact(X, H, O)
                else:
                    work["u_ne_1_pairs"] += 1
                    failures["real_C_sample_display"] += not exact_real_C_bound_is_vacuous_here(X)
                    B = max(O, nu)
                    # Fake C=1 would assert X<c H eB.  Since e<3, the
                    # following reverse inequality certifies a violation.
                    controls["fake_import_constant"] += (
                        10000 * X >= 14427 * 3 * H * B
                    )
                if len(sample_pairs) < 8:
                    sample_pairs.append({
                        "case": label, "H": H, "m0": m0, "mW": mW,
                        "O": O, "nu": nu, "X": X,
                    })

        # Consecutive-pd windows and concatenated stretches.
        pd_anchors = [r for r in anchors if pd[r]]
        windows: list[dict[str, int | bool]] = []
        anchor_pos = {r: k for k, r in enumerate(anchors)}
        for k in range(len(pd_anchors) - 1):
            r, rp = pd_anchors[k], pd_anchors[k + 1]
            d, dp = dep[r], dep[rp]
            e = r + d
            q = d3[e]
            if q <= 0:
                windows.append({"valid": False})
                continue
            tau = rp - e
            odd_tail = sum(xs[h] & 1 for h in range(e, rp))
            E = tau - odd_tail
            xe = xs[e]
            floor_ok = all(
                xs[h] >= 6 for h in range(e, rp + 1) if xs[h] & 1
            )
            ai, aj = anchor_pos[r], anchor_pos[rp]
            wanchors = anchors[ai + 1:aj + 1]
            Xw = min(xs[h] for h in wanchors)
            budget_ok = True
            if floor_ok:
                budget_ok &= 32**E < 8 * xe**3
                if tau > 80:
                    budget_ok &= 2**(tau - 80) < (2 * xe)**90
                budget_ok &= Xw * 2**E >= xe
            failures["pd_window_budgets"] += not budget_ok
            work["pd_windows"] += 1
            windows.append({
                "valid": floor_ok, "r": r, "rp": rp, "xe": xe,
                "X": Xw, "tau": tau, "d": d, "dp": dp,
                "ai": ai, "aj": aj,
            })

        for start in range(len(windows)):
            for J in range(1, 5):
                if start + J > len(windows):
                    break
                stretch = windows[start:start + J]
                if not all(bool(w.get("valid")) for w in stretch):
                    continue
                # They correspond to adjacent consecutive-pd windows.
                A = int(stretch[0]["ai"])
                Z = int(stretch[-1]["aj"])
                z = bridge(xs, dep, anchors, A, Z)
                Bcoef = max(int(z["O"]), int(z["nu"]))
                xes = [int(w["xe"]) for w in stretch]
                X = int(z["X"])
                work["multi_pd_stretches"] += 1
                if int(z["m0"]) <= LOW_BANK and int(z["mW"]) <= LOW_BANK:
                    work["bounded_endpoint_multi_pd"] += 1
                failures["multi_pd_height_cap"] += not log_cap_153_exact(Bcoef, xes, J)
                failures["multi_pd_floor"] += not floor_2_over_5_exact(X, min(xes))

    record = record_margin_checks()
    escape = escape_schedule()
    countermodels = budget_countermodels()
    h2 = h2_schedules()

    # Phase A: the import row's evidence is re-run live, never read back
    # from a cached summary; its exit code is the gate.
    import_driver = args.import_driver
    import_results = out_path.with_name("import_row_results.json")
    print(f"--- import row (L591) evidence: {import_driver} ---", flush=True)
    import_proc = subprocess.run(
        [sys.executable, str(import_driver), "--output", str(import_results)])
    print(f"--- import row exit {import_proc.returncode} ---", flush=True)

    checks = {name: count == 0 for name, count in failures.items()}
    checks.update({
        "required_saturation_skeleton_count": work["saturation_cases"] == 596,
        "all_four_mutations_fire": all(v > 0 for v in controls.values()),
        "real_u_ne_1_pairs_exercised": work["u_ne_1_pairs"] > 100,
        "real_u_eq_1_pairs_exercised": work["u_eq_1_pairs"] > 0,
        "multi_pd_stretches_exercised": work["multi_pd_stretches"] > 100,
        "record_margin_harness": all(record["checks"].values()),
        "g1_escape_harness": (
            escape["ledger_failures"] == 0
            and escape["budget_failures"] == 0
            and bool(escape["growth_visible"])
        ),
        "height_nonuniformity_countermodels": bool(countermodels["all_pass"]),
        "H2_overlap_harness": all(h2["checks"].values()),
        "phase_A_import_row_evidence_reruns_green": import_proc.returncode == 0,
    })

    all_pass = all(checks.values())
    payload = {
        "all_pass": all_pass,
        "arithmetic": "exact integers only in every mathematical decision",
        "checks": checks,
        "failures": failures,
        "controls": controls,
        "work": work,
        "sample_pairs": sample_pairs,
        "record_margin": record,
        "escape_schedule": escape,
        "budget_countermodels": countermodels,
        "H2_overlap": h2,
        "import_row": {
            "driver": str(import_driver), "exit_code": import_proc.returncode,
            "results": str(import_results),
        },
        "scope": (
            "The imported linear-forms theorem is not numerically verified; "
            "the real-C sample check only certifies that its genuine bound is "
            "astronomically nonbinding on the finite battery."
        ),
    }
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")

    for name, good in sorted(checks.items()):
        print(f"{'PASS' if good else 'FAIL'}  {name}")
    for name, count in sorted(controls.items()):
        print(f"{'PASS' if count > 0 else 'FAIL'}  mutation:{name}  fires={count}")
    print("work:", " ".join(f"{k}={v}" for k, v in sorted(work.items())))
    print("escape:", json.dumps(escape, sort_keys=True))
    try:
        shown_path = out_path.resolve().relative_to(Path.cwd().resolve())
    except ValueError:
        shown_path = out_path
    print(f"wrote {shown_path}")
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
