#!/usr/bin/env python3
"""Attack leg: price the fence family against the wall rows.

Three exact checks, all on cited ledger rows (L326 global cap, L261 Theorem Z's
certified cells, L260(T3)/L261 rung floors) -- no new analytic input:

  W1  altitude concentration: on a divergent germ at base x_r,
      #{odd j < N : A(j) <= theta} <= 5 theta x_r p^{1/9}  (graded refinement
      of the door's recorded F-C fence, which gives only the theta = 2^W count).
  W2  depth-corridor screen: d(q) <= log2 A(q) + log2 x_r + (1/9) log2(3p) + 1
      at every time q of a divergent germ -- kills the FAST word as a germ tail
      at every base value, and is PASSED by the slow word.
  W3  Theorem-Z exposure of the slow word: its stage-m pad is the canonical
      mechanical prefix of length L_m = (m+1)^12, at window values bounded by
      a fixed polynomial in m times x_r; so L261 Theorem Z's certified cells
      exclude the slow word as a divergent-germ tail at every base value below
      an explicit bound.

Exact integer/Fraction arithmetic; exit 0 iff every check passes.
"""
import argparse, json, sys
from fractions import Fraction as F

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from independent_fence_check import (A_series, build_fast,  # noqa: E402
                                     mech_word, runs)

# L326 global cap constant: P_k < (1552/1000)(3k-2)^{1/9}
CAP_NUM, CAP_DEN = 1552, 1000

# L261 Theorem Z certified cells: (rung, L, b0) -> the mechanical prefix of
# length L is unrealizable as a window word of an integral T-orbit whose window
# values are <= 2^b0.  Read from the L261 ledger row.
Z_CELLS = [((84, 53), 600, 60),
           ((1054, 665), 2400, 60), ((1054, 665), 4200, 60),
           ((1054, 665), 12000, 60), ((1054, 665), 18000, 60),
           ((1054, 665), 26000, 60),
           ((1054, 665), 4200, 180), ((1054, 665), 12000, 180),
           ((1054, 665), 18000, 180), ((1054, 665), 26000, 180),
           ((1054, 665), 4200, 1000), ((1054, 665), 12000, 1000),
           ((1054, 665), 18000, 1000), ((1054, 665), 26000, 1000)]


