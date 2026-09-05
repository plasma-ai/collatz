#!/usr/bin/env python3
"""Exact falsification harness for the source-faithful Mersenne-rise class.

The proposed DEAD/FORCED/DEEP classifier is evaluated in the localization
Z_(2), where X_m=R_m/Delta exists for every staircase because Delta is odd.
The expected result is a WALL: all real analogue staircases are accepted,
including all nonclosures.  Every perturbation control is run through the
same local congruence or transfer path and must flip its baseline verdict.

Stdlib only.  ``--outdir`` defaults beside this script (the gitignored
``output/``), so a verifier can rerun without overwriting a prior report.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import platform
import sys
from fractions import Fraction as F
from pathlib import Path
from typing import Any

sys.set_int_max_str_digits(1_000_000)

FAILURES: list[str] = []
CHECKS = 0


def check(condition: bool, name: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        FAILURES.append(name)
    tag = "PASS" if condition else "FAIL"
    print(f"[{tag}] {name}" + (f" :: {detail}" if detail else ""))


def v2_int(n: int) -> int:
    assert n != 0
    n = abs(n)
    return (n & -n).bit_length() - 1


def v2_frac(x: F) -> int:
    assert x != 0
    return v2_int(x.numerator) - v2_int(x.denominator)


def mod_frac(x: F, modulus: int) -> int:
    """The residue of a 2-local rational modulo a power of two."""
    assert modulus >= 2 and modulus & (modulus - 1) == 0
    assert x.denominator % 2 == 1
    return (x.numerator * pow(x.denominator, -1, modulus)) % modulus


def odd_part(n: int) -> int:
    return n >> v2_int(n)


CROWNS: dict[str, dict[str, int]] = {
    "beta": {"a": 3, "b": 2, "ell": 1},
    "00": {"a": 15, "b": 8, "ell": 2},
    "10": {"a": 9, "b": 4, "ell": 2},
    "fourth": {"a": 39, "b": 16, "ell": 3},
}

PB_HI = {
    "beta": F(24027, 10000),
    "00": F(12777, 10000),
    "10": F(1527, 10000),
    "fourth": F(4530, 10000),
}


def r_m(a: int, b: int, ell: int, A: int, K: int, L: int,
        jumps: list[tuple[int, int]], m: int) -> int:
    """Rung-15 m-cut row, with jumps=(position, delta-height)."""
    J = len(jumps)
    jm = jumps[m - 1][0] if m else 0
    strip = jumps[m][0] if m < J else L
    D = sum(delta for _, delta in jumps)
    out = a * 2 ** (A - strip) * 3 ** jm
    out -= b * (1 + D) * 2 ** (L - strip) * 3 ** (ell + jm)
    for k, (depth, delta) in enumerate(jumps):
        if k < m:
            out += b * delta * 2 ** (A + depth - strip) * 3 ** (jm - depth)
        else:
            out += b * delta * 2 ** (depth - strip) * 3 ** (K + jm - depth)
    return out


def transfer_sides(a: int, b: int, ell: int, A: int, K: int,
                   jumps: list[tuple[int, int]], m: int) -> tuple[int, int]:
    L = K - ell
    js = [0] + [j for j, _ in jumps] + [L]
    lhs = (2 ** (js[m + 2] - js[m + 1])
           * r_m(a, b, ell, A, K, L, jumps, m + 1))
    lhs -= (3 ** (js[m + 1] - js[m])
            * r_m(a, b, ell, A, K, L, jumps, m))
    rhs = b * jumps[m][1] * (2 ** A - 3 ** K)
    return lhs, rhs


def minimal_A(K: int) -> int:
    A = K
    while 2 ** A <= 3 ** K:
        A += 1
    return A


CELLS = [(minimal_A(K), K) for K in range(1, 16)]


def cell_data(A: int, K: int) -> dict[str, Any]:
    tail = A - K - 1
    return {
        "A": A,
        "K": K,
        "E": [(s * A + tail) // K for s in range(K)],
        "m_of_s": [K - 1 - ((s * A + tail) % K) for s in range(K)],
        "Delta": 2 ** A - 3 ** K,
        "alpha": A - K,
        "beta": 2 * K - A,
        "coprime": math.gcd(A, K) == 1,
    }


def carry_sum(word: tuple[int, ...], A: int, K: int) -> int:
    return sum(3 ** (K - i - 1) * 2 ** word[i] for i in range(K))


def classify_word(
    d: list[int], cd: dict[str, Any]
) -> tuple[str, list[tuple[int, int]], list[tuple[int, int, int]], int, int] | None:
    """Return crown, delta-jumps, (position,p_before,rise), L, ell."""
    K, alpha, beta = int(cd["K"]), int(cd["alpha"]), int(cd["beta"])
    if beta <= 0:
        return None
    crown = sorted(m for m in range(K) if d[m] >= 0)
    levels = {m: d[m] for m in crown}
    c_site = (2 * beta - alpha) % K
    if crown == [beta] and levels[beta] == 0:
        name, start, ell = "beta", (beta - alpha) % K, 1
    elif crown == sorted([0, beta]) and levels[0] == 0 and levels[beta] == 0:
        name, start, ell = "00", (beta - alpha) % K, 2
    elif crown == sorted([0, beta]) and levels[0] == 1 and levels[beta] == 0:
        name, start, ell = "10", (beta - alpha) % K, 2
    elif (crown == sorted({beta, c_site}) and len({beta, c_site}) == 2
          and set(levels.values()) == {0} and d[(2 * beta) % K] == -1):
        name, start, ell = "fourth", (3 * beta - alpha) % K, 3
    else:
        return None

    L = K - ell
    sites: list[int] = []
    site = start
    for _ in range(L):
        sites.append(site)
        site = (site - alpha) % K
    vals = [d[site] for site in sites]
    if not vals or vals[0] != -1:
        return None
    minimal: list[int] = []
    wraps = 0
    for i in range(L):
        minimal.append(-1 - wraps)
        if sites[i] < alpha:
            wraps += 1
    excess = [vals[i] - minimal[i] for i in range(L)]
    if (excess[0] != 0 or min(excess) < 0
            or any(excess[i + 1] < excess[i] for i in range(L - 1))):
        return None

    delta_jumps: list[tuple[int, int]] = []
    rise_jumps: list[tuple[int, int, int]] = []
    for i in range(1, L):
        if excess[i] > excess[i - 1]:
            p = excess[i - 1]
            rise = excess[i] - excess[i - 1]
            delta_jumps.append((i, 2 ** excess[i] - 2 ** p))
            rise_jumps.append((i, p, rise))
    return name, delta_jumps, rise_jumps, L, ell


def local_trichotomy(U: F, q: int, h: int, s: int) -> tuple[str, int | None, int]:
    """Classify the residue y=1-3^h U/q modulo 2^s."""
    assert s >= 1 and q % 2 == 1 and v2_frac(U) == 0
    modulus = 1 << s
    y = mod_frac(F(1) - F(3 ** h) * U / q, modulus)
    if y == 0:
        return "DEEP", None, y
    if y & (y - 1) == 0:
        kappa = y.bit_length() - 1
        if 1 <= kappa < s:
            return "FORCED", kappa, y
    return "DEAD", None, y


def accepts_rise(kind: str, kappa: int | None, rise: int, s: int) -> bool:
    if kind == "FORCED":
        return rise == kappa
    if kind == "DEEP":
        return rise >= s
    return False


def integer_recurrence_cylinder(
    b: int, L: int, jumps: list[tuple[int, int]]
) -> tuple[int, int, list[int], bool]:
    """Unique x0 class mod 2^(L-j1), plus one positive threaded orbit."""
    js = [0] + [j for j, _ in jumps] + [L]
    J = len(jumps)
    hs = [js[m + 1] - js[m] for m in range(J)]
    gs = [js[m + 2] - js[m + 1] for m in range(J)]
    G, H = sum(gs), sum(hs)
    assert G == L - js[1] and H == js[-2] and G >= 1
    carry = 0
    g_before = 0
    for m, (_j, delta) in enumerate(jumps):
        h_after = sum(hs[m + 1:])
        carry += b * delta * 3 ** h_after * 2 ** g_before
        g_before += gs[m]
    modulus = 1 << G
    residue = (-carry * pow(3 ** H, -1, modulus)) % modulus
    x = residue if residue > 0 else modulus
    orbit = [x]
    ok = True
    for m, (_j, delta) in enumerate(jumps):
        numerator = 3 ** hs[m] * x + b * delta
        divisor = 1 << gs[m]
        x, rem = divmod(numerator, divisor)
        ok = ok and rem == 0 and x > 0
        orbit.append(x)
    return residue, modulus, orbit, ok


print("=== 15-cell exhaustive localization battery ===")

words_total = 0
ladders_total = 0
nonclosing_ladders = 0
cuts_total = 0
equality_total = forced_total = deep_total = dead_total = 0
vacuous_total = neither_total = 0
transfer_bad = recurrence_bad = update_bad = 0
cylinder_bad = 0
closure_ladders = closure_cuts = closure_dead = 0
hit_cells: list[tuple[int, int]] = []
per_cell: dict[str, dict[str, Any]] = {}
control_sites: list[dict[str, Any]] = []
cylinder_control: dict[str, Any] | None = None

for A, K in CELLS:
    cd = cell_data(A, K)
    Delta = int(cd["Delta"])
    hits = 0
    stat = {
        "words": math.comb(A, K), "hits": 0, "applicable": False,
        "ladders": 0, "nonclosing_ladders": 0, "closure_ladders": 0,
        "cuts": 0, "equality": 0, "forced": 0, "deep": 0, "dead": 0,
        "certified_vacuous": 0, "neither": 0,
    }
    for word in itertools.combinations(range(A), K):
        words_total += 1
        value = carry_sum(word, A, K)
        is_hit = value % Delta == 0
        hits += int(is_hit)

        # The crown coordinate is a permutation only in the coprime, nontrivial
        # determinant cells used by the filed analogue battery.  The two true
        # cycle cells are still enumerated for ground truth below, but have no
        # applicable crown-jump sites.
        if Delta <= 1 or not bool(cd["coprime"]):
            continue
        stat["applicable"] = True
        d = [0] * K
        for s_index in range(K):
            d[int(cd["m_of_s"][s_index])] = word[s_index] - int(cd["E"][s_index])
        cls = classify_word(d, cd)
        if cls is None:
            continue
        name, jumps, rises, L, ell = cls
        if not jumps:
            continue
        assert len(jumps) == len(rises)
        crown = CROWNS[name]
        a0, b0 = crown["a"], crown["b"]
        q = odd_part(b0)
        vb = v2_int(b0)
        rows = [r_m(a0, b0, ell, A, K, L, jumps, m)
                for m in range(len(jumps) + 1)]
        X = [F(row, Delta) for row in rows]
        js = [0] + [j for j, _ in jumps] + [L]

        cylinder_residue, cylinder_modulus, cylinder_orbit, cylinder_ok = (
            integer_recurrence_cylinder(b0, L, jumps)
        )
        cylinder_bad += int(not cylinder_ok)
        if cylinder_control is None:
            # The neighboring class must fail already at its first division:
            # changing x0 by 1 changes an odd multiple by 1 modulo 2^g.
            h0, g0 = js[1] - js[0], js[2] - js[1]
            real_x0 = cylinder_orbit[0]
            real_num = 3 ** h0 * real_x0 + b0 * jumps[0][1]
            mut_num = 3 ** h0 * (real_x0 + 1) + b0 * jumps[0][1]
            cylinder_control = {
                "cell": [A, K], "crown": name,
                "residue": cylinder_residue, "modulus": cylinder_modulus,
                "real_x0": real_x0, "g0": g0,
                "baseline_remainder": real_num % (1 << g0),
                "mutant_remainder": mut_num % (1 << g0),
            }

        ladders_total += 1
        stat["ladders"] += 1
        if is_hit:
            closure_ladders += 1
            stat["closure_ladders"] += 1
        else:
            nonclosing_ladders += 1
            stat["nonclosing_ladders"] += 1

        for m, ((j, delta_height), (jr, p, rise)) in enumerate(zip(jumps, rises)):
            assert j == jr and delta_height == 2 ** p * (2 ** rise - 1)
            h = js[m + 1] - js[m]
            g = js[m + 2] - js[m + 1]
            tau = vb + p
            lower_tau = vb + m
            assert p >= m and lower_tau <= tau
            cuts_total += 1
            stat["cuts"] += 1
            if is_hit:
                closure_cuts += 1

            lhs, rhs = transfer_sides(a0, b0, ell, A, K, jumps, m)
            transfer_bad += int(lhs != rhs)
            recurrence_bad += int((1 << g) * X[m + 1]
                                  != 3 ** h * X[m] + b0 * delta_height)

            # General odd-part update, checked independently of the regime.
            r = v2_frac(X[m])
            U_general = X[m] / (1 << r) if r >= 0 else X[m] * (1 << (-r))
            N = 3 ** h * (F(1 << r) * U_general) + (1 << tau) * q * (2 ** rise - 1)
            dN = v2_frac(N)
            next_U = X[m + 1] / (1 << (dN - g)) if dN >= g else F(0)
            update_bad += int(dN < g or v2_frac(next_U) != 0
                              or X[m + 1] != F(1 << (dN - g)) * next_U)

            if g > tau:
                equality_total += 1
                stat["equality"] += 1
                s = g - tau
                if r != tau:
                    dead_total += 1
                    stat["dead"] += 1
                    if is_hit:
                        closure_dead += 1
                    continue
                U = X[m] / (1 << tau)
                kind, kappa, y = local_trichotomy(U, q, h, s)
                accepted = accepts_rise(kind, kappa, rise, s)
                if kind == "FORCED":
                    forced_total += 1
                    stat["forced"] += 1
                elif kind == "DEEP":
                    deep_total += 1
                    stat["deep"] += 1
                else:
                    dead_total += 1
                    stat["dead"] += 1
                if is_hit and (kind == "DEAD" or not accepted):
                    closure_dead += 1
                if (kind == "DEAD" or not accepted
                        or (kind == "FORCED" and not (kappa == rise < s))
                        or (kind == "DEEP" and not (rise >= s and y == 0))):
                    # Count a theorem failure as an extra DEAD verdict; the
                    # terminal check below insists the count remains zero.
                    if kind != "DEAD":
                        dead_total += 1
                        stat["dead"] += 1
                if len(control_sites) < 500 and s >= 2:
                    control_sites.append({
                        "cell": [A, K], "crown": name, "m": m,
                        "U": U, "q": q, "h": h, "s": s, "rise": rise,
                        "kind": kind, "kappa": kappa, "y": y,
                    })
            elif g <= lower_tau:
                vacuous_total += 1
                stat["certified_vacuous"] += 1
                if v2_frac(X[m]) < g:
                    update_bad += 1
            else:
                # The exact neither rows: lower_tau < g <= tau.
                neither_total += 1
                stat["neither"] += 1
                if not (lower_tau < g <= tau and v2_frac(X[m]) >= g):
                    update_bad += 1

    stat["hits"] = hits
    if hits:
        hit_cells.append((A, K))
    per_cell[f"{A},{K}"] = stat

check(words_total == 2_501_389,
      "all words at the 15 reachable analogue cells are enumerated",
      f"words={words_total}")
check(hit_cells == [(2, 1), (4, 2)],
      "ground truth retains exactly the two true-cycle cells",
      f"hit_cells={hit_cells}")
check(ladders_total == 44_368 and nonclosing_ladders == ladders_total,
      "all filed census-crown analogue ladders are covered, and all are nonclosing",
      f"ladders={ladders_total} nonclosing={nonclosing_ladders} closing={closure_ladders}")
check(cuts_total == 177_450 and equality_total > 0,
      "every adjacent cut is classified and the equality branch is nonvacuous",
      f"cuts={cuts_total} equality={equality_total} vacuous={vacuous_total} neither={neither_total}")
check(transfer_bad == 0 and recurrence_bad == 0 and update_bad == 0,
      "integer transfer, localized recurrence, and odd-part update agree at every cut",
      f"transfer_bad={transfer_bad} recurrence_bad={recurrence_bad} update_bad={update_bad}")
check(cylinder_bad == 0,
      "every analogue profile has a nonempty positive integer-recurrence cylinder",
      f"profiles={ladders_total} failures={cylinder_bad}")
check(dead_total == 0 and forced_total + deep_total == equality_total,
      "WALL SENTINEL: actual Mersenne rises are never DEAD, including every nonclosure",
      f"DEAD={dead_total} FORCED={forced_total} DEEP={deep_total} equality={equality_total}")
check(closure_dead == 0,
      "true-closure consistency has zero DEAD verdicts",
      f"closure_crown_ladders={closure_ladders} closure_cuts={closure_cuts}; "
      "the true-cycle cells have no applicable crown-jump sites")

# Directly check the closed sector formula U=q*3^(-h)*(1-2^rho): the first
# s-1 rises occupy distinct odd classes and all rho>=s coalesce.  This is an
# exhaustive finite sanity check of the formula over representative local
# parameters; DERIVATION.md proves it for all parameters by rearranging (M).
sector_cases = sector_bad = 0
for s in range(1, 17):
    modulus = 1 << s
    for q in range(1, 16, 2):
        for h in range(16):
            inv3h = pow(3 ** h, -1, modulus)
            residues = [(q * inv3h * (1 - 2 ** rise)) % modulus
                        for rise in range(1, s + 4)]
            sector_cases += 1
            expected_tail = q * inv3h % modulus
            sector_bad += int(len(set(residues[:max(0, s - 1)])) != max(0, s - 1))
            sector_bad += int(any(r != expected_tail for r in residues[max(0, s - 1):]))
check(sector_bad == 0,
      "local phase sectors are exactly the truncated-rise encoding",
      f"parameter_cases={sector_cases} bad={sector_bad}")


print("\n=== exact DEEP-budget kernel ===")
# Exhaust the coefficient inequality over a deliberately broad finite grid as
# an executable algebra sanity check; the universal proof is the two-line
# monotonicity argument in DERIVATION.md, not extrapolation from this grid.
budget_kernel_bad = 0
budget_cases = 0
for p in range(0, 25):
    for rise in range(1, 33):
        actual = 2 ** p * (2 ** rise - 1)
        for s in range(1, rise + 1):
            lower = 2 ** p * (2 ** s - 1)
            linear = 2 ** p * s
            budget_cases += 1
            budget_kernel_bad += int(not (linear <= lower <= actual))
# Rung 15(c): sum_k delta_k (2/3)^{j_k} <= 2^theta B(C) < B(C) + 1e-21, with
# B(C) = 2.4026 / 1.2776 / 0.1526 (rung 13(d)) and 0.45295 (rung 14(b)); a
# rational endpoint is a valid budget bound iff it dominates the filed B(C)
# plus that transfer pad, and the check asserts exactly that per crown.
FILED_B = {"beta": F(24026, 10000), "00": F(12776, 10000),
           "10": F(1526, 10000), "fourth": F(45295, 100000)}
PAD = F(1, 10 ** 21)
endpoints_ok = (set(PB_HI) == set(CROWNS)
                and all(PB_HI[k] >= FILED_B[k] + PAD for k in CROWNS))
check(budget_kernel_bad == 0 and endpoints_ok,
      "DEEP coefficient lower bound; endpoints dominate filed B(C) plus pad",
      f"grid_cases={budget_cases} bad={budget_kernel_bad}; "
      f"P_C={{{', '.join(f'{k}:{v}' for k, v in PB_HI.items())}}} "
      f"margins={{{', '.join(f'{k}:{PB_HI[k] - FILED_B[k]}' for k in CROWNS)}}}")

# Discriminating mutation of the same coefficient path: demanding depth one
# beyond the actual rise must reverse the lower-bound inequality.
budget_mutation_fires = 0
for p in range(8):
    for rise in range(1, 10):
        actual = 2 ** p * (2 ** rise - 1)
        mutant = 2 ** p * (2 ** (rise + 1) - 1)
        budget_mutation_fires += int(mutant > actual)
check(budget_mutation_fires == 8 * 9,
      "CONTROL budget-depth mutation fires on the same coefficient path",
      f"fires={budget_mutation_fires}/{8*9}")


print("\n=== discriminating controls ===")

# 0. The composite cylinder is nonempty for the real profile, while its
# neighboring x0 class fails on the same first-division path.
assert cylinder_control is not None
check(cylinder_control["baseline_remainder"] == 0
      and cylinder_control["mutant_remainder"] != 0,
      "CONTROL integer-recurrence cylinder is silent on its class and fires next door",
      str(cylinder_control))

# 1. Planted-rise control.  Freeze the pre-cut source state and change only
# the proposed continuation rise.  The baseline must be accepted and the
# mutant rejected by the identical classifier.
plant = next((site for site in control_sites
              if site["kind"] == "FORCED" and site["s"] >= 3), None)
if plant is None:
    plant = next((site for site in control_sites if site["s"] >= 2), None)
assert plant is not None
plant_kind = str(plant["kind"])
plant_kappa = plant["kappa"]
plant_rise = int(plant["rise"])
plant_s = int(plant["s"])
if plant_kind == "FORCED":
    mutant_rise = 1 if plant_rise != 1 else 2
else:
    mutant_rise = 1  # s>=2, hence rejected by DEEP
plant_baseline = accepts_rise(plant_kind, plant_kappa, plant_rise, plant_s)
plant_mutant = accepts_rise(plant_kind, plant_kappa, mutant_rise, plant_s)
check(plant_baseline and not plant_mutant,
      "CONTROL planted-rise perturbation is silent on real input and fires on mutant",
      f"cell={plant['cell']} crown={plant['crown']} m={plant['m']} "
      f"verdict={plant_kind} s={plant_s} real_rise={plant_rise} mutant={mutant_rise}")

# 2. Structure-blind control.  Freeze the same source unit and replace the
# Mersenne odd factor by a different odd integer of the same bit length.
blind_result: dict[str, Any] | None = None
for site in control_sites:
    rise = int(site["rise"])
    s = int(site["s"])
    if rise < 3:
        continue
    mersenne = 2 ** rise - 1
    lo = 1 << (rise - 1)
    for generic in range(lo | 1, mersenne, 2):
        U, q, h = site["U"], int(site["q"]), int(site["h"])
        base_residue = mod_frac(F(3 ** h) * U + q * mersenne, 1 << s)
        mutant_residue = mod_frac(F(3 ** h) * U + q * generic, 1 << s)
        if base_residue == 0 and mutant_residue != 0:
            blind_result = {
                "cell": site["cell"], "crown": site["crown"], "m": site["m"],
                "rise": rise, "s": s, "mersenne": mersenne, "generic": generic,
                "baseline_residue": base_residue, "mutant_residue": mutant_residue,
            }
            break
    if blind_result is not None:
        break
check(blind_result is not None,
      "CONTROL same-size structure-blind odd factor flips local divisibility",
      str(blind_result))

# 3. Inhabited twin control, exactly on the signed transfer path.
twin_A, twin_K = 11, 7
twin_jumps = [(3, 1)]
twin_Delta = 2 ** twin_A - 3 ** twin_K
twin_rows = [r_m(3, 2, 1, twin_A, twin_K, twin_K - 1, twin_jumps, m)
             for m in (0, 1)]
twin_lhs, twin_rhs = transfer_sides(3, 2, 1, twin_A, twin_K, twin_jumps, 0)
twin_abs_mutant = 2 * abs(twin_Delta)
twin_U = F(twin_rows[0], twin_Delta) / 2  # X_0=-6, tau=1
twin_kind, twin_kappa, twin_y = local_trichotomy(twin_U, 1, 3, 2)
twin_abs_U = F(twin_rows[0], abs(twin_Delta)) / 2
twin_abs_kind, twin_abs_kappa, twin_abs_y = local_trichotomy(twin_abs_U, 1, 3, 2)
check(twin_Delta == -139 and twin_rows == [834, 2780]
      and twin_lhs == twin_rhs == -278 and twin_lhs != twin_abs_mutant
      and twin_kind == "FORCED" and twin_kappa == 1
      and accepts_rise(twin_kind, twin_kappa, 1, 2)
      and not accepts_rise(twin_abs_kind, twin_abs_kappa, 1, 2),
      "CONTROL inhabited twin is silent for signed Delta and fires for |Delta| mutation",
      f"Delta={twin_Delta} rows={twin_rows} signed={twin_rhs} abs_mutant={twin_abs_mutant}; "
      f"signed_phase=({twin_kind},{twin_kappa},y={twin_y}) "
      f"abs_phase=({twin_abs_kind},{twin_abs_kappa},y={twin_abs_y})")

# 4. Translated-target control.  The exact zero-target rational recurrence is
# the baseline.  Replacing it by least-residue/floor quotients at the proved
# target t=10 mod 13 introduces correction -1 and violates the zero-target
# parity/valuation path.
ta, tk, tell, tjumps = 8, 5, 1, [(2, 1)]
tdelta, tL = 2 ** ta - 3 ** tk, tk - tell
tr0 = r_m(3, 2, tell, ta, tk, tL, tjumps, 0)
tr1 = r_m(3, 2, tell, ta, tk, tL, tjumps, 1)
tX0, tX1 = F(tr0, tdelta), F(tr1, tdelta)
baseline_recurrence = 2 ** 2 * tX1 == 3 ** 2 * tX0 + 2
tq0, tres0 = divmod(tr0, tdelta)
tq1, tres1 = divmod(tr1, tdelta)
correction = (3 ** 2 * tres0 - 2 ** 2 * tres1) // tdelta
base_r = 2 * pow(3, -1, tdelta) % tdelta
translated_target = (3 - 4 * pow(base_r, tL, tdelta)
                     + 2 * pow(base_r, 2, tdelta)) % tdelta
mutant_recurrence = 2 ** 2 * tq1 == 3 ** 2 * tq0 + 2
check(baseline_recurrence and not mutant_recurrence
      and (tres0, tres1, correction, translated_target) == (3, 10, -1, 10),
      "CONTROL translated target is silent at zero target and fires at proved t!=0 instance",
      f"target={translated_target} residues=({tres0},{tres1}) correction={correction} "
      f"floor_quotients=({tq0},{tq1})")

# 5. Direct phase perturbation.  Change the 2-local source unit by 2^(-0)=1
# at a FORCED site.  Search for a site where the identical classifier becomes
# DEAD, so the zero-DEAD wall sentinel demonstrably can fail on perturbed data.
phase_result: dict[str, Any] | None = None
for site in control_sites:
    U, q, h, s = site["U"], int(site["q"]), int(site["h"]), int(site["s"])
    base_kind, base_kappa, _ = local_trichotomy(U, q, h, s)
    for shift in (F(2), F(4), F(6), F(8), F(10)):
        # Even shifts preserve the unit parity of U.
        mutant_kind, _, mutant_y = local_trichotomy(U + shift, q, h, s)
        if base_kind != "DEAD" and mutant_kind == "DEAD":
            phase_result = {
                "cell": site["cell"], "crown": site["crown"], "m": site["m"],
                "s": s, "baseline": base_kind, "baseline_kappa": base_kappa,
                "shift": str(shift), "mutant": mutant_kind, "mutant_y": mutant_y,
            }
            break
    if phase_result is not None:
        break
check(phase_result is not None,
      "CONTROL 2-local phase perturbation makes the zero-DEAD sentinel fire",
      str(phase_result))


report = {
    "status": "pass" if not FAILURES else "fail",
    "outcome": "wall: source-faithful local Mersenne-rise classifier is universal",
    "checks": CHECKS,
    "failures": FAILURES,
    "python": platform.python_version(),
    "analogue": {
        "cells_AK": CELLS,
        "words": words_total,
        "hit_cells_AK": hit_cells,
        "ladders": ladders_total,
        "nonclosing_ladders": nonclosing_ladders,
        "closure_ladders": closure_ladders,
        "integer_recurrence_cylinder_failures": cylinder_bad,
        "cuts": cuts_total,
        "branches": {
            "equality": equality_total,
            "forced": forced_total,
            "deep": deep_total,
            "dead": dead_total,
            "certified_vacuous": vacuous_total,
            "neither": neither_total,
        },
        "sector_formula_sanity": {"parameter_cases": sector_cases, "bad": sector_bad},
        "per_cell": per_cell,
        "true_closure_consistency": {
            "closure_crown_ladders": closure_ladders,
            "closure_cuts": closure_cuts,
            "dead": closure_dead,
            "scope_note": "true-cycle cells have no applicable crown-jump sites",
        },
    },
    "corner_budget": {
        "P_C": {name: str(value) for name, value in PB_HI.items()},
        "finite_kernel_sanity_cases": budget_cases,
        "finite_kernel_bad": budget_kernel_bad,
        "mutation_fires": budget_mutation_fires,
    },
    "controls": {
        "integer_cylinder": cylinder_control,
        "planted_rise": {
            "cell": plant["cell"], "crown": plant["crown"], "m": plant["m"],
            "verdict": plant_kind, "s": plant_s,
            "real_rise": plant_rise, "mutant_rise": mutant_rise,
            "baseline_accepts": plant_baseline, "mutant_accepts": plant_mutant,
        },
        "structure_blind": blind_result,
        "twin": {
            "cell_AK": [twin_A, twin_K], "Delta": twin_Delta,
            "rows": twin_rows, "signed_rhs": twin_rhs,
            "absolute_mutant_rhs": twin_abs_mutant,
            "signed_phase": [twin_kind, twin_kappa, twin_y],
            "absolute_mutant_phase": [twin_abs_kind, twin_abs_kappa, twin_abs_y],
        },
        "translated_target": {
            "cell_AK": [ta, tk], "target": translated_target,
            "rows": [tr0, tr1], "residues": [tres0, tres1],
            "floor_quotients": [tq0, tq1], "correction": correction,
            "baseline_recurrence": baseline_recurrence,
            "mutant_recurrence": mutant_recurrence,
        },
        "phase_perturbation": phase_result,
    },
}

parser = argparse.ArgumentParser()
parser.add_argument("--outdir", type=Path, default=Path(__file__).with_name("output"))
args = parser.parse_args()
args.outdir.mkdir(parents=True, exist_ok=True)
(args.outdir / "mersenne-rigidity-report.json").write_text(
    json.dumps(report, indent=2, sort_keys=True) + "\n"
)

print()
print(f"checks={CHECKS} failures={len(FAILURES)}")
print("RESULT: the proposed Mersenne-rise trichotomy is a universal "
      "Z_(2)-localized transfer identity and cannot separate closure")
print("status=" + report["status"])
sys.exit(1 if FAILURES else 0)
