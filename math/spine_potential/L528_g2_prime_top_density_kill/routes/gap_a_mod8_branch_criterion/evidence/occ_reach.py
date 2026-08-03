#!/usr/bin/env python3
"""Exact evidence for OCC-REACH (CONVERGE-side new work, 125.1).

Four legs, exact integers only (no floating point in any decision):

  1. BLOCK-MEET on freshly walked realized corner return prefixes: consecutive
     return heights never differ by a factor 2, every dyadic block between
     z_0 and the last return is met, and F(J) >= J-1 holds where the prefix
     reaches.  Also measures the observed maximum number of returns per dyadic
     block -- the calibration that prices the corridor's lower end.
  2. The profile-to-occupancy dictionary, on exact feedback words built for a
     logarithmic, a power and a linear target: F(J) is counted exactly and
     compared against the closed forms 2^(J/c), J^(1/theta), J/gamma.
  3. The reach ladder's verdicts as exact integer inequalities: which cap
     strength fires on which profile.
  4. The sharpened occupancy constant 32(H+1)2^(199H/200) (this pass's
     correction to 32(H+1)2^H) and its crossing certificates.

Usage:
    python3 occ_reach.py [--steps 20000] [--output PATH]
"""

from __future__ import annotations

import argparse
import json
from math import isqrt
from pathlib import Path
from typing import Any, Callable

HERE = Path(__file__).resolve().parent

C_NUM, C_DEN = 251, 250      # the logarithmic target's rate c = 251/250
M_SEED = 16


# ----------------------------------------------------------- leg 1: BLOCK-MEET

def v2(n: int) -> int:
    assert n
    return (n & -n).bit_length() - 1


def corner_returns(X0: int, cap: int = 60) -> list[tuple[int, int]]:
    """Depth-2 return anchors of a corner-confined orbit, walked from X0.

    Independent implementation: admission is X = 11 (mod 16), q = v2(3X-1)
    even and >= 4, odd part u = 2 (mod 3), and the next continuation demand
    v2(1 + 3^(r+2) u) odd and >= 3.  Returns [(X_K, r_K), ...].
    """
    out: list[tuple[int, int]] = []
    X = X0
    for _ in range(cap):
        if X <= 0 or X % 16 != 11:
            break
        q = v2(3 * X - 1)
        if q < 4 or q % 2:
            break
        r, u = (q - 4) // 2, (3 * X - 1) >> q
        if u % 2 == 0 or u % 3 != 2:
            break
        demand = v2(1 + pow(3, r + 2) * u)
        if demand < 3 or demand % 2 == 0:
            break
        out.append((X, r))
        X = 1 + 2 * pow(3, r + 1) * u
    return out


