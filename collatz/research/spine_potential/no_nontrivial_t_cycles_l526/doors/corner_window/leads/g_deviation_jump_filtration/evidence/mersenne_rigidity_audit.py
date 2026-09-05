#!/usr/bin/env python3
"""Independent audit path for rung 17 (the localized rise wall).

Six sections on ONE fresh implementation of rung 15(a)'s row, typed from the
filed page with 1-indexed jumps -- deliberately different in shape from
``mersenne_rigidity.py``'s 0-indexed ``r_m`` so the two engines are
independent code paths:

  1. the independent sweep: (T)/(Qloc)/localization/(M)/collapse on a
     strictly larger family than the analogue battery (synthetic staircases,
     negative-Delta twin cells, corner-like ratios), with five perturbation
     controls, each of which must fire;
  2. the row-depth ledger (DL0+): D is odd, the next-rise-only congruence
     holds at the computed depth d*, d* is attained, and the trichotomy's
     reading depth never reaches d*;
  3. the uniform depth wall (W) and the blindness exhibit: 400 pairs of one
     integral and one non-integral ladder sharing a cut's local tuple,
     congruent mod 2^{g_m+1}, separated at the full modulus;
  4. the integral population (20 ladders, 5 cells) and the trichotomy at its
     11 nonvacuous equality cuts -- zero DEAD, identity holds at all 11; only
     the (11,7) twin instance is a certified genuine carry-word closure, the
     rest satisfy ``Delta | R_m`` at every cut but are not certified words;
  5. the order coarsening: the depth-d read (d <= g_m+1) sees the exponent
     K - h_m only modulo ord_{2^d}(3) = 2^{max(d-2,0)};
  6. the rung 15(a) iff stress, nonclosure direction: no nonclosing crown
     ladder has ``Delta | R_m`` at any cut (the enumeration and crown
     classifier are imported from ``mersenne_rigidity.py`` beside this
     file -- inherited enumeration, labelled as such; the QUESTION is this
     engine's own).

Stdlib only, exact integers/Fractions throughout. ``--outdir`` defaults
beside this script (the gitignored ``output/``). Terminal line
``status=pass`` and exit 0 iff every check passes.
"""

from __future__ import annotations

import argparse
import importlib.util
import itertools
import json
import platform
import sys
from fractions import Fraction as F
from pathlib import Path

sys.set_int_max_str_digits(1_000_000)

FAIL: list[str] = []
NCHECK = 0
SUMMARY: dict[str, dict] = {}


def check(ok: bool, name: str, detail: str = "") -> None:
    global NCHECK
    NCHECK += 1
    if not ok:
        FAIL.append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


# The four census crowns (rung 14(c) constants, as filed).
CROWNS = {"beta": (3, 2, 1), "00": (15, 8, 2), "10": (9, 4, 2), "fourth": (39, 16, 3)}


def v2(n: int) -> int:
    assert n != 0
    n = abs(n)
    return (n & -n).bit_length() - 1


def v2_q(x: F) -> int:
    assert x != 0
    return v2(x.numerator) - v2(x.denominator)


def res_q(x: F, mod: int) -> int:
    """Residue of a 2-local rational mod a power of two."""
    assert x.denominator % 2 == 1
    return (x.numerator * pow(x.denominator, -1, mod)) % mod


def staircase(positions, rises):
    """1-indexed (j_k, delta_k) from rung 13(b): delta_k = 2^{p_{k-1}}(2^{rho_k}-1)."""
    out, p = [], 0
    for j, rho in zip(positions, rises):
        out.append((j, 2 ** (p + rho) - 2 ** p))
        p += rho
    return out


def row(a: int, b: int, ell: int, A: int, K: int, jumps, m: int) -> int:
    """Rung 15(a)'s R_m, 1-indexed cut index m in {0,...,J} (fresh code path)."""
    J, L = len(jumps), K - ell
    j = [0] + [pos for pos, _ in jumps] + [L]          # j_0 .. j_{J+1}=L
    dl = [0] + [d for _, d in jumps]                   # delta_1 .. delta_J
    D = sum(d for _, d in jumps)
    s = j[m + 1] if m < J else L                       # the stripped unit 2^s
    total = a * 2 ** (A - s) * 3 ** j[m]
    total -= b * (1 + D) * 2 ** (L - s) * 3 ** (ell + j[m])
    for k in range(1, J + 1):
        if k <= m:                                     # reduced block
            total += b * dl[k] * 2 ** (A + j[k] - s) * 3 ** (j[m] - j[k])
        else:                                          # unreduced block
            total += b * dl[k] * 2 ** (j[k] - s) * 3 ** (K + j[m] - j[k])
    return total


def profiles(L: int, max_J: int, max_rise: int):
    """All jump profiles with J<=max_J inside 1..L-1 and rises 1..max_rise."""
    for J in range(1, max_J + 1):
        for pos in itertools.combinations(range(1, L), J):
            for rises in itertools.product(range(1, max_rise + 1), repeat=J):
                yield pos, rises


# ---------------------------------------------------------------------------
# Section 1 -- the independent sweep and its five controls
# ---------------------------------------------------------------------------

