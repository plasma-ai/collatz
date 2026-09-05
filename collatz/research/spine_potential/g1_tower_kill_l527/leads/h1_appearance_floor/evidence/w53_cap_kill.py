#!/usr/bin/env python3
"""
W_{5/3} kills the (H) cap at every denominator with liminf poly(K) >= 5.

RESOLVE 1.17 evidence driver. Stdlib only. Every verdict-determining
comparison is an exact integer comparison; floats appear only in
reading-only display columns and never decide a check.

Word: W53 = 1^{d_0} 0 1^{d_1} 0 1^{d_2} 0 ..., d_0 = 21,
d_{i+1} = floor((5*d_i + 2)/3) -- the extremal single-zero word of the
19/10-floor section on positional_height_complexity_fence.

Conventions (fence page): O_m ones-count, C_m carry (C_{m+1} = 3^{w_m} C_m
+ w_m 2^m), H_w(m) = (3^{O_m} + C_m)/2^m, H*_w(N) = max_{m<=N} H_w(m);
v_k = length of the 1-run starting at k, A_k = 3 v_k - 2k, pd(k) iff
A_k >= A_l for all l > k; H1 iff pd depths (v at pd times) -> infinity;
R_w(K) = 1 + largest first-occurrence start of a length-K factor,
h_K = R_w(K) + K; lambda = log2(3/2).

Battery:
  A. H1 mechanism, executed: anchor scores B_i = 3 d_i - 2 r_i
     non-increasing with drops (5 d_i + 2) mod 3 in {0,1,2}; brute-force
     pd (suffix maxima of A_k) == exactly the run anchors on the guarded
     prefix; pd depth at anchor i = d_i, strictly increasing.
  B. DIV* certificate: at every block end (position m, ones O, block i):
     exact 3^O >= 2^(m+i), so P at block ends grows without bound.
  C. Global p_w(K), R_w(K): enumeration on the per-K sufficient prefix
     (through end of block j*+1, j* = first i with d_i >= K), with a
     stability check against the longer cut j*+2 (coverage lemma executed).
  D. Complexity linearity (own-chain lemma): p_w(K) <= 2.5*K + 2*log2(K)
     as the exact integer check 2*p <= 5*K + 4*ceil(log2 K); display p/K.
  E. THE KILL, exact: log2 H*_w(h_K) > p_w(K)/q for q in
     {1, ceil(log2 K), ceil(sqrt K), 5, K}: sufficient bit_length check
     q*(bitlen(num)-1-m) >= p+1 (num = 3^O + C at the maximising m), with
     exact big-integer fallback num^q > 2^(m*q + p) when inconclusive.
  F. The F''-route arithmetic at denominator 5, exact:
     5*(lambda*K - 1) > p_w(K)  <=>  3^(5K) > 2^(5K + p + 5).
  G. Mutation controls:
     m1: flip one mid-run bit -> "pd set == anchors" FAILS;
     m2: schedule d_{i+1} = floor(9*d_i/5) (c = 9/5 > 5/3) -> anchor
         scores eventually RISE (H1 battery non-vacuous);
     m3: L614's linear schedule d_i = i+4 -> p(300) > 3*300 (linearity is
         a geometric-growth property, not generic single-zero behavior).

Run:  python3 w53_cap_kill.py [outdir]     (default: ./out beside driver)
Green = exit 0 and terminal line CHECKS=<n> FAILURES=0.
"""

import json
import math
import os
import sys

CHECKS = 0
FAILURES = 0
RESULTS = {}


def check(name, ok, payload=None):
    global CHECKS, FAILURES
    CHECKS += 1
    if not ok:
        FAILURES += 1
    tag = "PASS" if ok else "FAIL"
    extra = "" if payload is None else f": {payload}"
    print(f"{tag} {name}{extra}")
    RESULTS[name] = {"ok": bool(ok), "payload": payload}


# ---------------------------------------------------------------- word build

