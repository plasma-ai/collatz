#!/usr/bin/env python3
"""Optional design-freedom statistics for the saturation demand.

Residues and threshold comparisons are exact; statistical displays use floats.
These measurements are not consumed by the route proof or evidence/main.py.
Successful completion is not a verification of every printed statistic against
a claimed bound. Only the explicit window-width guard is a regression check.
"""
import math
import sys

DMAX = 1500
SHAPES = {"wR_shape_6_5__3_10": (6, 5, 3, 10), "ATS_shape_4_3__1_4": (4, 3, 1, 4)}
CS = [(1, 10), (1, 4), (1, 2)]


def rho(d, g, dp):
    mod = 1 << (g + dp)
    r = (pow(3, -d, mod) * (1 - (1 << g))) % mod
    if r <= 0:
        raise ValueError("the toll residue must be positive")
    return r.bit_length() - 1  # floor(log2 r)


def zero_runs_in_window(d, g, dp):
    """Longest zero-run of digits of 3^{-d}(1-2^g) inside [g, g+dp)."""
    mod = 1 << (g + dp)
    x = (pow(3, -d, mod) * (1 - (1 << g))) % mod
    bits = [(x >> i) & 1 for i in range(g, g + dp)]
    best = cur = 0
    for b in bits:
        cur = cur + 1 if b == 0 else 0
        best = max(best, cur)
    return best


def main():
    ok = True
    for name, (rn, rd, bn, bd) in SHAPES.items():
        fails = {c: [] for c in CS}
        min_margin = None  # min (rho - g)/d'
        wmax = 0
        wdist = {}
        runstats = []
        joint_prev_fail = False
        joint = 0
        for d in range(24, DMAX + 1):
            g = -(-bn * d // bd)  # ceil(beta d)
            dp = -(-rn * d // rd)  # ceil(R d)
            rh = rho(d, g, dp)
            m = (rh - g) / dp
            if min_margin is None or m < min_margin:
                min_margin = m
                min_margin_d = d
                min_margin_v = m
            this_fail_q = False
            for (cn, cd) in CS:
                if (rh - g) * cd < cn * dp:  # rho < g + c d'
                    fails[(cn, cd)].append(d)
                    if (cn, cd) == (1, 4):
                        this_fail_q = True
            # Q4 adjacent joint failures at c=1/4
            if this_fail_q and joint_prev_fail:
                joint += 1
            joint_prev_fail = this_fail_q
            # Q2: minimal window offset w at c=1/4
            w = 0
            while True:
                dpw = dp + w
                if (rho(d, g, dpw) - g) * 4 >= dpw:
                    break
                w += 1
                if w > 200:
                    break
            wmax = max(wmax, w)
            wdist[w] = wdist.get(w, 0) + 1
            # Q3 zero runs (sample every d to keep runtime sane at exact ints)
            zr = zero_runs_in_window(d, g, dp)
            runstats.append(zr - math.log2(dp))
        print(f"== shape {name} d=24..{DMAX} ==")
        for c in CS:
            print(f"RESULT Q1 c={c[0]}/{c[1]} failures={len(fails[c])} first10={fails[c][:10]}")
        print(f"RESULT Q1 min_margin (rho-g)/d' = {min_margin_v:.4f} at d={min_margin_d}")
        print(f"RESULT Q2 W_max={wmax} wdist_nonzero={ {k: v for k, v in wdist.items() if k > 0} }")
        mx = max(runstats)
        mean = sum(runstats) / len(runstats)
        print(f"RESULT Q3 max(zero_run - log2(d'))={mx:.2f} mean={mean:.2f}")
        print(f"RESULT Q4 adjacent joint failures (c=1/4): {joint}")
        if wmax > 8:
            ok = False
        # Q2b: the lever where it bites -- demanding c near the observed
        # margin floor (~0.87). W = minimal window offset so that SOME
        # d' in [ceil(Rd), ceil(Rd)+W] meets rho >= g + c*d'.
        for (cn, cd) in [(17, 20), (7, 8), (9, 10)]:
            wmax_b = 0
            wtot = 0
            nfail0 = 0
            for d in range(24, DMAX + 1):
                g = -(-bn * d // bd)
                dp = -(-rn * d // rd)
                w = 0
                while True:
                    dpw = dp + w
                    if (rho(d, g, dpw) - g) * cd >= cn * dpw:
                        break
                    w += 1
                    if w > 300:
                        break
                if w > 0:
                    nfail0 += 1
                wmax_b = max(wmax_b, w)
                wtot += w
            print(f"RESULT Q2b c={cn}/{cd} base_failures={nfail0} W_max={wmax_b} W_mean={wtot/(DMAX-23):.3f}")
    print("RESULT", "COMPLETE" if ok else "WINDOW_BOUND_FAILED", "design_freedom_stats")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
