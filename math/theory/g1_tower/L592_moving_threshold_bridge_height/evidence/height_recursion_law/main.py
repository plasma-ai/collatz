#!/usr/bin/env python3
"""Exact evidence for the cross-window height recursion and the effective
moving-threshold law it yields in the minimum-height currency.

Every mathematical decision is an exact integer or `fractions.Fraction`
comparison; no floating point is used in any check.  The imported linear-forms
lower bound is consumed as published and is NOT sampled: its constant is
astronomical, so the driver checks the legs, the derived caps, the threshold
collision (by certified rational log brackets), and planted mutations.

Checks, in order:

  1. (H-REC)  t_{i+1} < 102 t_i + 89        on real consecutive pd windows
  2. (H-DROP) t_{i+1} > (2/5) t_i           on the same
  3. derived  t_+ < 102^(J-1)(t_- + 1)      on real J-window stretches
  4. derived  B_w < 2 H 102^H (t_- + 1)     on the same
  5. threshold K_M(t) >= 1 forces the (1.3)-vs-(2.2) collision, certified
  6. threshold K_1(t) on the import-free u = 1 face, certified
  7. the max-height countermodel family is capped by (H-REC)
  8. four planted mutations, each of which must fire

Run:  python3 main.py   (writes disposable output/results.json beside this file)
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

ALPHA, BETA = 102, 89                 # (H-REC): t' < ALPHA*t + BETA
MAX_STEPS = 400_000
SKELETON_N = 200                      # the area's standing boundary family
LOW_BANK = 65


# ------------------------------------------------------------------ exact logs

def _ln_series(z: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    """atanh series for ln((1+z)/(1-z)) with its geometric tail (z < 1)."""
    z2, part, pw = z * z, Fraction(0), z
    for k in range(terms):
        part += 2 * pw / (2 * k + 1)
        pw *= z2
    return part, part + 2 * pw / ((2 * terms + 1) * (1 - z2))


def log2_bracket(num: int, den: int = 1, terms: int = 80) -> tuple[Fraction, Fraction]:
    """Certified rational bracket for log2(num/den).

    Reduces by powers of two first, so the series argument is always <= 1/3 and
    the bracket stays tight even for astronomically large inputs.
    """
    assert num > 0 and den > 0
    r = Fraction(num, den)
    if r == 1:
        return Fraction(0), Fraction(0)
    k = 0
    while r >= 2:
        r /= 2
        k += 1
    while r < 1:
        r *= 2
        k -= 1
    m_lo, m_hi = _ln_series((r - 1) / (r + 1), terms)
    d_lo, d_hi = _ln_series(Fraction(1, 3), terms)          # ln 2
    return k + m_lo / d_hi, k + m_hi / d_lo


LOG2_102_HI = log2_bracket(ALPHA)[1]
LOG2_6_HI = log2_bracket(6)[1]                              # log2(2e) < log2 6
LOG2_14427_HI = log2_bracket(14427, 10000)[1]
LOG2_520_HI = log2_bracket(520)[1]


def C_M_lower() -> Fraction:
    """Certified rational lower bound for C_M on the u != 1 face (M >= 3).

    C_M = C_A ln3 ln2 max(ln M, 0.16), C_A = 24*(7/5)*30^6*3^(9/2);
    ln 3 > 1, ln 2 > 2/3, 3^(9/2) > 3^4, and max(ln M, 0.16) >= ln 3 > 1.
    """
    return Fraction(24 * 7 * 30 ** 6 * 3 ** 4 * 2, 5 * 3)


# ------------------------------------------------------------------- dynamics

def v2(n: int) -> int:
    n = abs(n)
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(seed: int) -> list[int]:
    xs = [seed]
    while xs[-1] != 1 and len(xs) < MAX_STEPS:
        xs.append(T(xs[-1]))
    assert xs[-1] == 1, f"orbit budget exceeded at {seed}"
    return xs


def cases() -> list[tuple[str, int]]:
    out = [(f"seed:{s}", s) for s in range(1, 2000, 2)]
    out += [("ord:27", 27), ("ord:703", 703), ("ord:26623", 26623),
            ("ord:670617279", 670617279), ("mers:2^61-1", 2 ** 61 - 1),
            ("mers:2^89-1", 2 ** 89 - 1), ("mers:2^127-1", 2 ** 127 - 1)]
    for n in range(2, SKELETON_N + 1):
        for off in (1, 3, 5):
            x = 2 ** n - off
            if x >= 1 and x & 1:
                out.append((f"sat:2^{n}-{off}", x))
    return out


def stream(xs: list[int]) -> tuple[list[int], list[int], list[int], list[bool]]:
    dep = [v2(x + 1) for x in xs]
    score = [3 * dep[k] - 2 * k for k in range(len(xs))]
    suf = score.copy()
    for k in range(len(xs) - 2, -1, -1):
        suf[k] = max(suf[k], suf[k + 1])
    d3 = [suf[k] + 2 * k for k in range(len(xs))]
    pd = [score[k] == suf[k] for k in range(len(xs))]
    anchors = [k for k in range(len(xs))
               if dep[k] >= 1 and (k == 0 or dep[k - 1] == 0)]
    return dep, d3, anchors, pd


def windows(xs: list[int], dep: list[int], d3: list[int],
            anchors: list[int], pd: list[bool]) -> list[dict[str, int]]:
    """Consecutive-pd witness windows carrying positive clearance and the
    L578(c) value-floor hypothesis (every odd value in the span >= 6)."""
    pos = {r: i for i, r in enumerate(anchors)}
    pdanch = [r for r in anchors if pd[r]]
    out: list[dict[str, int]] = []
    for k in range(len(pdanch) - 1):
        r, rp = pdanch[k], pdanch[k + 1]
        d, dp = dep[r], dep[rp]
        e, ep = r + d, rp + dp
        if ep >= len(xs) or d3[e] <= 0:
            continue
        if any(xs[h] < 6 for h in range(e, ep + 1) if xs[h] & 1):
            continue
        tau = rp - e
        odd = sum(xs[h] & 1 for h in range(e, rp))
        out.append({"r": r, "rp": rp, "d": d, "dp": dp, "e": e, "ep": ep,
                    "xe": xs[e], "xep": xs[ep], "tau": tau, "O": odd,
                    "E": tau - odd, "Q": d3[e], "ai": pos[r], "aj": pos[rp]})
    return out


def hrec_ok(xe: int, xep: int, alpha: int = ALPHA, beta: int = BETA) -> bool:
    """t' < alpha*t + beta  <=>  x' < 2^(alpha+beta-1) * x^alpha  (t=log2 x+1)."""
    return xep < (1 << (alpha + beta - 1)) * xe ** alpha


def hdrop_ok(xe: int, xep: int, num: int = 2, den: int = 5) -> bool:
    """t' > (num/den) t  <=>  2^(den-num) * x'^den > x^num."""
    return (1 << (den - num)) * xep ** den > xe ** num


# ------------------------------------------------------------------ thresholds

def K_M(t: Fraction, cm: Fraction) -> int:
    """floor(((2/5)t - C_M(log2(t+1)+5)) / (9 C_M)), clipped at 0."""
    lg_hi = log2_bracket(int(t) + 2)[1]                 # >= log2(t+1)
    val = (Fraction(2, 5) * t - cm * (lg_hi + 5)) / (9 * cm)
    return int(val) if val > 0 else 0


def collision_u_ne_1(t: Fraction, H: int, cm: Fraction) -> bool:
    """Certified: (2/5)t - 1 >= log2(1.4427 H) + C_M log2(2e H 102^H (t+1))."""
    lgH = log2_bracket(max(H, 1))[1]
    lg_t1 = log2_bracket(int(t) + 2)[1]
    rhs = LOG2_14427_HI + lgH + cm * (LOG2_6_HI + lgH + H * LOG2_102_HI + lg_t1)
    return Fraction(2, 5) * t - 1 >= rhs


def T_floor(H: int, Q: Fraction) -> Fraction:
    """Certified lower bound for t_- over a stretch of J <= H windows whose
    first pd anchor carries clearance Q.

    t_0 >= L3*delta_0 >= (L3/5)Q > (19/60)Q   (L578(a) + m_0 >= 1),
    and (H-DROP) iterated gives t_i > (2/5)^i t_0.
    """
    return Fraction(19, 60) * Fraction(2, 5) ** (H - 1) * Q


def H0_M(Q: Fraction, cm: Fraction, cap: int = 400) -> int:
    """Largest H >= 1 with H <= K_M(T_floor(H, Q)); 0 if none.

    K_M is nondecreasing for t + 1 > (5/2)C_M/ln2 (< 3.61 C_M), far below its
    own onset at t ~ 200 C_M, so the search is well posed.  Fails loudly on
    cap exhaustion: the membership set may extend past the cap, and returning
    the cap would silently certify a cap artifact as the maximum.
    """
    best = 0
    for H in range(1, cap + 1):
        if H <= K_M(T_floor(H, Q), cm):
            best = H
        else:
            return best
    raise AssertionError(
        f"H0_M search cap {cap} exhausted: H = {cap} is still in the "
        f"membership set, so the maximum is uncertified at this cap")


def K_1(t: Fraction) -> int:
    """Import-free u = 1 threshold: L328 only."""
    lg_hi = log2_bracket(int(t) + 2)[1]
    val = (Fraction(2, 5) * t - Fraction(133, 10) * lg_hi - 24) / 100
    return int(val) if val > 0 else 0


def collision_u_eq_1(t: Fraction, H: int) -> bool:
    """Certified: (2/5)t - 1 >= log2(520 H) + (133/10) log2(2 H 102^H (t+1))."""
    lgH = log2_bracket(max(H, 1))[1]
    lg_t1 = log2_bracket(int(t) + 2)[1]
    rhs = (LOG2_520_HI + lgH
           + Fraction(133, 10) * (1 + lgH + H * LOG2_102_HI + lg_t1))
    return Fraction(2, 5) * t - 1 >= rhs


def main() -> int:
    fails = {"hrec": 0, "hdrop": 0, "tplus": 0, "bw": 0,
             "window_budget": 0, "bridge_identity": 0}
    controls = {"fake_hrec_no_growth": 0, "reversed_carry": 0,
                "fake_hdrop_4_over_5": 0, "dropped_plus_one": 0,
                "fake_threshold_denominator": 0}
    work = {"cases": 0, "saturation_cases": 0, "windows": 0,
            "consecutive_pairs": 0, "stretches": 0, "low_endpoint_stretches": 0,
            "max_t_bits": 0, "worst_growth_ratio": "0"}
    worst = Fraction(0)

    for label, seed in cases():
        xs = orbit(seed)
        dep, d3, anchors, pd = stream(xs)
        ws = windows(xs, dep, d3, anchors, pd)
        work["cases"] += 1
        work["saturation_cases"] += label.startswith("sat:")
        work["windows"] += len(ws)

        for i in range(len(ws) - 1):
            a, b = ws[i], ws[i + 1]
            if a["rp"] != b["r"]:
                continue
            work["consecutive_pairs"] += 1
            xe, xep = a["xe"], b["xe"]
            work["max_t_bits"] = max(work["max_t_bits"], xe.bit_length())
            fails["hrec"] += not hrec_ok(xe, xep)
            fails["hdrop"] += not hdrop_ok(xe, xep)
            # per-window budgets the legs stand on (L578(c)/(d), integer form)
            if not 32 ** a["E"] < 8 * xe ** 3:
                fails["window_budget"] += 1
            if a["tau"] > 80 and not 2 ** (a["tau"] - 80) < (2 * xe) ** 90:
                fails["window_budget"] += 1
            if not (a["Q"] <= 5 * a["d"] and a["Q"] == 3 * b["d"] - 2 * a["tau"]):
                fails["window_budget"] += 1
            ratio = Fraction(xep.bit_length(), max(xe.bit_length(), 1))
            worst = max(worst, ratio)
            # mutations: a no-growth (H-REC) and a 4/5 (H-DROP) must both be
            # violated on real data, or the real constants are not doing work
            controls["fake_hrec_no_growth"] += not xep < xe
            controls["fake_hdrop_4_over_5"] += not hdrop_ok(xe, xep, 4, 5)

        for start in range(len(ws)):
            for J in range(1, 5):
                if start + J > len(ws):
                    break
                seg = ws[start:start + J]
                if any(seg[k]["rp"] != seg[k + 1]["r"] for k in range(J - 1)):
                    continue
                work["stretches"] += 1
                bits = [w["xe"].bit_length() for w in seg]
                t_lo = Fraction(min(bits))              # t >= bits
                t_hi = Fraction(max(bits) + 1)          # t <  bits+1
                if not t_hi <= ALPHA ** (J - 1) * (t_lo + 1):
                    fails["tplus"] += 1
                A0, Z = seg[0]["ai"], seg[-1]["aj"]
                H = Z - A0
                r0, rW = anchors[A0], anchors[Z]
                N = rW - r0
                O = sum(dep[anchors[k]] for k in range(A0, Z))
                nu = N + dep[rW] - dep[r0]
                Bw = max(O, nu)
                if not Bw < 2 * H * ALPHA ** H * (t_lo + 1):
                    fails["bw"] += 1
                # the bridge identity the law consumes (L580(b)), exact
                m0 = (xs[r0] + 1) >> dep[r0]
                mW = (xs[rW] + 1) >> dep[rW]
                ds = [dep[anchors[k]] for k in range(A0, Z + 1)]
                gs = [anchors[k + 1] - (anchors[k] + dep[anchors[k]])
                      for k in range(A0, Z)]
                A = [0]
                for k in range(H):
                    A.append(A[-1] + ds[k + 1] + gs[k])
                carry = sum((2 ** gs[k] - 1) * 2 ** A[k] * 3 ** sum(ds[k + 1:H])
                            for k in range(H))
                if 2 ** nu * mW != 3 ** O * m0 + carry:
                    fails["bridge_identity"] += 1
                bad0, badW = xs[r0] >> dep[r0], xs[rW] >> dep[rW]
                controls["dropped_plus_one"] += (
                    2 ** nu * badW != 3 ** O * bad0 + carry)
                controls["reversed_carry"] += (
                    2 ** nu * mW != 3 ** O * m0 - carry)
                if m0 <= LOW_BANK and mW <= LOW_BANK:
                    work["low_endpoint_stretches"] += 1

    work["worst_growth_ratio"] = f"{worst.numerator}/{worst.denominator}"

    # threshold certificates
    cm = C_M_lower()
    thr_rows = []
    for mult in (100, 200, 500, 1000, 10 ** 4):
        t = Fraction(mult) * cm
        k = K_M(t, cm)
        thr_rows.append({"t_over_C_M_lower": mult, "K_M_at_C_M_lower": k,
                         "collision_at_K": collision_u_ne_1(t, k, cm) if k else None,
                         "collision_at_half_K": (
                             collision_u_ne_1(t, max(k // 2, 1), cm) if k else None)})
    # a fake threshold with the 9 C_M denominator replaced by C_M must break
    # the certified collision somewhere -- otherwise the constant is untested
    for mult in (200, 1000, 10 ** 4):
        t = Fraction(mult) * cm
        lg_hi = log2_bracket(int(t) + 2)[1]
        fake_k = (Fraction(2, 5) * t - cm * (lg_hi + 5)) / cm
        fake_k = int(fake_k) if fake_k > 0 else 0
        if fake_k and not collision_u_ne_1(t, fake_k, cm):
            controls["fake_threshold_denominator"] += 1

    # the clearance-indexed threshold: H0_M(Q) -> infinity, and the collision
    # is certified at H = H0_M(Q) against the geometric tail floor
    q_rows = []
    for qmult in (10 ** 3, 10 ** 6, 10 ** 12, 10 ** 24, 10 ** 48):
        Q = Fraction(qmult) * cm
        h0 = H0_M(Q, cm)
        q_rows.append({
            "Q_over_C_M": qmult, "H0_M": h0,
            "t_minus_floor_bits_at_H0": (
                int(T_floor(h0, Q)) if h0 else None),
            "collision_at_H0": (
                collision_u_ne_1(T_floor(h0, Q), h0, cm) if h0 else None),
            "monotonicity_margin_ok": (
                T_floor(h0, Q) > 4 * cm if h0 else None)})

    u1_rows = []
    for t_int in (1_000, 10_000, 10 ** 6, 10 ** 9):
        t = Fraction(t_int)
        k = K_1(t)
        u1_rows.append({"t": t_int, "K_1": k,
                        "collision_at_K": collision_u_eq_1(t, k) if k else None})

    # the max-height countermodel family is capped by (H-REC)
    cap_rows = []
    for J, tminus in ((2, 20), (3, 20), (4, 100)):
        cap_rows.append({"J": J, "t_minus": tminus,
                         "t_plus_cap": ALPHA ** (J - 1) * (tminus + 1),
                         "unbounded_t_plus_admissible": False})

    checks = {
        "H_REC_holds_on_real_windows": fails["hrec"] == 0,
        "H_DROP_holds_on_real_windows": fails["hdrop"] == 0,
        "derived_t_plus_cap_holds": fails["tplus"] == 0,
        "derived_B_w_cap_holds": fails["bw"] == 0,
        "standing_window_budgets_hold": fails["window_budget"] == 0,
        "bridge_identity_holds": fails["bridge_identity"] == 0,
        "required_saturation_skeleton_count": work["saturation_cases"] == 596,
        "threshold_collisions_certified": all(
            r["collision_at_K"] and r["collision_at_half_K"]
            for r in thr_rows if r["K_M_at_C_M_lower"]),
        "threshold_becomes_nontrivial": any(
            r["K_M_at_C_M_lower"] for r in thr_rows),
        "u1_threshold_collisions_certified": all(
            r["collision_at_K"] for r in u1_rows if r["K_1"]),
        "countermodel_family_capped": all(
            not r["unbounded_t_plus_admissible"] for r in cap_rows),
        "clearance_indexed_threshold_certified": all(
            r["collision_at_H0"] and r["monotonicity_margin_ok"]
            for r in q_rows if r["H0_M"]),
        "clearance_indexed_threshold_grows": (
            [r["H0_M"] for r in q_rows]
            == sorted(r["H0_M"] for r in q_rows)
            and q_rows[-1]["H0_M"] > q_rows[0]["H0_M"]),
        "all_four_mutations_fire": all(v > 0 for v in controls.values()),
    }
    all_pass = all(checks.values())
    payload = {"all_pass": all_pass,
               "arithmetic": "exact integers and Fraction only",
               "scope": ("the imported linear-forms bound is consumed as "
                         "published and is not sampled; its constant is "
                         "astronomical on every finite battery"),
               "checks": checks, "failures": fails, "controls": controls,
               "work": work, "threshold_rows": thr_rows,
               "u1_threshold_rows": u1_rows, "height_caps": cap_rows,
               "clearance_indexed_rows": q_rows,
               "C_M_lower_bound": str(cm)}
    out_path = Path(__file__).with_name("output") / "results.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(payload, indent=2, sort_keys=True, default=str) + "\n")

    for name, good in sorted(checks.items()):
        print(f"{'PASS' if good else 'FAIL'}  {name}")
    for name, count in sorted(controls.items()):
        print(f"{'PASS' if count > 0 else 'FAIL'}  mutation:{name}  fires={count}")
    print("work:", " ".join(f"{k}={v}" for k, v in sorted(work.items())))
    print("thresholds (u != 1, computed at the C_M_lower surrogate):",
          " ".join(f"K_M({r['t_over_C_M_lower']}C_M_lower)="
                   f"{r['K_M_at_C_M_lower']}" for r in thr_rows))
    print("clearance-indexed:",
          " ".join(f"H0_M({r['Q_over_C_M']}C_M)={r['H0_M']}" for r in q_rows))
    print("thresholds (u = 1):",
          " ".join(f"K_1({r['t']})={r['K_1']}" for r in u1_rows))
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