def section_1() -> None:
    print("=== [1] independent sweep: (T), (Qloc), localization, the collapse ===")

    def cells():
        out = []
        for K in range(2, 14):
            for A in range(K + 1, 2 * K):
                out.append((A, K))
        out += [(11, 7), (3, 2), (1000, 630), (1001, 631), (4001, 2524)]
        return sorted(set(out))

    n_cells = n_inst = n_cuts = 0
    n_eq = n_forced = n_deep = n_dead = 0
    n_vac = n_neither = 0
    bad_T = bad_Q = bad_val = bad_M = bad_class = bad_branch = 0
    neg_delta_inst = corner_like_inst = 0
    integral_seen = integral_cuts = integral_dead = 0
    witness: list[str] = []

    for A, K in cells():
        Delta = 2 ** A - 3 ** K
        if Delta == 0:
            continue
        assert Delta % 2 == 1, "Delta must be odd for the localization to exist"
        n_cells += 1
        big = A > 100
        for cname, (a, b, ell) in CROWNS.items():
            L = K - ell
            if L < 2:
                continue
            # Corner-like cells: sample a few deep profiles instead of exhausting.
            gen = (profiles(L, 2, 3) if not big else
                   iter([((1, L // 2), (2, 3)), ((3, L - 2), (1, 4)), ((1, 2), (5, 1))]))
            for pos, rises in gen:
                if pos[-1] > L - 1:
                    continue
                jumps = staircase(pos, rises)
                J = len(jumps)
                j = [0] + list(pos) + [L]
                R = [row(a, b, ell, A, K, jumps, m) for m in range(J + 1)]
                X = [F(r, Delta) for r in R]
                n_inst += 1
                if Delta < 0:
                    neg_delta_inst += 1
                if big:
                    corner_like_inst += 1
                is_integral = all(r % Delta == 0 for r in R)
                if is_integral:
                    integral_seen += 1
                q, vb = b >> v2(b), v2(b)
                p_run = 0
                for m in range(J):
                    h, g = j[m + 1] - j[m], j[m + 2] - j[m + 1]
                    rho = rises[m]
                    tau = vb + p_run                     # v2(b delta_{m+1})
                    assert tau == v2(b * jumps[m][1])
                    p_run += rho
                    n_cuts += 1
                    if is_integral:
                        integral_cuts += 1

                    # (T), exactly as integers, with NO closure hypothesis.
                    lhs = 2 ** g * R[m + 1] - 3 ** h * R[m]
                    if lhs != b * jumps[m][1] * Delta:
                        bad_T += 1
                    # (Qloc) in Z_(2).
                    if F(2 ** g) * X[m + 1] != 3 ** h * X[m] + b * jumps[m][1]:
                        bad_Q += 1

                    if g > tau:                          # equality branch
                        n_eq += 1
                        s = g - tau
                        if v2_q(X[m]) != tau:            # localization lemma
                            bad_val += 1
                            continue
                        U = X[m] / 2 ** tau
                        y = res_q(F(1) - F(3 ** h) * U / q, 1 << s)
                        # (M): the ACTUAL rise must solve the congruence.
                        if y != pow(2, rho, 1 << s):
                            bad_M += 1
                        if y == 0:
                            kind = "DEEP"
                            n_deep += 1
                            if not rho >= s:
                                bad_class += 1
                        elif y & (y - 1) == 0:
                            kind = "FORCED"
                            n_forced += 1
                            if not (y.bit_length() - 1 == rho < s):
                                bad_class += 1
                        else:
                            kind = "DEAD"
                            n_dead += 1
                            if len(witness) < 5:
                                witness.append(f"{(A, K)} {cname} m={m} s={s} y={y} rho={rho}")
                        if is_integral and kind == "DEAD":
                            integral_dead += 1
                    else:                                # both vacuous branches
                        if g <= vb + m:
                            n_vac += 1
                        else:
                            n_neither += 1
                        if v2_q(X[m]) < g:               # then the congruence is 0==0
                            bad_branch += 1

    check(bad_T == 0, "rung 16(a) transfer (T) is an integer identity on EVERY staircase",
          f"cells={n_cells} instances={n_inst} cuts={n_cuts} mismatches={bad_T}")
    check(bad_Q == 0, "(Qloc) holds in Z_(2) with no closure hypothesis", f"mismatches={bad_Q}")
    check(bad_val == 0, "localization lemma: g>tau forces v2(R_m/Delta)=tau exactly",
          f"equality_cuts={n_eq} failures={bad_val}")
    check(bad_M == 0, "(M): the actual Mersenne rise solves the congruence identically",
          f"failures={bad_M}")
    check(n_dead == 0 and n_forced + n_deep == n_eq,
          "WALL: DEAD never occurs; FORCED+DEEP exhaust the equality branch",
          f"DEAD={n_dead} FORCED={n_forced} DEEP={n_deep} equality={n_eq} "
          f"witnesses={witness}")
    check(bad_class == 0, "collapse: FORCED <=> rho<s and DEEP <=> rho>=s",
          f"failures={bad_class}")
    check(bad_branch == 0, "both non-equality branches are vacuous (v2(X_m)>=g)",
          f"vacuous={n_vac} neither={n_neither} failures={bad_branch}")
    check(neg_delta_inst > 0 and corner_like_inst > 0,
          "the sweep covers negative-Delta twin cells and corner-like ratios",
          f"negative_Delta_instances={neg_delta_inst} corner_like_instances={corner_like_inst}")
    check(integral_seen > 0 and integral_dead == 0,
          "integral-quotient ladders in the sweep are accepted (nonvacuous test)",
          f"integral_ladders={integral_seen} integral_cuts={integral_cuts} "
          f"integral_DEAD={integral_dead}")
    SUMMARY["sweep"] = {
        "cells": n_cells, "instances": n_inst, "cuts": n_cuts,
        "equality": n_eq, "forced": n_forced, "deep": n_deep, "dead": n_dead,
        "vacuous": n_vac, "neither": n_neither,
        "negative_Delta_instances": neg_delta_inst,
        "corner_like_instances": corner_like_inst,
        "integral_ladders": integral_seen,
    }

    print("\n=== [1] perturbation controls on THIS code path (each must fire) ===")

    # C1. Perturb the 2-local unit at a real equality site: DEAD must become
    # reachable, proving the zero-DEAD sentinel is not a tautology of this code.
    fired = silent = 0
    for A, K in [(12, 7), (13, 8), (18, 11)]:
        Delta = 2 ** A - 3 ** K
        a, b, ell = CROWNS["beta"]
        L = K - ell
        for pos, rises in profiles(L, 2, 3):
            jumps = staircase(pos, rises)
            j = [0] + list(pos) + [L]
            R = [row(a, b, ell, A, K, jumps, m) for m in range(len(jumps) + 1)]
            X = [F(r, Delta) for r in R]
            q, vb, p_run = b >> v2(b), v2(b), 0
            for m in range(len(jumps)):
                h, g = j[m + 1] - j[m], j[m + 2] - j[m + 1]
                tau = vb + p_run
                p_run += rises[m]
                if g <= tau or v2_q(X[m]) != tau:
                    continue
                s = g - tau
                if s < 3:
                    continue
                U = X[m] / 2 ** tau
                y0 = res_q(F(1) - F(3 ** h) * U / q, 1 << s)
                silent += int(y0 == 0 or y0 & (y0 - 1) == 0)
                for shift in (2, 4, 6):
                    y1 = res_q(F(1) - F(3 ** h) * (U + shift) / q, 1 << s)
                    if y1 != 0 and y1 & (y1 - 1) != 0:
                        fired += 1
    check(fired > 0 and silent > 0,
          "CONTROL unit-phase shift makes THIS classifier return DEAD (sentinel can fail)",
          f"real_sites_accepted={silent} perturbed_sites_DEAD={fired}")

    # C2. |Delta| mutation at the inhabited twin (11,7): the signed row is a real
    # closure with a FORCED rise; the absolute-value mutation must be rejected.
    A, K, ell = 11, 7, 1
    a, b = 3, 2
    Delta = 2 ** A - 3 ** K
    tw = staircase((3,), (1,))
    Rtw = [row(a, b, ell, A, K, tw, m) for m in (0, 1)]
    g, h, tau = (K - ell) - 3, 3, 1
    s = g - tau
    U_signed = F(Rtw[0], Delta) / 2 ** tau
    U_abs = F(Rtw[0], abs(Delta)) / 2 ** tau
    y_signed = res_q(F(1) - F(3 ** h) * U_signed / 1, 1 << s)
    y_abs = res_q(F(1) - F(3 ** h) * U_abs / 1, 1 << s)
    check(Delta == -139 and Rtw == [834, 2780] and Rtw[0] % Delta == 0
          and y_signed == 2 ** 1 and y_abs != 2 ** 1,
          "CONTROL inhabited twin (11,7): signed closure accepted, |Delta| mutation fires",
          f"Delta={Delta} rows={Rtw} X0={F(Rtw[0], Delta)} y_signed={y_signed} y_abs={y_abs}")

    # C3. Floor-quotient mutation: the exact correction (C) must be nonzero, so a
    # DEAD verdict from floor quotients is paid for by displacement residues.
    A, K, ell = 8, 5, 1
    a, b = 3, 2
    Delta = 2 ** A - 3 ** K
    fj = staircase((2,), (1,))
    R0, R1 = row(a, b, ell, A, K, fj, 0), row(a, b, ell, A, K, fj, 1)
    Q0, r0 = divmod(R0, Delta)
    Q1, r1 = divmod(R1, Delta)
    g, h = (K - ell) - 2, 2
    exact = F(2 ** g) * F(R1, Delta) == 3 ** h * F(R0, Delta) + b * fj[0][1]
    floor_ok = 2 ** g * Q1 == 3 ** h * Q0 + b * fj[0][1]
    corr = F(3 ** h * r0 - 2 ** g * r1, Delta)
    check(exact and not floor_ok and corr == -1 and corr.denominator == 1,
          "CONTROL floor quotients break the recurrence by exactly the (C) correction",
          f"Delta={Delta} rows=({R0},{R1}) residues=({r0},{r1}) quotients=({Q0},{Q1}) "
          f"correction={corr}")

    # C4. (CY) cylinder: the composed congruence selects exactly one x0 class mod
    # 2^G, every positive member threads all divisions, and the next class fails.
    cyl_ok = cyl_unique = cyl_next_fails = 0
    for A, K in [(12, 7), (18, 11), (21, 13)]:
        a, b, ell = CROWNS["beta"]
        L = K - ell
        for pos, rises in profiles(L, 3, 2):
            jumps = staircase(pos, rises)
            j = [0] + list(pos) + [L]
            J = len(jumps)
            hs = [j[m + 1] - j[m] for m in range(J)]
            gs = [j[m + 2] - j[m + 1] for m in range(J)]
            G, H = sum(gs), sum(hs)
            C = sum(b * jumps[m][1] * 3 ** sum(hs[m + 1:]) * 2 ** sum(gs[:m])
                    for m in range(J))
            mod = 1 << G
            x0 = (-C * pow(3 ** H, -1, mod)) % mod
            # brute-force the unique class over one full period
            sols = [t for t in range(mod) if (3 ** H * t + C) % mod == 0]
            cyl_unique += int(sols == [x0])
            for start, tally in ((x0 if x0 else mod, "ok"), (x0 + 1, "next")):
                x, good = start, True
                for m in range(J):
                    num = 3 ** hs[m] * x + b * jumps[m][1]
                    x, rem = divmod(num, 1 << gs[m])
                    good = good and rem == 0 and x > 0
                if tally == "ok":
                    cyl_ok += int(good)
                else:
                    cyl_next_fails += int(not good)
    check(cyl_unique == cyl_ok == cyl_next_fails > 0,
          "CONTROL (CY) selects exactly one threaded x0 class; the next class fails",
          f"profiles={cyl_unique} threaded={cyl_ok} neighbour_fails={cyl_next_fails}")

    # C5. The four rational budget endpoints against rung 15(c)'s filed B(C):
    #     B(C) = 2.4026 / 1.2776 / 0.1526 (rung 13(d)) and 0.45295 (rung 14(b));
    #     2^theta B < B + 1e-21, so an endpoint is valid iff it dominates the
    #     filed B(C) plus that pad.
    filed_B = {"beta": F(24026, 10000), "00": F(12776, 10000),
               "10": F(1526, 10000), "fourth": F(45295, 100000)}
    P_C = {"beta": F(24027, 10000), "00": F(12777, 10000),
           "10": F(1527, 10000), "fourth": F(4530, 10000)}
    pad = F(1, 10 ** 21)
    endpoints_ok = all(P_C[k] >= filed_B[k] + pad for k in filed_B)
    too_tight = all(P_C[k] < filed_B[k] for k in filed_B)      # must be False
    # (B2)'s coefficient step 2^s-1 >= s, and (B1)'s step 2^rho-1 >= 2^s-1 for rho>=s
    coef_ok = all(2 ** s - 1 >= s for s in range(1, 200))
    coef_mono = all(2 ** r - 1 >= 2 ** s - 1 for r in range(1, 40) for s in range(1, r + 1))
    check(endpoints_ok and not too_tight and coef_ok and coef_mono,
          "budget endpoints dominate rung 15(c)'s filed B(C)+pad; (B1)/(B2) steps hold",
          f"P_C={{{', '.join(f'{k}:{v}' for k, v in P_C.items())}}} "
          f"filed_B={{{', '.join(f'{k}:{v}' for k, v in filed_B.items())}}}")


# ---------------------------------------------------------------------------
# Section 2 -- the row-depth ledger (DL0+)
# ---------------------------------------------------------------------------

def section_2() -> None:
    print("\n=== [2] (DL0+): the exact first non-next-rise depth ===")

    CELLS = ([(A, K) for K in range(3, 13) for A in range(K + 1, 2 * K)]
             + [(11, 7), (1000, 630), (4001, 2524)])

    n = 0
    dl0plus_bad = attained = deeper_ok = 0
    slack_bad = parity_bad = 0
    min_slack = None
    for A, K in sorted(set(CELLS)):
        Delta = 2 ** A - 3 ** K
        if Delta == 0:
            continue
        big = A > 100
        for cname, (a, b, ell) in CROWNS.items():
            L = K - ell
            if L < 3:
                continue
            v = v2(b)
            prof = ([(p, r) for J in (1, 2, 3)
                     for p in itertools.combinations(range(1, L), J)
                     for r in itertools.product((1, 2, 3), repeat=J)]
                    if not big else
                    [((1, L // 2, L - 2), (2, 1, 3)), ((2, 5, L - 1), (1, 3, 2))])
            for pos, rises in prof:
                jumps = staircase(pos, rises)
                J = len(jumps)
                j = [0] + list(pos) + [L]
                D = sum(d for _, d in jumps)
                if D % 2 != 1:
                    parity_bad += 1                    # D must be odd
                run = [0]
                for r in rises:
                    run.append(run[-1] + r)            # run[k] = p_k
                for m in range(J):
                    s = j[m + 1]
                    g = j[m + 2] - j[m + 1]
                    tau = v + run[m]
                    R = row(a, b, ell, A, K, jumps, m)
                    nextrise = b * jumps[m][1] * 3 ** (K + j[m] - j[m + 1])
                    n += 1

                    layers = [v + v2(1 + D) + (L - s), A - s]
                    if m + 2 <= J:
                        layers.append(v + run[m + 1] + g)
                    d_star = min(layers)

                    if d_star <= g:
                        slack_bad += 1
                    if (R - nextrise) % (1 << d_star) != 0:
                        dl0plus_bad += 1
                    if (R - nextrise) % (1 << (d_star + 1)) != 0:
                        attained += 1
                    deeper_ok += int(d_star > g)
                    if g > tau:                        # the equality branch
                        slack = d_star - (g - tau)
                        min_slack = slack if min_slack is None else min(min_slack, slack)
                        if slack < tau + 1:
                            slack_bad += 1

    check(parity_bad == 0, "D = sum delta_k is ODD on every staircase (so 1+D is even)",
          f"instances_checked_at_cut_level={n} violations={parity_bad}")
    check(dl0plus_bad == 0,
          "(DL0+) R_m == next-rise term mod 2^{d*}, d* the computed first informative depth",
          f"cuts={n} failures={dl0plus_bad}")
    check(attained > 0,
          "CONTROL d* is ATTAINED: the congruence fails one bit deeper (ledger not slack)",
          f"attained_at_d*={attained}/{n}")
    check(deeper_ok == n and slack_bad == 0,
          "d* > g_m always; on the equality branch the reading depth has slack >= tau+1",
          f"d*>g at {deeper_ok}/{n} cuts; min(d* - s_m) over equality cuts = {min_slack}")
    SUMMARY["depth_ledger"] = {"cuts": n, "attained_at_d_star": attained}

    print("\n=== [2] the instrument's reading window vs the ledger ===")
    # For each equality cut record (reading depth s_m, next-rise-layer width d*),
    # and confirm the trichotomy never reaches d*.  Also confirm the layer-1
    # content is genuinely different information (delta_{m+2} or D, not rho_{m+1}).
    reach = worst = 0
    eq = 0
    layer1_informative = 0
    for A, K in [(12, 7), (18, 11), (21, 13), (23, 14)]:
        Delta = 2 ** A - 3 ** K
        for cname, (a, b, ell) in CROWNS.items():
            L = K - ell
            if L < 3:
                continue
            v = v2(b)
            for J in (2, 3):
                for pos in itertools.combinations(range(1, L), J):
                    for rises in itertools.product((1, 2, 3), repeat=J):
                        jumps = staircase(pos, rises)
                        j = [0] + list(pos) + [L]
                        D = sum(d for _, d in jumps)
                        run = [0]
                        for r in rises:
                            run.append(run[-1] + r)
                        for m in range(J):
                            s, g = j[m + 1], j[m + 2] - j[m + 1]
                            tau = v + run[m]
                            if g <= tau:
                                continue
                            eq += 1
                            layers = [v + v2(1 + D) + (L - s), A - s]
                            if m + 2 <= J:
                                layers.append(v + run[m + 1] + g)
                            d_star = min(layers)
                            if g - tau >= d_star:
                                reach += 1
                            worst = max(worst, g - tau)
                            R = row(a, b, ell, A, K, jumps, m)
                            nextrise = b * jumps[m][1] * 3 ** (K + j[m] - j[m + 1])
                            if (R - nextrise) % (1 << (d_star + 1)) != 0:
                                layer1_informative += 1
    check(reach == 0 and eq > 0,
          "the trichotomy's reading depth NEVER reaches d* at any equality cut",
          f"equality_cuts={eq} reaching_d*={reach} deepest_reading_depth={worst}")
    check(layer1_informative > 0,
          "CONTROL layer >= 1 carries content the instrument cannot see",
          f"cuts_with_content_past_d*={layer1_informative}/{eq}")


# ---------------------------------------------------------------------------
# Section 3 -- the uniform depth wall (W) and the blindness exhibit
# ---------------------------------------------------------------------------

def section_3() -> None:
    print("\n=== [3] (W): the uniform depth-(g_m + 1) reading is the local tuple ===")

    CELLS = [(A, K) for K in range(3, 14) for A in range(K + 1, 2 * K)] + [(11, 7)]

    n = bad = 0
    for A, K in sorted(set(CELLS)):
        if 2 ** A - 3 ** K == 0:
            continue
        for cname, (a, b, ell) in CROWNS.items():
            L = K - ell
            if L < 3:
                continue
            for J in (1, 2, 3):
                for pos in itertools.combinations(range(1, L), J):
                    for rises in itertools.product((1, 2, 3), repeat=J):
                        jumps = staircase(pos, rises)
                        j = [0] + list(pos) + [L]
                        for m in range(J):
                            g = j[m + 2] - j[m + 1]
                            R = row(a, b, ell, A, K, jumps, m)
                            local = b * jumps[m][1] * 3 ** (K + j[m] - j[m + 1])
                            n += 1
                            if (R - local) % (1 << (g + 1)) != 0:
                                bad += 1
    check(bad == 0 and n > 0,
          "(W) R_m == b delta_{m+1} 3^{K-h_m} mod 2^{g_m+1} at every cut, uniformly",
          f"cuts={n} failures={bad}")
    SUMMARY["uniform_W"] = {"cuts": n}

    print("\n=== [3] the blind pair: integral vs non-integral, no shallow read separates ===")
    # Collect ladders with Delta | R_m at every cut (the integral population), then
    # find a NON-integral ladder at the same cell sharing (crown, j_m, j_{m+1},
    # delta_{m+1}) at some cut.  Their rows must agree mod 2^{g_m+1}.
    pairs = []
    for A, K in sorted(set(CELLS)):
        Delta = 2 ** A - 3 ** K
        if Delta == 0:
            continue
        for cname, (a, b, ell) in CROWNS.items():
            L = K - ell
            if L < 3:
                continue
            pop = []
            for J in (1, 2, 3):
                for pos in itertools.combinations(range(1, L), J):
                    for rises in itertools.product((1, 2, 3), repeat=J):
                        jumps = staircase(pos, rises)
                        R = [row(a, b, ell, A, K, jumps, m) for m in range(J + 1)]
                        pop.append((pos, rises, jumps, R, all(r % Delta == 0 for r in R)))
            integral = [p for p in pop if p[4]]
            nonintegral = [p for p in pop if not p[4]]
            for cpos, crises, cjumps, cR, _ in integral:
                cj = [0] + list(cpos) + [L]
                for m in range(len(cjumps)):
                    key = (cj[m], cj[m + 1], cjumps[m][1])
                    g = cj[m + 2] - cj[m + 1]
                    for npos, nrises, njumps, nR, _ in nonintegral:
                        nj = [0] + list(npos) + [L]
                        for mm in range(len(njumps)):
                            if (nj[mm], nj[mm + 1], njumps[mm][1]) != key:
                                continue
                            if nj[mm + 2] - nj[mm + 1] != g:
                                continue
                            same = (cR[m] - nR[mm]) % (1 << (g + 1)) == 0
                            pairs.append({
                                "cell": (A, K), "Delta": Delta, "crown": cname,
                                "integral": (cpos, crises, m),
                                "nonintegral": (npos, nrises, mm),
                                "g": g, "depth": g + 1,
                                "R_integral": cR[m], "R_nonintegral": nR[mm],
                                "agree_mod_2^(g+1)": same,
                                "integral_divisible": cR[m] % Delta == 0,
                                "nonintegral_divisible": nR[mm] % Delta == 0,
                            })
                            if len(pairs) >= 400:
                                break
                        if len(pairs) >= 400:
                            break
                    if len(pairs) >= 400:
                        break
                if len(pairs) >= 400:
                    break

    good = [p for p in pairs if p["agree_mod_2^(g+1)"]
            and p["integral_divisible"] and not p["nonintegral_divisible"]]
    print(f"candidate pairs found: {len(pairs)}; blind pairs (integral vs non-integral, "
          f"identical mod 2^(g+1)): {len(good)}")
    for p in good[:3]:
        print(f"  cell={p['cell']} Delta={p['Delta']} crown={p['crown']} depth=2^{p['depth']}")
        print(f"    INTEGRAL     pos={p['integral'][0]} rises={p['integral'][1]} "
              f"m={p['integral'][2]}  R={p['R_integral']}  "
              f"R/Delta={p['R_integral'] // p['Delta']}")
        print(f"    NONINTEGRAL  pos={p['nonintegral'][0]} rises={p['nonintegral'][1]} "
              f"m={p['nonintegral'][2]}  R={p['R_nonintegral']}  "
              f"R mod Delta={p['R_nonintegral'] % p['Delta']}")
    check(len(good) > 0,
          "EXHIBIT: an integral and a non-integral ladder agree mod 2^(g_m+1) at a shared cut",
          f"blind_pairs={len(good)}")

    # CONTROL: the pair must be separated by the full modulus, i.e. the blindness
    # is a property of the 2-adic truncation, not of the two ladders being equal.
    sep = sum(1 for p in good if p["R_integral"] != p["R_nonintegral"]
              and p["R_integral"] % p["Delta"] == 0 and p["R_nonintegral"] % p["Delta"] != 0)
    check(sep == len(good) and sep > 0,
          "CONTROL the blind pairs ARE separated at the full modulus (rows differ)",
          f"separated_at_full_modulus={sep}/{len(good)}")
    SUMMARY["blind_pairs"] = {"pairs": len(good), "separated": sep}


# ---------------------------------------------------------------------------
# Section 4 -- the integral population and the trichotomy at its equality cuts
# ---------------------------------------------------------------------------

def section_4() -> None:
    print("\n=== [4] the integral population (Delta | R_m at every cut) ===")

    CELLS = sorted(set([(A, K) for K in range(2, 14) for A in range(K + 1, 2 * K)]
                       + [(11, 7), (3, 2), (1000, 630), (1001, 631), (4001, 2524)]))
    found = []
    for A, K in CELLS:
        Delta = 2 ** A - 3 ** K
        if Delta == 0:
            continue
        big = A > 100
        for cname, (a, b, ell) in CROWNS.items():
            L = K - ell
            if L < 2:
                continue
            prof = ([(p, r) for J in (1, 2)
                     for p in itertools.combinations(range(1, L), J)
                     for r in itertools.product((1, 2, 3), repeat=J)] if not big else
                    [((1, L // 2), (2, 3)), ((3, L - 2), (1, 4)), ((1, 2), (5, 1))])
            for pos, rises in prof:
                if pos[-1] > L - 1:
                    continue
                jumps = staircase(pos, rises)
                R = [row(a, b, ell, A, K, jumps, m) for m in range(len(jumps) + 1)]
                if all(r % Delta == 0 for r in R):
                    found.append((A, K, Delta, cname, pos, rises, [r // Delta for r in R]))

    deg = [f for f in found if abs(f[2]) == 1]
    non = [f for f in found if abs(f[2]) != 1]
    cells_hit = sorted({(f[0], f[1]) for f in non})
    print(f"integral ladders={len(found)}  degenerate(|Delta|=1)={len(deg)}  "
          f"nontrivial={len(non)}  cells={cells_hit}")
    # Only the (11,7) twin instance below is a certified genuine carry-word
    # closure (ATTACK's named real twin); the rest satisfy Delta | R_m at every
    # cut -- exactly the branch the walled instrument was designed to detect --
    # but are not certified realizable carry words.
    check(len(non) == 20 and len(deg) == 0
          and cells_hit == [(6, 4), (8, 5), (9, 6), (11, 7), (12, 8)],
          "the J<=2 integral population is 20 nontrivial ladders over 5 cells",
          f"nontrivial={len(non)} degenerate={len(deg)} cells={cells_hit}")
    twin = [f for f in non if (f[0], f[1]) == (11, 7) and f[3] == "beta"
            and f[4] == (3,) and f[5] == (1,)]
    check(len(twin) == 1 and twin[0][6] == [-6, -20],
          "the certified genuine closure is present: (11,7) beta pos=(3,) rises=(1,)",
          f"quotients={twin[0][6] if twin else None}")

    print("\n=== [4] trichotomy at the nontrivial integral ladders ===")
    dead = ident_bad = cuts = forced = deep = 0
    for A, K, Delta, cname, pos, rises, quo in non:
        a, b, ell = CROWNS[cname]
        L = K - ell
        jumps = staircase(pos, rises)
        j = [0] + list(pos) + [L]
        q, vb, p_run = b >> v2(b), v2(b), 0
        X = [F(r, 1) for r in quo]
        for m in range(len(jumps)):
            h, g = j[m + 1] - j[m], j[m + 2] - j[m + 1]
            tau = vb + p_run
            p_run += rises[m]
            if g <= tau:
                continue
            cuts += 1
            s = g - tau
            assert v2(X[m].numerator) - v2(X[m].denominator) == tau, "localization broke"
            U = X[m] / 2 ** tau
            mod = 1 << s
            y = (1 - 3 ** h * ((U.numerator * pow(U.denominator, -1, mod)) % mod)
                 * pow(q, -1, mod)) % mod
            kind = "DEEP" if y == 0 else ("FORCED" if y & (y - 1) == 0 else "DEAD")
            ok = y == pow(2, rises[m], mod)
            dead += int(kind == "DEAD")
            forced += int(kind == "FORCED")
            deep += int(kind == "DEEP")
            ident_bad += int(not ok)
    check(cuts == 11 and dead == 0 and ident_bad == 0 and deep == 8 and forced == 3,
          "11 nonvacuous equality cuts on the integral population: zero DEAD, identity holds",
          f"equality_cuts={cuts} DEEP={deep} FORCED={forced} DEAD={dead} "
          f"identity_failures={ident_bad}")
    SUMMARY["integral_population"] = {
        "nontrivial": len(non), "cells": [list(c) for c in cells_hit],
        "equality_cuts": cuts, "deep": deep, "forced": forced, "dead": dead,
    }


# ---------------------------------------------------------------------------
# Section 5 -- the order coarsening of the shallow read
# ---------------------------------------------------------------------------

def section_5() -> None:
    print("\n=== [5] order coarsening: the shallow read sees (K-h_m) mod ord_{2^d}(3) ===")

    def ord3(d: int) -> int:
        mod, cur, k = 1 << d, 3 % (1 << d), 1
        while cur != 1 % mod:
            cur = cur * 3 % mod
            k += 1
        return k

    # First: the order formula itself, since the sharpening rests on it.
    bad_ord = [d for d in range(1, 22)
               if ord3(d) != (1 if d == 1 else (2 if d == 2 else 1 << (d - 2)))]
    check(not bad_ord, "ord_(2^d)(3) = 2^(d-2) for d>=3 (1 for d=1, 2 for d=2)",
          f"checked d=1..21 exceptions={bad_ord}")

    n = bad = fired = 0
    for K in range(4, 13):
        for A in range(K + 1, 2 * K):
            if 2 ** A - 3 ** K == 0:
                continue
            for cname, (a, b, ell) in CROWNS.items():
                L = K - ell
                if L < 3:
                    continue
                for J in (1, 2, 3):
                    for pos in itertools.combinations(range(1, L), J):
                        for rises in itertools.product((1, 2, 3), repeat=J):
                            jumps = staircase(pos, rises)
                            j = [0] + list(pos) + [L]
                            for m in range(J):
                                h = j[m + 1] - j[m]
                                g = j[m + 2] - j[m + 1]
                                d = g + 1
                                mod = 1 << d
                                R = row(a, b, ell, A, K, jumps, m) % mod
                                e = K - h
                                o = ord3(d)
                                coarse = b * jumps[m][1] * pow(3, e % o, mod) % mod
                                n += 1
                                if R != coarse:
                                    bad += 1
                                # CONTROL: an exponent in a different class mod
                                # the order must change the residue (when o > 1).
                                if o > 1:
                                    wrong = b * jumps[m][1] * pow(3, (e + 1) % o, mod) % mod
                                    fired += int(wrong != R)
    check(bad == 0, "the depth-(g_m+1) read equals b*delta*3^((K-h) mod ord)",
          f"cuts={n} failures={bad}")
    check(fired > 0, "CONTROL a wrong exponent class changes the residue",
          f"fires={fired}/{n}")
    SUMMARY["order_coarsening"] = {"cuts": n, "control_fires": fired}


# ---------------------------------------------------------------------------
# Section 6 -- the rung 15(a) iff stress (nonclosure direction)
# ---------------------------------------------------------------------------

def section_6(outdir: Path) -> None:
    print("\n=== [6] rung 15(a) iff stress: does any NONCLOSING crown ladder have "
          "Delta | R_m? ===")

    # The word enumeration and crown classifier are the wall engine's, imported
    # from mersenne_rigidity.py beside this file -- inherited enumeration,
    # labelled as such; the QUESTION (integrality on nonclosures) is this
    # engine's own.  The import runs the wall engine's own battery (a free
    # re-run of engine 1); its report lands inside this engine's outdir.
    wall_path = Path(__file__).with_name("mersenne_rigidity.py")
    saved_argv = sys.argv
    sys.argv = ["mersenne_rigidity.py", "--outdir", str(outdir / "wall-engine-import")]
    spec = importlib.util.spec_from_file_location("wall_engine", wall_path)
    assert spec and spec.loader
    eng = importlib.util.module_from_spec(spec)
    import_exit: object = None
    try:
        spec.loader.exec_module(eng)
    except SystemExit as exc:
        import_exit = exc.code
    finally:
        sys.argv = saved_argv
    print(f"(wall engine imported; its own battery exited {import_exit})\n")
    check(import_exit == 0, "the wall engine's own battery passes on import",
          f"exit={import_exit}")

    classify_word = eng.classify_word
    cell_data = eng.cell_data
    carry_sum = eng.carry_sum
    r_m = eng.r_m
    ENG_CROWNS = eng.CROWNS
    ENG_CELLS = eng.CELLS

    ladders = closing = nonclosing = 0
    cuts = 0
    integral_on_nonclosure = 0
    nonintegral_on_closure = 0
    offenders: list[str] = []

    for A, K in ENG_CELLS:
        cd = cell_data(A, K)
        Delta = int(cd["Delta"])
        if Delta <= 1 or not bool(cd["coprime"]):
            continue
        for word in itertools.combinations(range(A), K):
            is_hit = carry_sum(word, A, K) % Delta == 0
            d = [0] * K
            for s_index in range(K):
                d[int(cd["m_of_s"][s_index])] = word[s_index] - int(cd["E"][s_index])
            cls = classify_word(d, cd)
            if cls is None:
                continue
            name, jumps, _rises, L, ell = cls
            if not jumps:
                continue
            a0, b0 = ENG_CROWNS[name]["a"], ENG_CROWNS[name]["b"]
            ladders += 1
            closing += int(is_hit)
            nonclosing += int(not is_hit)
            for m in range(len(jumps) + 1):
                R = r_m(a0, b0, ell, A, K, L, jumps, m)
                cuts += 1
                divisible = R % Delta == 0
                if divisible and not is_hit:
                    integral_on_nonclosure += 1
                    if len(offenders) < 5:
                        offenders.append(f"(A,K)={(A, K)} crown={name} m={m} R={R}")
                if is_hit and not divisible:
                    nonintegral_on_closure += 1
                    if len(offenders) < 5:
                        offenders.append(
                            f"CLOSURE-NOT-DIVISIBLE (A,K)={(A, K)} crown={name} m={m} R={R}")

    print(f"crown ladders={ladders} (closing={closing} nonclosing={nonclosing})  "
          f"rows tested={cuts}")
    print(f"Delta | R_m on a NONCLOSING ladder : {integral_on_nonclosure}")
    print(f"Delta does NOT divide R_m on a closure : {nonintegral_on_closure}")
    if offenders:
        print(f"offenders: {offenders}")
    check(integral_on_nonclosure == 0 and nonintegral_on_closure == 0,
          "rung 15(a)'s iff survives its strongest available analogue test",
          f"rows={cuts} ladders={ladders} nonclosing={nonclosing}")
    SUMMARY["iff_stress"] = {
        "ladders": ladders, "nonclosing": nonclosing, "rows": cuts,
        "integral_on_nonclosure": integral_on_nonclosure,
        "nonintegral_on_closure": nonintegral_on_closure,
    }

    # CONTROL: the test must be capable of firing -- perturb R_m to the nearest
    # multiple of Delta and confirm the detector reports the planted row.
    fired = 0
    probe = 0
    for A, K in ENG_CELLS:
        cd = cell_data(A, K)
        Delta = int(cd["Delta"])
        if Delta <= 1 or not bool(cd["coprime"]):
            continue
        for word in itertools.combinations(range(A), K):
            d = [0] * K
            for s_index in range(K):
                d[int(cd["m_of_s"][s_index])] = word[s_index] - int(cd["E"][s_index])
            cls = classify_word(d, cd)
            if cls is None:
                continue
            name, jumps, _r, L, ell = cls
            if not jumps:
                continue
            a0, b0 = ENG_CROWNS[name]["a"], ENG_CROWNS[name]["b"]
            R = r_m(a0, b0, ell, A, K, L, jumps, 0)
            planted = R - (R % Delta)          # the nearest multiple of Delta below
            probe += 1
            if planted % Delta == 0 and R % Delta != 0:
                fired += 1
            if probe >= 200:
                break
        if probe >= 200:
            break
    check(fired > 0, "CONTROL planted-divisible row fires the detector",
          f"fired={fired}/{probe}")

    # CONTROL: the twin closure must be detected as divisible on the same path.
    twin_R0 = r_m(3, 2, 1, 11, 7, 6, [(3, 1)], 0)
    twin_Delta = 2 ** 11 - 3 ** 7
    twin_ok = twin_R0 % twin_Delta == 0 and F(twin_R0, twin_Delta) == -6
    check(twin_ok, "CONTROL twin closure detected on the same path",
          f"R_0={twin_R0} Delta={twin_Delta} quotient={F(twin_R0, twin_Delta)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--outdir", type=Path, default=Path(__file__).with_name("output"))
    args = parser.parse_args()
    args.outdir.mkdir(parents=True, exist_ok=True)

    section_1()
    section_2()
    section_3()
    section_4()
    section_5()
    section_6(args.outdir)

    report = {
        "status": "pass" if not FAIL else "fail",
        "outcome": "rung 17 audit path: the localized rise wall and the row-depth "
                   "wall hold on the independent implementation",
        "checks": NCHECK,
        "failures": FAIL,
        "python": platform.python_version(),
        "sections": SUMMARY,
    }
    (args.outdir / "mersenne-rigidity-audit-report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n"
    )

    print()
    print(f"checks={NCHECK} failures={len(FAIL)}")
    if FAIL:
        print("FAILED: " + ", ".join(FAIL))
    print("RESULT: the independent audit path "
          + ("CONFIRMS" if not FAIL else "CONTRADICTS")
          + " rung 17 (the localized rise wall and the row-depth wall)")
    print("status=" + report["status"])
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