def schedule_w53(nblocks):
    d = [21]
    while len(d) < nblocks:
        d.append((5 * d[-1] + 2) // 3)
    return d


def build_single_zero(d):
    """word string, run-start positions r_i, block-end positions e_i."""
    parts, r, e, pos = [], [], [], 0
    for di in d:
        r.append(pos)
        parts.append("1" * di + "0")
        pos += di + 1
        e.append(pos)  # position just past block i's zero
    return "".join(parts), r, e


# ------------------------------------------------------- exact height ledger

def height_numerators(w):
    """num_m = 3^{O_m} + C_m for m = 0..len(w); H(m) = num_m / 2^m."""
    O, C, p3 = 0, 0, 1
    nums = [p3 + C]
    for m, ch in enumerate(w):
        if ch == "1":
            C = 3 * C + (1 << m)
            O += 1
            p3 *= 3
        nums.append(p3 + C)
    return nums


def hstar_pair(nums, N):
    """(num, m) with H*_w(N) = num / 2^m, exact running max over m <= N."""
    bn, bm = nums[0], 0
    for m in range(1, N + 1):
        # nums[m]/2^m > bn/2^bm  <=>  nums[m] << bm  >  bn << m
        if (nums[m] << bm) > (bn << m):
            bn, bm = nums[m], m
    return bn, bm


# ------------------------------------------------------------- pd machinery

def runs_v(w):
    n = len(w)
    v = [0] * (n + 1)
    for k in range(n - 1, -1, -1):
        v[k] = v[k + 1] + 1 if w[k] == "1" else 0
    return v[:n]


def pd_set_bruteforce(w, upto):
    """pd(k) for k < upto via suffix maxima of A over the WHOLE built word."""
    v = runs_v(w)
    A = [3 * v[k] - 2 * k for k in range(len(w))]
    out, smax = [False] * len(w), -(10 ** 18)
    for k in range(len(w) - 1, -1, -1):
        if A[k] >= smax:
            out[k] = True
        smax = max(smax, A[k])
    return out[:upto], A


# ---------------------------------------------------------- factor censuses

def factors_first_occ(w, K, cutoff):
    """{factor: first start} over starts s with s+K <= cutoff."""
    seen = {}
    for s in range(0, cutoff - K + 1):
        f = w[s:s + K]
        if f not in seen:
            seen[f] = s
    return seen


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else \
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
    os.makedirs(outdir, exist_ok=True)

    NB = 12
    d = schedule_w53(NB)
    w, r, e = build_single_zero(d)
    n = len(w)
    print(f"W53 schedule d[0..{NB-1}] = {d}")
    print(f"built length = {n}")

    # ---- A. H1 mechanism
    drops = [3 * d[i] - 2 * r[i] - (3 * d[i + 1] - 2 * r[i + 1])
             for i in range(NB - 1)]
    check("A1 anchor drops equal (5d_i+2) mod 3, all in {0,1,2}",
          all(dr == (5 * d[i] + 2) % 3 and dr in (0, 1, 2)
              for i, dr in enumerate(drops)),
          {"drops": drops})

    guard = e[NB - 3]  # verify pd only below the last-2-blocks guard
    pd, _ = pd_set_bruteforce(w, guard)
    anchors = set(x for x in r if x < guard)
    pdset = set(k for k in range(guard) if pd[k])
    check("A2 brute-force pd set == run anchors exactly (guarded prefix)",
          pdset == anchors,
          {"pd_times": len(pdset), "guard": guard})
    v = runs_v(w)
    depths = [v[x] for x in sorted(pdset)]
    check("A3 pd depths are d_0 < d_1 < ... strictly increasing",
          depths == d[:len(depths)] and
          all(a < b for a, b in zip(depths, depths[1:])),
          {"depths": depths})

    # ---- B. DIV* certificate
    O = 0
    okB, tab = True, []
    pos = 0
    for i, di in enumerate(d):
        O += di
        pos += di + 1
        okB = okB and (3 ** O >= 1 << (pos + i))
        tab.append((i, pos, O))
    check("B1 exact 3^O >= 2^(m+i) at every block end (P -> inf)",
          okB, {"last": tab[-1]})

    # ---- C/D/E/F. per-K battery
    nums = height_numerators(w)
    Ks = sorted(set(
        [50, 80] +
        [d[j] + 2 for j in range(3, 8)] +
        [d[j] + 3 for j in range(3, 8)] +
        [(13 * d[j]) // 10 for j in range(3, 8)]))
    rows = []
    okC_stab, okC_R, okD, okF = True, True, True, True
    kill_tab = {q_name: True for q_name in ("q=1", "q=log", "q=sqrt",
                                            "q=5", "q=K")}
    for K in Ks:
        jstar = next(i for i, di in enumerate(d) if di >= K)
        if jstar + 2 >= NB:
            raise RuntimeError("build more blocks")
        cut1, cut2 = e[jstar + 1], e[jstar + 2]
        F1 = factors_first_occ(w, K, cut1)
        F2 = factors_first_occ(w, K, cut2)
        okC_stab = okC_stab and set(F1) == set(F2)
        p = len(F1)
        R = 1 + max(F1.values())
        okC_R = okC_R and all(F2[f] == F1[f] for f in F1)
        h = R + K
        # D: 2p <= 5K + 4 ceil(log2 K)
        okD = okD and 2 * p <= 5 * K + 4 * math.ceil(math.log2(K))
        # E: exact kill verdicts
        num, m = hstar_pair(nums, h)
        bl = num.bit_length()
        # exact integer sqrt ceiling: smallest s with s*s >= K
        s = math.isqrt(K)
        qs = {"q=1": 1, "q=log": (K - 1).bit_length(),
              "q=sqrt": s if s * s >= K else s + 1, "q=5": 5, "q=K": K}
        verdicts = {}
        for qn, q in qs.items():
            suff = q * (bl - 1 - m) >= p + 1
            if suff:
                verdicts[qn] = True
            else:  # exact fallback
                verdicts[qn] = num ** q > (1 << (m * q + p))
            kill_tab[qn] = kill_tab[qn] and verdicts[qn]
        # F: 3^(5K) > 2^(5K + p + 5)
        okF_this = 3 ** (5 * K) > (1 << (5 * K + p + 5))
        okF = okF and okF_this
        log2H = (bl - 1 - m)  # exact lower bound on log2 H*
        rows.append({"K": K, "jstar": jstar, "p": p, "R": R, "h": h,
                     "p_over_K": round(p / K, 4),
                     "log2Hstar_lb": log2H,
                     "log2Hstar_over_K": round(log2H / K, 3),
                     "ratio_log2H_over_p": round(log2H / p, 4),
                     "verdicts": verdicts, "F_denom5": okF_this})
        print(f"  K={K:5d} j*={jstar} p={p:5d} p/K={p/K:6.4f} "
              f"R={R:6d} h={h:6d} log2H*>={log2H:5d} "
              f"(={log2H/K:5.2f}K) log2H*/p={log2H/p:5.3f} "
              f"kills={ {k: v for k, v in verdicts.items()} }")

    check("C1 factor census stable between cuts j*+1 and j*+2 "
          "(coverage lemma executed)", okC_stab)
    check("C2 first-occurrence starts identical under the longer cut "
          "(R_w(K) global)", okC_R)
    check("D1 exact 2 p(K) <= 5 K + 4 ceil(log2 K) at every tested K "
          "(p <= 2.5K + 2 log2 K)", okD,
          {"p_over_K_range": [min(x["p_over_K"] for x in rows),
                              max(x["p_over_K"] for x in rows)]})
    for qn in ("q=1", "q=log", "q=sqrt", "q=5", "q=K"):
        check(f"E {qn}: log2 H*(h_K) > p(K)/q at EVERY tested K "
              f"(exact)", kill_tab[qn])
    check("F1 exact 3^(5K) > 2^(5K+p+5) at every tested K "
          "(5*(lambda K - 1) > p: the F''-route kill at denominator 5)",
          okF)
    ratios = [x["ratio_log2H_over_p"] for x in rows]
    check("F2 measured min over tested K of log2H*/p (constant-denominator "
          "boundary; reading-only)", True,
          {"min_ratio": min(ratios), "max_ratio": max(ratios)})

    # ---- G. mutations
    # m1: flip a mid-run bit in block 5 -> pd set changes off anchors
    k_flip = r[5] + d[5] // 2
    wm = w[:k_flip] + ("0" if w[k_flip] == "1" else "1") + w[k_flip + 1:]
    pdm, _ = pd_set_bruteforce(wm, guard)
    pdmset = set(k for k in range(guard) if pdm[k])
    check("G1 mutation: one flipped mid-run bit breaks pd==anchors",
          pdmset != anchors, {"flip_at": k_flip})
    # m2: c = 9/5 > 5/3 -> anchor scores rise eventually
    d2 = [21]
    while len(d2) < 10:
        d2.append(9 * d2[-1] // 5)
    _, r2, _ = build_single_zero(d2)
    B2 = [3 * d2[i] - 2 * r2[i] for i in range(len(d2))]
    check("G2 mutation: schedule c=9/5 (> 5/3) has RISING anchor scores "
          "(H1 battery non-vacuous)",
          any(B2[i + 1] > B2[i] for i in range(len(B2) - 1)),
          {"B": B2})
    # m3: L614 linear schedule -> p(300) > 900
    d3 = [i + 4 for i in range(0, 320)]
    w3, _, e3 = build_single_zero(d3)
    j3 = next(i for i, di in enumerate(d3) if di >= 300)
    F3 = factors_first_occ(w3, 300, e3[min(j3 + 1, len(e3) - 1)])
    check("G3 mutation: L614 linear schedule has p(300) > 3*300 "
          "(linearity needs geometric growth)",
          len(F3) > 900, {"p_300": len(F3)})

    RESULTS["rows"] = rows
    RESULTS["schedule"] = d
    with open(os.path.join(outdir, "w53_cap_kill.json"), "w") as fh:
        json.dump(RESULTS, fh, indent=1, sort_keys=True)
    print(f"CHECKS={CHECKS} FAILURES={FAILURES}")
    sys.exit(0 if FAILURES == 0 else 1)


if __name__ == "__main__":
    main()
