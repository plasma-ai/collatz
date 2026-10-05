#!/usr/bin/env python3
"""The size-argument wall on the sub-critical region.

DIRECT LEMMA (no adjacency needed).  r_g = [3^{-d}(1-2^g)]_{2^{g+d'}} and

    r_g < 2^{g+j}  <=>  exists rho in [0,2^{g+j}) with
                        3^d rho == 1 - 2^g  (mod 2^{g+d'}).

Then 3^d rho - (1-2^g) = 3^d rho + 2^g - 1 > 0 is a nonzero multiple of
2^{g+d'}, so 2^{g+d'} <= 3^d 2^{g+j} + 2^g - 1 < 2^g(3^d 2^j + 1).  Hence

    LEMMA:  2^{d'} >= 3^d 2^j + 1   =>   r_g >= 2^{g+j}  for EVERY g >= 1.

i.e. the size argument guarantees  rho_g >= g + j  with j = floor(d' - d log2 3).
On the sub-critical region that j is NEGATIVE, so the size argument gives
strictly less than the adjacent-gap lemma's j = 0.  This module proves the
lemma numerically and computes the exact frontier it cannot cross.

Exit 0 = green (asserts throughout).  Runtime: seconds.  Output JSON under
output/ beside this script.
"""
import json
import math
import os
import sys

A = math.log2(3)


def inv3(d, e):
    m = 1 << e
    return pow(pow(3, d, m), -1, m)


def toll_r(d, g, dn):
    e = g + dn
    m = 1 << e
    return ((1 - (1 << g)) * inv3(d, e)) % m


def main():
    rep = {}
    assert 2 ** 485 > 3 ** 306 > 2 ** 484          # log2 3 certificate

    # ---- the direct size lemma, at and around its threshold
    ok = at_thr = 0
    fails_below = []
    for d in range(1, 31):
        for j in range(0, 10):
            need = 3 ** d * (1 << j) + 1
            dn = need.bit_length()
            if (1 << dn) < need:
                dn += 1
            assert (1 << dn) >= need
            for g in range(1, 40):
                assert toll_r(d, g, dn) >= (1 << (g + j)), (d, g, dn, j)
                ok += 1
            at_thr += 1
            # below the threshold the guarantee genuinely can fail
            if dn - 1 >= 1:
                bad = [g for g in range(1, 40)
                       if toll_r(d, g, dn - 1) < (1 << (g + j))]
                if bad:
                    fails_below.append({"d": d, "j": j, "d_next": dn - 1,
                                        "failing_g": bad[:4]})
    rep["direct_size_lemma"] = {
        "window_checks": ok, "thresholds_probed": at_thr,
        "threshold_is_sharp_cases": len(fails_below),
        "example_failures_one_below": fails_below[:5]}
    print(f"DIRECT LEMMA held on {ok} windows at {at_thr} exact thresholds "
          f"(d<=30, j<=9); one bit below the threshold it FAILS in "
          f"{len(fails_below)} of those {at_thr} cases, so the bound is sharp "
          f"where it bites.")
    if fails_below:
        print(f"  e.g. {fails_below[0]}")

    # ---- the frontier: what the criterion needs, what size can pay
    print("\nPer-unit-d ledger on a schedule with d_{i+1}~R d_i, g_i~beta d_i:")
    print("  delta_hat/d -> (alpha-1-beta)/(R-1) - 1 ;  need rho/d > delta_hat/d")
    print("  j=0 (adjacent-gap lemma) fires iff R(1+beta) > alpha  [the parametric wedge]")
    print("  size argument pays j/d -> R - alpha, NEGATIVE when sub-critical")
    print("     R      beta   subcrit?  wedge?   need_j/d   size_pays_j/d  verdict")
    rows = []
    for R, b in ((4/3, 1/4), (6/5, 3/10), (5/4, 1/5), (9/8, 1/10),
                 (1.5, 0.05), (1.2, 0.05), (1.1, 0.4)):
        dhat = (A - 1 - b) / (R - 1) - 1
        subcrit = R + b <= A
        wedge = R * (1 + b) > A
        need = max(0.0, dhat - b)            # extra bits per d beyond j=0
        pays = R - A
        v = ("fires at j=0" if (subcrit and wedge) else
             ("needs " + f"{need:.4f}" + "/d, size pays "
              f"{pays:+.4f}/d -> WALLED" if subcrit else "super-critical (R2)"))
        rows.append({"R": round(R, 4), "beta": round(b, 4),
                     "subcritical": subcrit, "in_wedge": wedge,
                     "delta_hat_per_d": round(dhat, 5),
                     "need_extra_j_per_d": round(need, 5),
                     "size_pays_per_d": round(pays, 5), "verdict": v})
        print(f"  {R:5.3f}  {b:6.3f}   {str(subcrit):>6}  {str(wedge):>6}"
              f"   {need:9.4f}   {pays:+13.4f}  {v}")
    # the exact algebra: on the sub-critical side the size-augmented score is <=0
    for R in (1.05, 1.2, 1.3333, 1.5, 1.58):
        for b in (0.0, 0.05, 0.1, 0.2):
            if R + b <= A:
                f = b + R - A + 1 - (A - 1 - b) / (R - 1)
                assert f <= 1e-9, (R, b, f)
    rep["frontier"] = rows
    rep["algebra"] = ("size-augmented score/d = beta + R - alpha + 1 "
                      "- (alpha-1-beta)/(R-1) <= 0 on all of R+beta <= alpha, "
                      "with equality exactly on R+beta = alpha")
    print("\nALGEBRA (checked over the sub-critical region): the size-augmented")
    print("score per unit d is <= 0 everywhere sub-critical, = 0 only on the")
    print("boundary R+beta = alpha.  Size can never extend the kill.")

    if len(sys.argv) > 1:
        out = sys.argv[1]
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        os.makedirs(os.path.join(here, "output"), exist_ok=True)
        out = os.path.join(here, "output", "size_wall_probe.json")
    with open(out, "w") as fh:
        json.dump(rep, fh, indent=2, sort_keys=True)
    print(f"wrote {out}")
    print("RESULT GREEN size_wall_probe")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