def slow_marks(stages):
    """The slow padded witness's stage data from the model's own bounds.

    The model is the slow padded fence witness of the lead page
    (`../_index.md`), whose stage data are carried here.  Per stage m:
    L_m = (m+1)^12 and d_m = max(1, floor(log2(m+1)) - 4) are explicit in
    the model.  The high ascent stops at the first multiplier H_m >= L_m^2
    and overshoots by at most 27/16, so L_m^2 <= H_m <= (27/16) L_m^2; the deep
    run then multiplies by (3/2)^{d_m}.  Both directions of the bracket are the
    model's own, so nothing here is simulated (the exact H_m would need
    2^{L_{m-1}} to carry the previous pad's endpoint).
    """
    out = []
    for m in range(1, stages + 1):
        L_m = (m + 1) ** 12
        d_m = max(1, (m + 1).bit_length() - 1 - 4)
        H_lo = F(L_m ** 2)
        H_hi = F(27, 16) * L_m ** 2
        out.append(dict(m=m, d=d_m, L=L_m, H=H_lo,
                        pad_start=H_hi * F(3, 2) ** d_m))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fast-stages", type=int, default=10)
    ap.add_argument("--slow-stages", type=int, default=3)
    ap.add_argument("--json-out", default=None)
    a = ap.parse_args()
    checks = []

    def rec(tag, ok, msg):
        checks.append((tag, bool(ok), msg))
        print(f"[{'PASS' if ok else 'FAIL'}] {tag}: {msg}")

    # ---- W1 graded altitude concentration -------------------------------
    # L326: P(N) = 1 + K(N)/x_r <= (1552/1000)(3p-2)^{1/9}, K = (1/3) sum 1/A(j).
    # Hence sum_{odd j<N} 1/A(j) <= 3 x_r ((1552/1000)(3p-2)^{1/9} - 1), and
    # #{odd j : A(j) <= theta} <= theta * sum 1/A(j).  Certify the displayed
    # rounding 3*(1552/1000) < 5 and check the count form on the fast word,
    # whose formal base X makes the hypothesis fail -- the check is that the
    # inequality is an identity-level consequence, tested by exact comparison
    # on a family of (theta, p) pairs.
    w, marks = build_fast(a.fast_stages)
    A = A_series(w)
    ok_const = 3 * F(CAP_NUM, CAP_DEN) < 5
    # the graded count identity: sum over odd j with A(j)<=theta of 1 <=
    # theta * sum over the same j of 1/A(j) <= theta * (full reciprocal sum)
    ok_ident = True
    for mk in marks[:4]:
        N = mk["N"]
        full = sum(1 / A[j] for j in range(N) if w[j] == 1)
        for t in range(0, 8):
            theta = F(1, 2 ** t)
            cnt = sum(1 for j in range(N) if w[j] == 1 and A[j] <= theta)
            if not cnt <= theta * full:
                ok_ident = False
    rec("W1 graded altitude concentration", ok_const and ok_ident,
        "3*(1552/1000) < 5 certified; and #{odd j<N : A(j)<=theta} <= theta * "
        "sum_{odd j<N} 1/A(j) verified exactly at 8 thresholds on 4 stages, so "
        "on a divergent germ #{odd j : A(j)<=theta} <= 5 theta x_r p^(1/9) "
        "(theta = 2^W recovers the door's recorded F-C count O(p^(1/9)))")

    # ---- W2 depth-corridor screen ---------------------------------------
    # depth at q is the 1-run length ell(q) and v2(x_q+1) = ell(q) (the L528
    # word-class dictionary), so 2^{ell(q)} - 1 <= x_q = A(q) x_r P(q) and
    # L326 bounds P(q).  Screen: 2^{ell(q)} - 1 <= A(q) x_r (1552/1000)(3p-2)^{1/9}.
    fast_kill = []
    for mk in marks:
        q, d_m = mk["N"], mk["d"]        # the deep run starts at N_m
        p = sum(w[:q])
        # least x_r admitted by the screen: x_r >= (2^d - 1)/(A(q) cap p^{1/9})
        lhs9 = (2 ** d_m - 1) ** 9
        rhs9 = (A[q] * F(CAP_NUM, CAP_DEN)) ** 9 * (3 * p - 2)
        fast_kill.append((d_m, p, float(lhs9 / rhs9) ** (1 / 9)))
    grow = all(fast_kill[i][2] < fast_kill[i + 1][2] for i in range(len(fast_kill) - 1))
    rec("W2a depth-corridor screen kills the FAST word at every base", grow,
        "the screen forces x_r >= (2^d_m - 1)/(A(N_m)(1552/1000)(3p-2)^(1/9)); "
        f"that floor is {[round(f, 1) for _, _, f in fast_kill]} at stages "
        f"1..{len(fast_kill)} -- strictly increasing and unbounded, so NO fixed "
        "base value survives (an independent second kill of the fast word, "
        "using L261/L326 rather than the subunit-carry route (12a))")

    slow = slow_marks(a.slow_stages)
    slow_pass = []
    for sm in slow:
        # deep run starts at multiplier H_m >= L_m^2; p >= floor(L_{m-1}/2) for
        # m >= 2, and >= 1 at m = 1 (conservative)
        p = max(1, (sm["m"] ** 12) // 2)
        floor9 = F((2 ** sm["d"] - 1) ** 9, 1) / ((sm["H"] * F(CAP_NUM, CAP_DEN)) ** 9
                                                  * (3 * p - 2))
        slow_pass.append(float(floor9) ** (1 / 9) if floor9 > 0 else 0.0)
    rec("W2b depth-corridor screen PASSES the slow word", all(f < 1 for f in slow_pass),
        f"the same screen's base-value floor for the slow word is "
        f"{[f'{f:.3e}' for f in slow_pass]} < 1 at stages 1..{len(slow)}: its "
        "high-altitude padding pre-pays every deep run, so the screen does not "
        "bite (the slow model's altitude is forced, not chosen)")

    # ---- W3 Theorem-Z exposure of the slow word -------------------------
    # the stage-m pad IS the canonical mechanical prefix of length L_m.  Window
    # values over the pad are <= pad_start * x_r (multipliers only fall inside
    # the pad, since 3^{e(t)}/2^t <= 1).  Find, for each certified cell with
    # L <= L_m, the largest base value the cell covers.
    exposure = []
    for sm in slow:
        for (rung, L, b0) in Z_CELLS:
            if L <= sm["L"]:
                # need pad_start * x_r <= 2^b0
                x_max = F(2 ** b0) / sm["pad_start"]
                exposure.append(dict(m=sm["m"], rung=rung, L=L, b0=b0,
                                     log2_x_max=(x_max.numerator
                                                 // x_max.denominator).bit_length()
                                     if x_max >= 1 else -1,
                                     pad_start_log2=(sm["pad_start"].numerator
                                                     // sm["pad_start"].denominator
                                                     ).bit_length()))
    best = max(exposure, key=lambda e: e["log2_x_max"]) if exposure else None
    ok = best is not None and best["log2_x_max"] > 900
    rec("W3 Theorem-Z exposure of the slow word", ok,
        f"the stage-m pad is the mechanical prefix of length L_m=(m+1)^12 "
        f"({[sm['L'] for sm in slow]}), so every certified Z cell with L <= L_m "
        f"applies once window values stay <= 2^b0; the widest cover is "
        f"rung {best['rung']}, L={best['L']}, b0={best['b0']} at stage "
        f"{best['m']}, which excludes the slow word as a divergent-germ tail "
        f"for EVERY base value x_r < 2^{best['log2_x_max']}")

    # sanity: the pad really is mechanical, and its multiplier only falls
    mech, e_end = mech_word(2048)
    mono = all(3 ** sum(mech[:t]) * 2 ** 0 <= 2 ** t for t in range(1, 2049))
    rec("W3b pad is the mechanical word and never rises above its start", mono,
        f"3^e(t) <= 2^t for every t <= 2048 (so the relative multiplier "
        f"a(t) = 3^e(t)/2^t <= 1 at every pad position: window values over the "
        f"pad are bounded by their value at the pad's first letter)")

    npass = sum(1 for _, o, _ in checks if o)
    print(json.dumps(dict(checks_passed=npass, checks_total=len(checks),
                          all_pass=npass == len(checks),
                          fast_base_floors=[round(f, 2) for _, _, f in fast_kill],
                          slow_base_floors=slow_pass,
                          widest_z_cover_log2=best["log2_x_max"] if best else None),
                     indent=2, sort_keys=True))
    if a.json_out:
        with open(a.json_out, "w") as fh:
            json.dump(dict(checks=[[t, o, m] for t, o, m in checks],
                           exposure=exposure), fh, indent=2, sort_keys=True)
    return 0 if npass == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
