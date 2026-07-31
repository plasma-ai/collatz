#!/usr/bin/env python3
"""NBT-Q control — exact integers throughout (no floats in any
verdict; the only float use is cosmetic logging).

Verifies the finishing attack's claims:

  NBT-F (per-hop frozen depth crash): every frozen anchor hop (m' = m)
    satisfies 2^(10 d') < 1080^10 * d^133.
  NBT-Q(i): in any non-increasing-bank run, 2 * #strict <= m_0 - m_N.
  NBT-Q(iii) machinery: D0 = 99 is the exact E-crossover; E(99), E^2(99),
    E^3(99), E^4(99) computed exactly and GATED against the statement's
    values 103, 127, 444, 6,627,434,399 (a wrong iterate is a failure,
    not a printout); E(D) > D iff D >= 99 on [1, 400].
  Corpus reality: every frozen hop on the census corpus satisfies NBT-F;
    the run inventory (longest run, its depth profile) — independent
    re-derivation of the S5 facts; no run of length >= 2 is all-deep
    (>= 99), so NBT-Q(iii)'s regime is empty on the corpus (consistent
    with frozen rarity).  The anchor-stream walk fails loudly if
    --step-cap truncates any stream before it reaches 1; a truncated
    census is never certified.
  Mutations (essential-hypothesis controls):
    M1: NBT-F applied to ALL hops (frozen hypothesis dropped) must FAIL.
    M2: NBT-F with the constant 1080^10 replaced by 1 must FAIL on some
        frozen hop of the SOLUTION TABLE (not the corpus tail hops, which
        are too tame) -- checked on the equation-level solution list.
        [If it fails nowhere reachable, the control reports it honestly.]

Independent frozen-solution enumeration (method differs from the companion
control's (m, d, g) triple scan): iterate odd m <= m_max, compute ord_m(2),
walk g through its multiples (the only g with m | 2^g - 1), and for each d
check whether 3^d + (2^g - 1)/m is a power of two.
"""

import argparse
import json
import sys

C10 = 1080 ** 10


def is_power_of_two(n: int) -> bool:
    return n > 0 and (n & (n - 1)) == 0


def mult_order_2(m: int) -> int:
    """Multiplicative order of 2 mod odd m >= 1 (order 1 for m = 1)."""
    if m == 1:
        return 1
    t, v = 1, 2 % m
    while v != 1:
        v = (v * 2) % m
        t += 1
    return t


def frozen_solutions_order_method(m_max: int, g_max: int, d_max: int):
    """All (m, d, g, d') with m*(2^(d'+g) - 3^d) = 2^g - 1, d' >= 1,
    m odd <= m_max, g <= g_max, d <= d_max.  Enumeration differs from the
    companion control: iterate odd m, use ord_m(2) to select the g with
    m | 2^g - 1, then test 3^d + (2^g - 1)/m for power-of-two."""
    sols = []
    pow3 = [1] * (d_max + 1)
    for d in range(1, d_max + 1):
        pow3[d] = pow3[d - 1] * 3
    for m in range(1, m_max + 1, 2):
        t = mult_order_2(m)
        g = t
        while g <= g_max:
            k = ((1 << g) - 1) // m
            for d in range(1, d_max + 1):
                s = pow3[d] + k
                if is_power_of_two(s):
                    A = s.bit_length() - 1
                    dp = A - g
                    if dp >= 1:
                        # verify the hop identity and the gap exactness
                        assert m * (1 << (dp + g)) == pow3[d] * m + ((1 << g) - 1)
                        x_even = pow3[d] * m - 1
                        v2 = (x_even & -x_even).bit_length() - 1
                        assert v2 == g, (m, d, g, dp, v2)
                        sols.append((m, d, g, dp))
            g += t
    return sorted(set(sols))


def exact_E(D: int) -> int:
    """E(D) = least s >= 1 with 1080^10 * s^133 > 2^(10 D). Exact integers."""
    target = 1 << (10 * D)
    lo, hi = 1, 2
    while C10 * hi ** 133 <= target:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if C10 * mid ** 133 > target:
            hi = mid
        else:
            lo = mid + 1
    return lo


def nbt_f_holds(d: int, dp: int) -> bool:
    return (1 << (10 * dp)) < C10 * d ** 133