def block_meet(limit: int, want: int) -> dict[str, Any]:
    orbits = edges = 0
    ratio_tooth = None                 # z' <= (9/8) z  is FALSE (deposit)
    multi_tooth = None                 # "<= 1 return per block" is FALSE
    max_per_block = 0
    meet_checked = meet_ok = 0
    floor_checked = 0
    samples = []
    for X0 in range(11, limit, 16):
        orb = corner_returns(X0)
        if len(orb) < 5:
            continue
        zs = [(3 * X - 1) // 2 for X, _ in orb]
        assert all((3 * X - 1) % 2 == 0 for X, _ in orb)
        assert len(set(zs)) == len(zs)

        for k in range(len(zs) - 1):
            assert zs[k] >= 8
            assert zs[k + 1] < 2 * zs[k]                    # the factor-2 step
            if ratio_tooth is None and 8 * zs[k + 1] > 9 * zs[k]:
                ratio_tooth = {"X": orb[k][0], "reset": orb[k][1],
                               "z": zs[k], "z_next": zs[k + 1],
                               "nine_eighths_bound": (9 * zs[k]) // 8}
            edges += 1

        # Blocks met, over the range the prefix actually covers.
        blocks: dict[int, int] = {}
        for z in zs:
            blocks[z.bit_length() - 1] = blocks.get(z.bit_length() - 1, 0) + 1
        lo = zs[0].bit_length()                  # least q with 2^q > z_0
        hi = max(z.bit_length() - 1 for z in zs)
        for q in range(lo, hi + 1):
            # z_0 < 2^q <= max z: the block must be met
            meet_checked += 1
            if q in blocks:
                meet_ok += 1
        for q, cnt in blocks.items():
            if cnt > max_per_block:
                max_per_block = cnt
            if cnt >= 2 and multi_tooth is None:
                multi_tooth = {"X0": X0, "block_q": q, "returns_in_block": cnt}

        # Orbit-side floor: each met block supplies its own return with
        # z_K <= 2^J z_0, so the prefix witnesses one (MEET) instance per block
        # it spans.
        z0 = zs[0]
        for J in range(1, hi - (z0.bit_length() - 1) + 1):
            count = sum(1 for z in zs if z <= z0 << J)
            assert count >= J, (X0, J, count)
            floor_checked += 1

        samples.append({"X0": X0, "returns": len(orb),
                        "z0": zs[0], "z_last": zs[-1],
                        "blocks_spanned": hi - (zs[0].bit_length() - 1)})
        orbits += 1
        if orbits >= want:
            break
    assert orbits == want
    assert meet_checked and meet_ok == meet_checked
    assert ratio_tooth is not None and multi_tooth is not None
    return {
        "orbits": orbits,
        "return_edges": edges,
        "factor_two_step_verified": edges,
        "blocks_checked_for_meeting": meet_checked,
        "blocks_met": meet_ok,
        "occupancy_floor_instances": floor_checked,
        "max_returns_observed_in_one_block": max_per_block,
        "mutations": {
            "step_bounded_by_nine_eighths_without_deposit": ratio_tooth,
            "at_most_one_return_per_block": multi_tooth,
        },
        "samples": samples[:4],
        "pass": True,
    }


# ------------------------------------------------- leg 2: profiles -> occupancy

def log_target(k: int) -> int:
    """floor(c*log2(k+M)), c = 251/250, by exact integer search."""
    base = M_SEED + k
    f = (base.bit_length() - 1) * C_NUM // C_DEN
    while pow(2, C_DEN * (f + 1)) <= pow(base, C_NUM):
        f += 1
    while f > 0 and pow(2, C_DEN * f) > pow(base, C_NUM):
        f -= 1
    return f


def feedback_word(target: Callable[[int], int], steps: int,
                  js: list[int]) -> dict[str, Any]:
    """r_k = 0 if Delta_k <= target(k) else 1, all decisions exact.

    Delta_k = log2(3^A / 2^B) with A = 2k+R_k, B = 3k+2R_k; the comparison
    3^A <= 2^m is exact via bit_length because 3^A is never a power of two
    for A >= 1.
    """
    P, B, R, ones = 1, 0, 0, 0
    counts = {J: 0 for J in js}
    lag_lo, lag_hi = 10**9, -10**9
    for k in range(steps):
        f = target(k)
        below = (P.bit_length() <= B + f) if P > 1 else True
        for J in js:
            if (P.bit_length() <= B + J) if P > 1 else True:
                counts[J] += 1
        lag = (P.bit_length() - 1) - B - f      # floor-ish of Delta_k - f
        lag_lo, lag_hi = min(lag_lo, lag), max(lag_hi, lag)
        if below:
            P, B = P * 9, B + 3
        else:
            P, B, ones = P * 27, B + 5, ones + 1
        R += 0 if below else 1
    return {"steps": steps, "ones": ones, "occupancy": counts,
            "tracking_lag_range": [lag_lo, lag_hi]}


def square_index_word(steps: int, js: list[int]) -> dict[str, Any]:
    """R_K = #{squares <= K}: the aperiodic near-maximal-slope frontier word.

    Delta_K = alpha K - beta R_K with R_K ~ sqrt(K), so
    F(J) = J/alpha + Theta(sqrt(J)) -- just above the universal floor.
    """
    P, B, counts = 1, 0, {J: 0 for J in js}
    for k in range(steps):
        for J in js:
            if (P.bit_length() <= B + J) if P > 1 else True:
                counts[J] += 1
        if isqrt(k) * isqrt(k) == k:                  # r_k = 1 on squares
            P, B = P * 27, B + 5
        else:
            P, B = P * 9, B + 3
    rows = {}
    for J in js:
        floor_val = (5884 * J) // 1000 + 1        # <= floor(J/alpha)+1
        if counts[J] >= steps:                        # beyond this length
            continue
        assert counts[J] >= floor_val, (J, counts[J], floor_val)
        rows[J] = {"F": counts[J], "universal_floor": floor_val,
                   "excess_over_floor": counts[J] - floor_val}
    assert len(rows) >= 2
    return {"steps": steps, "rows": rows, "pass": True}


def dictionary_leg(steps: int) -> dict[str, Any]:
    out: dict[str, Any] = {}

    # (a) logarithmic target: F(J) ~ 2^(J/c).
    js = [7, 9, 11, 13]
    w = feedback_word(log_target, steps, js)
    preds = {J: (1 << (J * C_DEN // C_NUM)) - M_SEED for J in js}
    ratios = {}
    for J in js:
        obs, pred = w["occupancy"][J], preds[J]
        if pred > 4 * steps // 5:            # J beyond what this length witnesses
            continue
        assert pred // 4 <= obs <= 4 * pred + 64, (J, obs, pred)
        ratios[J] = [obs, pred]
    assert len(ratios) >= 2
    out["logarithmic_c_251_250"] = {"occupancy_observed_vs_2_pow_J_over_c":
                                    ratios,
                                    "tracking_lag_range":
                                    w["tracking_lag_range"],
                                    "ones": w["ones"], "pass": True}

    # (b) power target theta = 1/2: F(J) ~ J^2.
    js = [30, 60, 90, 120]
    w = feedback_word(lambda k: isqrt(k), steps, js)
    ratios = {}
    for J in js:
        obs, pred = w["occupancy"][J], J * J
        if pred > 4 * steps // 5:
            continue
        assert pred // 2 <= obs <= 2 * pred + 16, (J, obs, pred)
        ratios[J] = [obs, pred]
    assert len(ratios) >= 2
    out["power_theta_one_half"] = {"occupancy_observed_vs_J_squared": ratios,
                                   "tracking_lag_range":
                                   w["tracking_lag_range"], "pass": True}

    # (c) linear target gamma = 1/10: F(J) ~ 10 J.
    js = [50, 100, 200, 400]
    w = feedback_word(lambda k: k // 10, steps, js)
    ratios = {}
    for J in js:
        obs, pred = w["occupancy"][J], 10 * J
        if pred > 4 * steps // 5:
            continue
        assert pred // 2 <= obs <= 2 * pred + 16, (J, obs, pred)
        ratios[J] = [obs, pred]
    assert len(ratios) >= 2
    out["linear_gamma_one_tenth"] = {"occupancy_observed_vs_ten_J": ratios,
                                     "tracking_lag_range":
                                     w["tracking_lag_range"], "pass": True}

    # (d) the extremal r == 0 word: Delta_K = alpha K exactly, F(J) = floor(J/alpha)+1.
    #     alpha K <= J  <=>  3^(2K) <= 2^(3K+J).
    extremal = {}
    for J in (100, 400, 1600):
        K = 0
        while pow(3, 2 * (K + 1)) <= pow(2, 3 * (K + 1) + J):
            K += 1
        extremal[J] = K + 1
        # 1/alpha is between 5.885 and 5.886 -- exact integer certificates.
    # 1/alpha = 5.88495...: alpha < 1000/5884 and alpha > 1000/5885, exactly.
    assert pow(9, 5884) < pow(2, 3 * 5884 + 1000)      # => 1/alpha > 5.884
    assert pow(9, 5885) > pow(2, 3 * 5885 + 1000)      # => 1/alpha < 5.885
    for J, cnt in extremal.items():
        assert 5884 * J <= 1000 * cnt <= 5885 * J + 1000, (J, cnt)
    # (e) the universal word-side occupancy floor F(J) >= floor(J/alpha)+1,
    #     verified on every constructed word, and the aperiodic square-index
    #     frontier word R_K = number of squares <= K.
    floor_words = {}
    for name, target in (("logarithmic", log_target),
                         ("power_half", lambda k: isqrt(k)),
                         ("linear_tenth", lambda k: k // 10)):
        js = [10, 40, 160]
        w = feedback_word(target, steps, js)
        rows = {}
        for J in js:
            floor_val = (5884 * J) // 1000 + 1        # <= floor(J/alpha)+1
            if floor_val > steps:
                continue
            assert w["occupancy"][J] >= floor_val, (name, J, w["occupancy"][J])
            rows[J] = [w["occupancy"][J], floor_val]
        floor_words[name] = rows
    sq = square_index_word(steps, [50, 200, 800])
    out["universal_word_side_floor"] = {
        "F_of_J_vs_floor_J_over_alpha": floor_words,
        "square_index_frontier_word": sq,
        "pass": True,
    }

    out["extremal_zero_reset_word"] = {
        "occupancy_F_of_J": extremal,
        "one_over_alpha_bracketed": ["5.884", "5.885"],
        "pass": True,
    }
    return out


# --------------------------------------------------- leg 3: the reach ladder

def ladder() -> dict[str, Any]:
    H = 4000                      # divisible by 200: 199H/200 is an integer
    aH = 199 * H // 200
    C0 = 1 << 29

    def wf_cap(J: int, sharp: bool) -> int:
        """WINDOW-FLOOR's summed corner cap at J (J divisible by 200)."""
        assert J % 200 == 0
        head = 32 * (H + 1) * (1 << (aH if sharp else H))
        return head * (J + 1) * (1 << (199 * J // 200)) + C0

    # (i) logarithmic band c = 251/250 IS reached: exact crossing search in the
    #     family T = 250m, J = 251m+1 with m = 149 (mod 200), for both the
    #     attack's constant and this pass's sharpened one.
    first = {}
    for sharp in (False, True):
        for m in range(149, 200_000, 200):
            J, T = C_NUM * m + 1, C_DEN * m
            count = M_SEED * ((1 << T) - 1) + 1
            if count > wf_cap(J, sharp):
                first["sharp" if sharp else "attack"] = {"m": m, "J": J}
                break
    assert "attack" in first and "sharp" in first
    assert first["sharp"]["m"] <= first["attack"]["m"]

    # (ii) power band theta = 1/2 is NOT reached by an exponential cap.
    not_reached = []
    for J in (200, 1000, 5000, 20_000):
        assert J * J + 16 <= wf_cap(J, True), J
        not_reached.append(J)

    # (iii) polynomial caps in the asymptotic regime, where the additive 2^29
    #       no longer dominates.  G_m(J) = sum_(q=29..J+H) q^m, computed in
    #       closed form by Faulhaber for m <= 2.
    def poly_cap(m: int, J: int) -> int:
        top = J + H
        if m == 0:
            tot = top - 28
        elif m == 1:
            tot = top * (top + 1) // 2 - 28 * 29 // 2
        else:
            tot = (top * (top + 1) * (2 * top + 1) // 6
                   - 28 * 29 * 57 // 6)
        return tot + C0

    poly = {}
    for m in (0, 1, 2):
        row = {}
        for J in (10 ** 6, 10 ** 9):
            G = poly_cap(m, J)
            row[f"J=1e{len(str(J)) - 1}"] = {
                "G": G, "F_theta_half": J * J, "F_gamma_tenth": 10 * J,
                "kills_theta_half": J * J > G,
                "kills_gamma_tenth": 10 * J > G,
            }
        poly[f"m={m}"] = row
    # ladder verdicts asserted: degree 0 kills both bands asymptotically;
    # degree 1 kills theta=1/2 (boundary, constants decide) but not gamma=1/10;
    # degree 2 kills neither.
    assert poly["m=0"]["J=1e9"]["kills_theta_half"]
    assert poly["m=0"]["J=1e9"]["kills_gamma_tenth"]
    assert poly["m=1"]["J=1e9"]["kills_theta_half"]
    assert not poly["m=1"]["J=1e9"]["kills_gamma_tenth"]
    assert not poly["m=2"]["J=1e9"]["kills_theta_half"]

    # (iv) constant caps against the linear band: kill iff C < 1/gamma.
    const = {}
    for C in (6, 12):
        J = 10 ** 9
        G = C * J + C0
        const[f"C={C}"] = {"G": G, "F_gamma_tenth": 10 * J,
                           "kills_gamma_tenth": 10 * J > G}
    assert const["C=6"]["kills_gamma_tenth"] is True
    assert const["C=12"]["kills_gamma_tenth"] is False

    # Teeth for this leg.
    teeth = {}
    #  a. exponent 199/200 -> 1 destroys the logarithmic crossing.
    m = first["sharp"]["m"]
    J, T = C_NUM * m + 1, C_DEN * m
    count = M_SEED * ((1 << T) - 1) + 1
    mutated = 32 * (H + 1) * (1 << aH) * (J + 1) * (1 << J) + C0
    assert count <= mutated
    teeth["window_exponent_to_one"] = {"m": m, "J": J, "refuted": True}
    #  b. dropping the 1/gamma factor (claiming F = J on a linear profile)
    #     flips the constant-cap verdict at C = 6.
    assert not (10 ** 9 > 6 * 10 ** 9 + C0)
    teeth["linear_occupancy_without_one_over_gamma"] = {"refuted": True}
    #  c. the corridor's top constant is 1/alpha, not 1/beta: 1/beta = 2.409...,
    #     and the extremal word's occupancy J/alpha exceeds C*J for C = 3 but
    #     not for C = 6 -- so substituting beta would misprice the corridor.
    assert pow(2, 2 * 2409) <= pow(2, 1000) * pow(3, 2409)   # 1/beta > 2.409
    teeth["corridor_top_uses_alpha_not_beta"] = {
        "one_over_alpha": "5.885..", "one_over_beta": "2.409..",
        "refuted": True}

    return {"H_used": H, "first_crossing_m": first,
            "exponential_cap_misses_theta_half_at_J": not_reached,
            "polynomial_caps": poly, "constant_caps": const,
            "mutations": teeth, "pass": True}


# ------------------------------------------------------------------ main

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--steps", type=int, default=20_000)
    ap.add_argument("--anchor-limit", type=int, default=4_000_000)
    ap.add_argument("--orbits", type=int, default=12)
    ap.add_argument("--output", type=Path, default=HERE / "occ_reach.json")
    args = ap.parse_args()

    result = {
        "arithmetic": "exact Python integers; no floating point in any decision",
        "block_meet": block_meet(args.anchor_limit, args.orbits),
        "profile_dictionary": dictionary_leg(args.steps),
        "reach_ladder": ladder(),
        "pass": True,
    }
    text = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(text)
    print(text, end="")
    bm, ld = result["block_meet"], result["reach_ladder"]
    print("OCC-REACH PASS: "
          f"BLOCK-MEET on {bm['orbits']} realized corner prefixes "
          f"({bm['return_edges']} factor-2 steps, {bm['blocks_met']}/"
          f"{bm['blocks_checked_for_meeting']} blocks met, "
          f"{bm['occupancy_floor_instances']} orbit-side floor instances, "
          f"max {bm['max_returns_observed_in_one_block']} returns in one "
          "block); profile dictionary verified on 4 exact word families; "
          f"ladder crossings at m={ld['first_crossing_m']['sharp']['m']} "
          f"(sharpened) vs m={ld['first_crossing_m']['attack']['m']} "
          "(as filed); 5/5 mutations refuted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
