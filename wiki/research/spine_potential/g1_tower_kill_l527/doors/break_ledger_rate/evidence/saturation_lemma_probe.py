#!/usr/bin/env python3
"""The adjacent-window SATURATION lemma, and the exact reason it is
unavailable on sub-critical ground.

Claim under test.  With U = 3^{-d} in Z_2, write
s_g = [ (U >> g) - U ]_{2^{d'}} so that r_g >= 2^{g+j}  iff  s_g >= 2^j.
If s_g < 2^j and s_{g+1} < 2^j then, writing B = (U>>g) mod 2^{d'} and using
2B' = B - u_g + 2^{d'} u_{g+d'},

    c := U mod 2^{d'}  ==  alpha - 2 alpha' - u_g   (mod 2^{d'}),
    alpha, alpha' in [0, 2^j),

so c is congruent to an integer q with  -(2^{j+1}+1) <= q <= 2^j - 1.  Since
c = 3^{-d} mod 2^{d'}, that means  q * 3^d == 1 (mod 2^{d'})  for such a q, and
q*3^d - 1 != 0, so  2^{d'} <= |q| 3^d + 1 <= (2^{j+1}+1) 3^d + 1.

LEMMA.  If  2^{d'} > (2^{j+1}+1) 3^d + 1  then for every g at least one of the
adjacent windows g, g+1 has  s >= 2^j  (so r >= 2^{g+j} resp. 2^{g+1+j}).
j = 0 recovers the adjacent-gap lemma (L604's selector input).

The lemma buys j > 0 only when d' > d log2 3 + O(1) -- and sub-criticality of a
schedule forces R + beta <= log2 3, i.e. d' <= d log2 3.  The two are mutually
exclusive; this module proves the lemma numerically and exhibits the exclusion.

Exit 0 = green (asserts throughout).  Runtime: seconds.  Output JSON under
output/ beside this script.
"""
import json
import os
import sys

A_NUM, A_DEN = 485, 306          # 485/306 > log2 3 > 484/306 (see certificate)


def inv3(d, e):
    m = 1 << e
    return pow(pow(3, d, m), -1, m)


def s_of(d, g, dn):
    e = g + dn
    u = inv3(d, e)
    mask = (1 << dn) - 1
    return (((u >> g) & mask) - (u & mask)) % (1 << dn)


def main():
    rep = {}
    # certificate that 485/306 > log2 3 > 484/306, exact integers
    assert 2 ** 485 > 3 ** 306 > 2 ** 484
    rep["log2_3_certificate"] = "2^485 > 3^306 > 2^484"

    # ---- the lemma, brute force over the whole admissible region
    checked = tight = 0
    worst = None
    for d in range(1, 26):
        for j in range(0, 9):
            bound = (( 1 << (j + 1)) + 1) * 3 ** d + 1
            dn = bound.bit_length()          # least d' with 2^{d'} > bound
            if (1 << dn) <= bound:
                dn += 1
            assert (1 << dn) > bound
            for dnx in (dn, dn + 1, dn + 3):
                for g in range(1, 45):
                    a = s_of(d, g, dnx) >= (1 << j)
                    b = s_of(d, g + 1, dnx) >= (1 << j)
                    assert a or b, ("SATURATION LEMMA FAILED", d, j, dnx, g)
                    checked += 1
                    if not (a and b):
                        tight += 1
            # is the lemma's threshold near-sharp?  look just below it
            below = dn - 1
            if below >= 2:
                bad = [g for g in range(1, 45)
                       if s_of(d, g, below) < (1 << j)
                       and s_of(d, g + 1, below) < (1 << j)]
                if bad and (worst is None or j > worst["j"]):
                    worst = {"d": d, "j": j, "d_next": below,
                             "double_near_inactive_gaps": bad[:6]}
    rep["lemma"] = {"pairs_checked": checked,
                    "pairs_where_only_one_window_qualified": tight,
                    "threshold_probe_below_bound": worst}
    print(f"LEMMA: held on {checked} adjacent pairs across d<=25, j<=8, three "
          f"d' above the threshold each; {tight} of those pairs had only ONE of "
          f"the two windows qualifying (so the adjacency is doing real work).")
    print(f"  just below the threshold, double-near-inactivity does occur: "
          f"{worst}")

    # ---- the exclusion: sub-criticality forces d' <= d log2 3
    # for a schedule d_{i+1}=ceil(R d_i), g_i ~ beta d_i, delta-hat >= 0
    # eventually forces R + beta <= log2 3.  Show the two demands cannot meet.
    rows = []
    for (nR, dR) in ((4, 3), (6, 5), (5, 4), (8, 5), (2, 1), (5, 3)):
        R = nR / dR
        # largest beta with R + beta <= log2 3  (sub-critical side)
        beta_max = A_NUM / A_DEN - R
        # saturation gain per unit d needs R > log2 3
        gain = R - A_NUM / A_DEN
        rows.append({"R": f"{nR}/{dR}", "R_float": round(R, 5),
                     "max_beta_for_subcritical": round(beta_max, 5),
                     "saturation_gain_per_unit_d": round(gain, 5),
                     "both_available": beta_max >= 0 and gain > 0})
        print(f"  R={nR}/{dR}={R:.4f}: sub-critical needs beta <= "
              f"{beta_max:+.4f}; saturation gain = R - log2 3 = {gain:+.4f}"
              f"  -> both available: {beta_max >= 0 and gain > 0}")
    assert not any(r["both_available"] for r in rows)
    rep["exclusion"] = {"rows": rows,
                        "conclusion": "sub-critical (R+beta <= log2 3) and "
                                      "saturation-positive (R > log2 3) are "
                                      "mutually exclusive since beta >= 0"}
    print("EXCLUSION: no R admits both, since beta >= 0 forces R <= log2 3 on "
          "the sub-critical side while the size argument needs R > log2 3.")

    if len(sys.argv) > 1:
        out = sys.argv[1]
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        os.makedirs(os.path.join(here, "output"), exist_ok=True)
        out = os.path.join(here, "output", "saturation_lemma_probe.json")
    with open(out, "w") as fh:
        json.dump(rep, fh, indent=2, sort_keys=True)
    print(f"wrote {out}")
    print("RESULT GREEN saturation_lemma_probe")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