def anchor_stream(seed: int, step_cap: int):
    """Yield (index, d, m) over the anchor stream of the shortcut-T orbit
    of odd seed, stopping at 1 (its tail hop included once).  Fails loudly
    if step_cap truncates the stream before it reaches 1: a truncated
    census silently changes every downstream count."""
    x = seed
    steps = 0
    idx = 0
    while steps < step_cap:
        # x odd: it is an anchor iff previous value even or start; here we
        # walk run by run so every odd x we hold IS an anchor.
        d = ((x + 1) & -(x + 1)).bit_length() - 1
        m = (x + 1) >> d
        yield idx, d, m
        if x == 1:
            return
        idx += 1
        # d odd steps to the even value 3^d m - 1, then halvings
        y = (3 ** d) * m - 1
        steps += d
        g = (y & -y).bit_length() - 1
        y >>= g
        steps += g
        x = y
    raise RuntimeError(
        f"step cap {step_cap} truncates the anchor stream of seed {seed}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m-max", type=int, default=2000)
    ap.add_argument("--g-max", type=int, default=64)
    ap.add_argument("--d-max", type=int, default=400)
    ap.add_argument("--seed-max", type=int, default=100000)
    ap.add_argument("--step-cap", type=int, default=500000)
    ap.add_argument("--json", type=str, default=None)
    args = ap.parse_args()

    failures = []
    out = {}

    # --- Q1: D0 = 99 exact crossover -------------------------------------
    d0_holds_99 = (1 << 990) >= C10 * 99 ** 133
    d0_fails_98 = (1 << 980) < C10 * 98 ** 133
    persist_99 = 100 ** 133 < 1024 * 99 ** 133
    out["Q1_D0_99_holds"] = d0_holds_99
    out["Q1_D0_98_fails"] = d0_fails_98
    out["Q1_persistence_100_vs_99"] = persist_99
    if not (d0_holds_99 and d0_fails_98 and persist_99):
        failures.append("Q1 D0 crossover/persistence")

    # E(D) > D iff D >= 99, checked on 1..400
    crossover_ok = True
    for D in range(1, 401):
        if (exact_E(D) > D) != (D >= 99):
            crossover_ok = False
            failures.append(f"Q1 E-crossover mismatch at D={D}")
            break
    out["Q1_E_gt_D_iff_D_ge_99_on_1_400"] = crossover_ok

    # --- Q2: exact E-iterates from 99 ------------------------------------
    e1 = exact_E(99)
    e2 = exact_E(e1)
    e3 = exact_E(e2)
    e4 = exact_E(e3)
    out["Q2_E1_99"] = e1
    out["Q2_E2_99"] = e2
    out["Q2_E3_99"] = e3
    out["Q2_E4_99"] = e4
    # the statement's exact iterate values are gated, not just printed
    expected_iterates = (103, 127, 444, 6_627_434_399)
    out["Q2_iterates_match_statement"] = (e1, e2, e3, e4) == expected_iterates
    if (e1, e2, e3, e4) != expected_iterates:
        failures.append(
            f"Q2 E-iterates {(e1, e2, e3, e4)} differ from the statement's "
            f"exact values {expected_iterates}")
    # sanity: strictly escalating
    if not (99 < e1 < e2 < e3 < e4):
        failures.append("Q2 E-iterates not escalating")

    # --- Q3: independent frozen-solution enumeration ---------------------
    sols = frozen_solutions_order_method(args.m_max, args.g_max, args.d_max)
    out["Q3_solutions"] = [
        {"m": m, "d": d, "g": g, "dp": dp} for (m, d, g, dp) in sols
    ]
    out["Q3_solution_count"] = len(sols)
    expected = [(1, 1, 1, 1), (1, 2, 3, 1), (3, 3, 4, 1)]
    out["Q3_matches_S1"] = sols == sorted(expected)
    if sols != sorted(expected):
        failures.append("Q3 solution list differs from S1")

    # NBT-F on every solution
    nbt_f_on_sols = all(nbt_f_holds(d, dp) for (_, d, g, dp) in sols)
    out["Q3_NBTF_on_all_solutions"] = nbt_f_on_sols
    if not nbt_f_on_sols:
        failures.append("Q3 NBT-F fails on an equation solution")

    # --- Q4: corpus scan --------------------------------------------------
    # seeds: 1..seed-max odd, plus saturation skeletons 2^N-1,-3,-5 (N<=200)
    seeds = set(range(1, args.seed_max, 2))
    for N in range(3, 201):
        for off in (1, 3, 5):
            s = (1 << N) - off
            if s >= 1 and s % 2 == 1:
                seeds.add(s)
    frozen_hops = 0
    frozen_nbtf_viol = 0
    all_hops = 0
    nonfrozen_nbtf_holds = 0  # for mutation M1: count where the bound holds anyway
    longest_run = 0
    longest_run_at = None
    runs_len_ge2_max_mindepth = 0
    strict_law_viol = 0
    deep_run_found = False
    for seed in sorted(seeds):
        prev = None  # (d, m)
        run_start_m = None
        run_len = 0
        run_min_depth = None
        run_strict = 0
        stream = list(anchor_stream(seed, args.step_cap))
        for i in range(len(stream) - 1):
            _, d, m = stream[i]
            _, dp, mp = stream[i + 1]
            all_hops += 1
            if mp == m:
                frozen_hops += 1
                if not nbt_f_holds(d, dp):
                    frozen_nbtf_viol += 1
            else:
                if nbt_f_holds(d, dp):
                    nonfrozen_nbtf_holds += 1
            # run bookkeeping (non-increasing bank)
            if mp <= m:
                if run_len == 0:
                    run_start_m = m
                    run_min_depth = d
                run_len += 1
                run_min_depth = min(run_min_depth, d, dp)
                if mp < m:
                    run_strict += 1
                run_end_m = mp
            else:
                if run_len > 0:
                    # close run: verify NBT-Q(i)
                    if 2 * run_strict > run_start_m - run_end_m:
                        strict_law_viol += 1
                    if run_len > longest_run:
                        longest_run = run_len
                        longest_run_at = (seed, i)
                    if run_len >= 2:
                        runs_len_ge2_max_mindepth = max(
                            runs_len_ge2_max_mindepth, run_min_depth
                        )
                        if run_min_depth >= 99:
                            deep_run_found = True
                run_len = 0
                run_strict = 0
        if run_len > 0:
            if 2 * run_strict > run_start_m - run_end_m:
                strict_law_viol += 1
            if run_len > longest_run:
                longest_run = run_len
                longest_run_at = (seed, len(stream) - 1 - run_len)
            if run_len >= 2:
                runs_len_ge2_max_mindepth = max(
                    runs_len_ge2_max_mindepth, run_min_depth
                )
                if run_min_depth >= 99:
                    deep_run_found = True
    out["Q4_all_hops"] = all_hops
    out["Q4_frozen_hops"] = frozen_hops
    out["Q4_frozen_NBTF_violations"] = frozen_nbtf_viol
    out["Q4_strict_law_violations"] = strict_law_viol
    out["Q4_longest_nonincreasing_run"] = longest_run
    out["Q4_longest_run_at"] = list(longest_run_at) if longest_run_at else None
    out["Q4_runs_len_ge2_max_min_depth"] = runs_len_ge2_max_mindepth
    out["Q4_deep_run_regime_nonempty"] = deep_run_found
    if frozen_nbtf_viol:
        failures.append("Q4 NBT-F violated on a corpus frozen hop")
    if strict_law_viol:
        failures.append("Q4 strict-count law violated on a corpus run")

    # --- M1: frozen hypothesis is essential ------------------------------
    # NBT-F must FAIL on many non-frozen hops (deep landings exist).
    m1_fires = all_hops - frozen_hops - nonfrozen_nbtf_holds
    out["M1_nonfrozen_hops_violating_NBTF"] = m1_fires
    out["M1_fires"] = m1_fires > 0
    if m1_fires == 0:
        failures.append("M1 mutation does not fire (bound vacuous?)")

    # --- M2: the constant matters ----------------------------------------
    # With the constant dropped (claim 2^(10 dp) < d^133), the (1,1,1,1)
    # solution (d = 1, dp = 1) gives 2^10 < 1 which is FALSE -> fires.
    m2_fires = any((1 << (10 * dp)) >= d ** 133 for (_, d, g, dp) in sols)
    out["M2_fires_on_solution_table"] = m2_fires
    if not m2_fires:
        failures.append("M2 mutation does not fire on the solution table")

    out["failure_count"] = len(failures)
    out["failures"] = failures
    print(json.dumps(out, indent=2, sort_keys=True))
    if args.json:
        with open(args.json, "w") as fh:
            json.dump(out, fh, indent=2, sort_keys=True)
    print("NBTQ CONTROL RESULT " + ("GREEN" if not failures else "RED"))
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
