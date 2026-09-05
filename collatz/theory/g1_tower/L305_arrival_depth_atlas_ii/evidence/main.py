#!/usr/bin/env python3
"""Evidence for L305 (the arrival-depth atlas, part II).

What this checks
----------------
Re-executes the manufacture-instrument census from first principles
and reproduces its frozen exact counts: the run/depth census (MF0),
the ledger identity and its stretch distribution (MF2), the
per-window run-length spectra with discrepancy tags (MF1), the
strata per run (MF3), the engineered families under the same
instrument (MF4), and the wall touchpoint (MF5).  Everything --
the T-orbits, the parity words, the D3 backward profiles with a
certified anchor, the pd predicate, the Phi funding signs, the CRT
lifts of the engineered schedule words -- is recomputed here from
scratch in exact integer arithmetic (no floats anywhere).

The census convention repair (loud): the frozen MF0 encoding keyed
BOTH sides of its multiset equality by the same v(run start) call,
making that clause structurally tautological as coded.  Here the
two sides are computed independently: arrival depths by the 2-adic
valuation v(y) = v_2(y + 1) of the VALUE y arrived at (a halving
into odd y), interior run lengths by COUNTING the parity word alone
(no valuation call).  The multiset equality of {arrival depths} and
{unclipped interior run lengths} -- run profile IS the depth
profile -- is then substantive, and the per-event form (every
unclipped interior run has length exactly v(run start)) is asserted
event by event.

Quick mode (--quick): the battery leg + the engineered families.
1.  MF0 on the battery leg: 9,685 raw arrivals / 735 distinct
    values; depth multiset == unclipped-run length multiset;
    fences 505 head runs, 260 clipped runs (r <= v there), 208
    final-point arrivals.
2.  MF2 on the battery leg: the ledger identity 3 v(x_b) =
    2 g + prof[a+1] exact on every interior consecutive-pd stretch;
    floor 3 dep >= 2 g everywhere; max g = 11; the adjacent
    convention g' = b - a FAILS the floor on exactly 807 stretches
    (the strict-interior convention is load-bearing).
3.  MF3 on the battery leg (W = 128): critical-or-above stratum 36
    raw = 36 distinct (deep 7, max depth 7, pd 31/36);
    below-critical 1,659 raw / 347 distinct (deep 97, max depth 9,
    pd 1,612/1,659); hot-deep/total-deep = 7/104.
4.  MF1 hot windows on the battery: exactly 3 at W = 128 (max
    complete run 60) and 1 at W = 256 (max run 181); RL2's
    unconditional form r (b - a) <= D_w - m_w holds in every window
    at both alphas.
5.  MF4 engineered families: the DEEPTOP schedule (blocks 1^j 0^3,
    j += 4; word 250, 250-bit member, 1 seed bit/step) has 108
    in-word pd hops with EXACTLY 9 funded, and the 9 reproduce the
    frozen calibration table row for row ((a, b, N, O, dv, v_a,
    v_b), O = N - 3 on every row, sign strictly +1, all tail-loud,
    none the FL1 quantum, pairwise non-adjacent, v_b = next block
    depth); the TOWER schedule (blocks 1^j 0^j, j -> ceil(3j/2);
    density exactly 1/2, word 268) has 139 in-word hops, 0 funded;
    the cascades t0 in {4, 6, 9} (stages t' = ceil((5t+2)/3))
    realize interior stage depths exactly at 1 seed bit/step
    (282/383/323 bits; final-stage depths realized 116/159/138
    against engineered lengths 116/158/136 -- the post-word parity
    is not engineered, so the final depth is pinned only from
    below), 115/157/136 in-word hops with ZERO funded, and max
    interior pd-free stretch g = 5 on all three.
6.  MF5 wall touchpoint: exact full-word discrepancies at
    alpha = 39168/62539 -- DEEPTOP end/max = 3,966,580/4,084,084;
    cascades end = max = 6,215,388/8,575,859/7,236,138 with min 0;
    TOWER end = -2,116,798, max 93,484; DEEPTOP and the cascades
    sit ABOVE the wall, TOWER below (exact cross-multiplication).

Full mode (default) adds the dense and fresh legs:
7.  MF0 census at scale: dense odd [3, 2^14) H = 200 -- 683,569 raw
    arrivals / 4,941 distinct (fences 8,191 / 4,138 / 4,053); fresh
    odd [2^14 + 1, 2^15) H = 120 -- 340,338 raw / 9,444 distinct
    (fences 8,192 / 3,947 / 4,048).
8.  MF2 at scale: the identity exact on ALL 1,435,282 raw interior
    stretches (41,529 distinct by value pair); dense g = 0 bucket
    8,913 distinct with slack = 0 on 3,266 (immediate re-pay can
    run balance-flat); every g >= 1 bucket has min slack >= 1 on
    every leg; max g = 16 / 16 / 11; the adjacent convention fails
    on 5,698 / 10,410 / 807 stretches per leg.
9.  MF1 at scale: dense W = 128 -- 8,191 windows, ALL
    below-critical, 397,277 complete runs, max run 14, spectrum
    1: 335,309 / 2: 25,446 / 3: 18,463 / 4: 10,198 / 5: 2,941 /
    6: 3,826 / 7: 626 / 8: 301 / >8: 167; hot windows exist only
    at W = 64 on the searched legs (252 dense / 177 fresh); the
    plain cap r (b - a) <= D_w FAILS on 22,196 / 6,457 / 12 windows
    (alpha = 2/3, W = 64 / 128 / 256, all legs pooled); dense
    W = 128 D_w ranges [1, 17] (denominator 3) and
    [23,371, 420,029] (denominator 62,539).
10. MF3 at scale: the dense-leg critical-or-above stratum at
    W = 128 is EXACTLY EMPTY (0 of 294,463 eligible run starts;
    below-critical collapses to 21 distinct values, pd
    294,459/294,463 -- the trivial-cycle neighborhood).

Exact arithmetic only.  Deterministic.  Built on the shared
``tools`` harness.  Exit 0 iff all checks pass.

Runtime: ~1 s with --quick; ~5 s full (default).
"""

import sys

from tools import Checker, evidence_parser

# ---------------------------------------------------------------- #
# Conventions and caps (q = 3 committed domain, T-normalization).   #
# ---------------------------------------------------------------- #

DENSE_LIM, DENSE_H = 1 << 14, 200         # dense leg
FRESH_LO, FRESH_HI, FRESH_H = (1 << 14) + 1, 1 << 15, 120
W_GRID = (64, 128, 256)                   # strata window grid
W_DET = 128                               # detail window
JMIN = 3                                  # deep-arrival tag
ALPHAS = ((2, 3), (39168, 62539))         # OL1 slope; the RL3a wall
SCHED_CAP, SCHED_POST = 240, 60           # schedule word caps
CASC_T0, CASC_CAP, CASC_POST = (4, 6, 9), 420, 80
G_EDGES = (0, 1, 2, 5, 10, 20)            # stretch-length buckets
D3_CAP = 10 ** 6


def v2(n):
    return (n & -n).bit_length() - 1


def v(x):
    """germ(-1) depth v(x) = v_2(x + 1)."""
    return v2(x + 1)


def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def orbit(x0, n):
    xs = [x0]
    for _ in range(n):
        xs.append(T(xs[-1]))
    return xs


def d3_anchor(x):
    """D3(x) = max_k (3 v(T^k x) - 2k), certified stopping rule: the
    future supremum is dominated once (x_k + 1)^3 <= 2^(best + 2k)
    (soundness certificate 3^3 < 2^5).  Raises on cap exhaustion --
    never returns a cap artifact."""
    best, k, xk = 3 * v(x), 0, x
    while (xk + 1) ** 3 > 1 << (best + 2 * k):
        k += 1
        if k > D3_CAP:
            raise RuntimeError("D3 stopping rule did not fire")
        xk = T(xk)
        best = max(best, 3 * v(xk) - 2 * k)
    return best


def d3_profile(xs):
    """One certified anchor at the window end, then the backward
    recurrence prof[j] = max(3 v(x_j), prof[j+1] - 2); pd at j iff
    prof[j] = 3 v(x_j)."""
    prof = [0] * len(xs)
    prof[-1] = d3_anchor(xs[-1])
    for j in range(len(xs) - 2, -1, -1):
        prof[j] = max(3 * v(xs[j]), prof[j + 1] - 2)
    return prof


def phi_sign(xb, xa):
    """sign(Phi(x_b) - Phi(x_a)), Phi = x^24 2^(15 v); exact."""
    vb, va = v(xb), v(xa)
    lhs, rhs = xb ** 24, xa ** 24
    if vb >= va:
        lhs <<= 15 * (vb - va)
    else:
        rhs <<= 15 * (va - vb)
    return (lhs > rhs) - (lhs < rhs)


def hop_records(xs, prof):
    """Consecutive-pd hops: (a, b, O, dv, sign, minpt, tail_loud,
    fl1_quantum)."""
    pdt = [j for j in range(len(xs)) if prof[j] == 3 * v(xs[j])]
    hops = []
    for a, b in zip(pdt, pdt[1:]):
        seg = xs[a:b + 1]
        O = sum(1 for x in seg[:-1] if x & 1)
        dv = v(xs[b]) - v(xs[a])
        tl = any((xs[j] & 1) and prof[j + 1] - 2 >= 3 * v(xs[j])
                 for j in range(a, b))
        lq = (b - a == 2 and O == 1 and (xs[a] & 1)
              and xs[a] % 4 == 1 and v(xs[a]) == 1
              and xs[b] == (3 * xs[a] + 1) // 4
              and xs[b] % 8 == 3 and v(xs[b]) == 2 and dv == 1)
        hops.append((a, b, O, dv, phi_sign(xs[b], xs[a]), min(seg),
                     tl, lq))
    return pdt, hops


def maximal_runs(par):
    """Maximal 1-runs of a 0/1 list as (start, length) -- parity
    word only, no valuation call anywhere."""
    runs, i, n = [], 0, len(par)
    while i < n:
        if par[i]:
            j = i
            while j < n and par[j]:
                j += 1
            runs.append((i, j - i))
            i = j
        else:
            i += 1
    return runs


def crit_for(W):
    """Least O with 3^O >= 2^W (exact; the critical line)."""
    o = 1
    while 3 ** o < 1 << W:
        o += 1
    return o


CRIT = {W: crit_for(W) for W in W_GRID}


def gbucket(g):
    for edge in G_EDGES:
        if g <= edge:
            return edge
    return G_EDGES[-1] + 1                # ">20" bucket


def crt_lift(word):
    """The unique residue r mod 2^n whose T-orbit realizes the
    parity word (the word -> residue-class bijection); minimal
    positive representative."""
    r, n = 0, len(word)
    for i in range(n):
        x = r
        for _ in range(i):
            x = T(x)
        if (x & 1) != word[i]:
            r += 1 << i
    return r if r > 0 else 1 << n


def build_schedule(kind, ncap):
    """DEEPTOP: blocks 1^j 0^3, j += 4.  TOWER: blocks 1^j 0^j,
    j -> ceil(3j/2).  Whole blocks appended while the word is
    shorter than ncap."""
    word, j, sched = [], 4, []
    while len(word) < ncap:
        sched.append((len(word), j))
        if kind == "DEEPTOP":
            word += [1] * j + [0] * 3
            j += 4
        else:
            word += [1] * j + [0] * j
            j += (j + 1) // 2
    return word, sched


def cascade_word(t0):
    """Cascade parity word: stages t, t' = ceil((5t+2)/3), single 0
    separators, total length <= CASC_CAP."""
    stages, t, length = [], t0, t0
    while True:
        stages.append(t)
        t2 = (5 * t + 4) // 3
        if length + 1 + t2 > CASC_CAP:
            break
        length += 1 + t2
        t = t2
    word = []
    for i, ti in enumerate(stages):
        if i:
            word.append(0)
        word += [1] * ti
    return word, stages


# ---------------------------------------------------------------- #
# Legs.                                                             #
# ---------------------------------------------------------------- #


def battery_orbits():
    bats = [orbit(x0, 50) for x0 in range(3, 1000, 2)]
    for x0, h in ((27, 300), (703, 300), (26623, 400)):
        bats.append(orbit(x0, h))
    bats.append(orbit((1 << 20) - 1, 250))
    bats.append(orbit((1 << 60) - 1, 800))
    bats.append(orbit((1 << 181) - 1, 3000))
    return bats


def legs(full):
    out = []
    if full:
        out.append(("dense", [orbit(x0, DENSE_H)
                              for x0 in range(3, DENSE_LIM, 2)]))
        out.append(("fresh", [orbit(x0, FRESH_H)
                              for x0 in range(FRESH_LO, FRESH_HI, 2)]))
    out.append(("battery", battery_orbits()))
    return out


# ---------------------------------------------------------------- #
# The single-pass census (MF0-MF3 accumulators per leg).            #
# ---------------------------------------------------------------- #


def new_acc():
    return {"arr_raw": {}, "arr_ded": {}, "arr_final": 0,
            "len_raw": {}, "runs_head": 0, "runs_clip": 0,
            "clip_ok": True, "event_ok": True,
            "strata": {}, "win": {}, "spec": {}, "disc": {},
            "rl2_ok": True, "rl2_plain": {},
            "st_raw": 0, "st_ded": set(), "st_tab": {},
            "mf2_ok": True, "mf2_floor": True, "convB_viol": 0}


def analyse(xs, acc):
    """One pass over one orbit.  Word positions 0..n-1 (xs has n+1
    points; an arrival at point n has no in-word run -- fenced)."""
    n = len(xs) - 1
    par = [x & 1 for x in xs[:-1]]
    pre = [0]
    for b in par:
        pre.append(pre[-1] + b)
    prof = d3_profile(xs)
    runs = maximal_runs(par)
    clipped = {s for s, r in runs if s + r >= n}

    # -- MF0 side 1 (values): arrivals = halvings into odd y, depth
    #    v(y) by the 2-adic valuation of the value.
    for k in range(n - 1):
        if not (xs[k] & 1) and xs[k + 1] & 1:
            d = v(xs[k + 1])
            if k + 1 not in clipped:
                acc["arr_raw"][d] = acc["arr_raw"].get(d, 0) + 1
            acc["arr_ded"].setdefault(d, set()).add(xs[k + 1])
    if n >= 1 and not par[n - 1] and xs[n] & 1:
        acc["arr_final"] += 1

    # -- MF0 side 2 (parity word): interior run LENGTHS by counting.
    for s, r in runs:
        if s == 0:
            acc["runs_head"] += 1
            continue
        if s in clipped:
            acc["runs_clip"] += 1
            acc["clip_ok"] = acc["clip_ok"] and r <= v(xs[s])
        else:
            acc["len_raw"][r] = acc["len_raw"].get(r, 0) + 1
            acc["event_ok"] = acc["event_ok"] and r == v(xs[s])
        # -- MF3: strata + pd tag per interior run start
        d = v(xs[s])
        pd_here = prof[s] == 3 * d
        for W in W_GRID:
            if s >= W:
                hot = pre[s] - pre[s - W] >= CRIT[W]
                st = acc["strata"].setdefault(
                    (W, hot), {"n": 0, "ded": set(), "deep": 0,
                               "pd": 0, "maxd": 0})
                st["n"] += 1
                st["ded"].add(xs[s])
                if d >= JMIN:
                    st["deep"] += 1
                if pd_here:
                    st["pd"] += 1
                st["maxd"] = max(st["maxd"], d)

    # -- MF1: disjoint W-windows -- spectra + discrepancy tags
    for W in W_GRID:
        for w0 in range(0, n - W + 1, W):
            O_w = pre[w0 + W] - pre[w0]
            hot = 3 ** O_w > 1 << W
            complete, mx = 0, 0
            hist = acc["spec"].setdefault((W, hot), {})
            best_run = 0
            for s, r in runs:
                if s >= w0 and s + r <= w0 + W:
                    complete += 1
                    mx = max(mx, r)
                    hist[min(r, 9)] = hist.get(min(r, 9), 0) + 1
                    best_run = max(best_run, r)
            wacc = acc["win"].setdefault(
                (W, hot), {"n": 0, "runs": 0, "maxr": 0})
            wacc["n"] += 1
            wacc["runs"] += complete
            wacc["maxr"] = max(wacc["maxr"], mx)
            for a, b in ALPHAS:
                dmax = dmin = cur = 0
                for t in range(w0, w0 + W):
                    cur += (b - a) if par[t] else -a
                    dmax = max(dmax, cur)
                    dmin = min(dmin, cur)
                acc["rl2_ok"] = (acc["rl2_ok"]
                                 and best_run * (b - a) <= dmax - dmin)
                if best_run * (b - a) > dmax:
                    key = (W, (a, b))
                    acc["rl2_plain"][key] = \
                        acc["rl2_plain"].get(key, 0) + 1
                dacc = acc["disc"].setdefault(
                    (W, hot, (a, b)), {"lo": None, "hi": None})
                if dacc["hi"] is None or dmax > dacc["hi"]:
                    dacc["hi"] = dmax
                if dacc["lo"] is None or dmax < dacc["lo"]:
                    dacc["lo"] = dmax

    # -- MF2: interior consecutive-pd stretches (head/tail fenced)
    pdt = [j for j in range(n + 1) if prof[j] == 3 * v(xs[j])]
    for a, b in zip(pdt, pdt[1:]):
        g = b - a - 1
        dep = v(xs[b])
        slack = 3 * dep - 2 * g
        acc["mf2_ok"] = acc["mf2_ok"] and slack == prof[a + 1]
        acc["mf2_floor"] = acc["mf2_floor"] and 3 * dep >= 2 * g
        acc["st_raw"] += 1
        key = (xs[a], xs[b])
        if key not in acc["st_ded"]:
            acc["st_ded"].add(key)
            if 3 * dep < 2 * (b - a):     # adjacent-convention probe
                acc["convB_viol"] += 1
            row = acc["st_tab"].setdefault(
                gbucket(g), {"n": 0, "minsl": None, "maxg": 0,
                             "sl0": 0})
            row["n"] += 1
            if row["minsl"] is None or slack < row["minsl"]:
                row["minsl"] = slack
            row["maxg"] = max(row["maxg"], g)
            if slack == 0:
                row["sl0"] += 1


# ---------------------------------------------------------------- #
# Checks.                                                           #
# ---------------------------------------------------------------- #

FROZEN = {
    #             raw      ded   head  clip  final
    "dense":   (683569,   4941,  8191, 4138, 4053),
    "fresh":   (340338,   9444,  8192, 3947, 4048),
    "battery":   (9685,    735,   505,  260,  208),
}
CONV_B = {"dense": 5698, "fresh": 10410, "battery": 807}
MAX_G = {"dense": 16, "fresh": 16, "battery": 11}
DEEPTOP_TABLE = [
    # (a,  b,   N,  O,  dv, v_a, v_b)
    (0,    7,   7,  4,   4,  4,   8),
    (9,   18,   9,  6,   6,  6,  12),
    (21,  33,  12,  9,   7,  9,  16),
    (38,  52,  14, 11,   9, 11,  20),
    (58,  75,  17, 14,  10, 14,  24),
    (83, 102,  19, 16,  12, 16,  28),
    (112, 133, 21, 18,  14, 18,  32),
    (144, 168, 24, 21,  15, 21,  36),
    (181, 207, 26, 23,  17, 23,  40),
]


def check_mf0(checker, accs):
    ok = True
    for label, acc in accs:
        raw, ded, head, clip, fin = FROZEN[label]
        tot = sum(acc["arr_raw"].values())
        dtot = sum(len(s) for s in acc["arr_ded"].values())
        ok = ok and acc["arr_raw"] == acc["len_raw"]
        ok = ok and acc["event_ok"] and acc["clip_ok"]
        ok = ok and (tot + clip, dtot) == (raw, ded)
        ok = ok and (acc["runs_head"], acc["runs_clip"],
                     acc["arr_final"]) == (head, clip, fin)
    legs_txt = "/".join(l for l, _ in accs)
    checker.check(
        f"MF0 census-exact ({legs_txt}): arrival depths (valuation "
        "of the value at each halving into odd) equal unclipped "
        "interior run LENGTHS (counted from the parity word alone) "
        "as multisets, event-by-event r = v(start), and the frozen "
        "raw/distinct/fence counts reproduce exactly", ok)


def check_mf2(checker, accs, full):
    ok = True
    for label, acc in accs:
        ok = ok and acc["mf2_ok"] and acc["mf2_floor"]
        ok = ok and acc["convB_viol"] == CONV_B[label]
        mg = max(r["maxg"] for r in acc["st_tab"].values())
        ok = ok and mg == MAX_G[label]
        for edge, row in acc["st_tab"].items():
            if edge >= 1:
                ok = ok and row["minsl"] >= 1
    if full:
        raw = sum(acc["st_raw"] for _, acc in accs)
        ded = sum(len(acc["st_ded"]) for _, acc in accs)
        ok = ok and (raw, ded) == (1435282, 41529)
        dense = dict(accs)["dense"]
        ok = ok and dense["st_tab"][0]["n"] == 8913
        ok = ok and dense["st_tab"][0]["sl0"] == 3266
    scale = ("1,435,282 raw / 41,529 distinct stretches; dense "
             "g = 0 bucket 8,913 with 3,266 balance-flat; "
             if full else "")
    checker.check(
        "MF2 ledger identity: 3 v(x_b) = 2 g + prof[a+1] exact on "
        f"every interior consecutive-pd stretch ({scale}floor "
        "3 dep >= 2 g everywhere; g >= 1 buckets all carry positive "
        "head balance; max g and the adjacent-convention violation "
        "counts (g' = b - a fails the floor) reproduce exactly)", ok)


def check_mf1(checker, accs, full):
    ok = all(acc["rl2_ok"] for _, acc in accs)
    accd = dict(accs)
    bat = accd["battery"]
    ok = ok and bat["win"].get((128, True), {}).get("n") == 3
    ok = ok and bat["win"][(128, True)]["maxr"] == 60
    ok = ok and bat["win"].get((256, True), {}).get("n") == 1
    ok = ok and bat["win"][(256, True)]["maxr"] == 181
    if full:
        dn = accd["dense"]
        ok = ok and (128, True) not in dn["win"]
        wd = dn["win"][(128, False)]
        ok = ok and (wd["n"], wd["runs"], wd["maxr"]) == (8191, 397277, 14)
        ok = ok and dn["spec"][(128, False)] == {
            1: 335309, 2: 25446, 3: 18463, 4: 10198, 5: 2941,
            6: 3826, 7: 626, 8: 301, 9: 167}
        ok = ok and dn["win"][(64, True)]["n"] == 252
        ok = ok and accd["fresh"]["win"][(64, True)]["n"] == 177
        ok = ok and (128, False) not in accd["fresh"]["win"]
        plain = {}
        for _, acc in accs:
            for (W, ab), c in acc["rl2_plain"].items():
                if ab == (2, 3):
                    plain[W] = plain.get(W, 0) + c
        ok = ok and plain == {64: 22196, 128: 6457, 256: 12}
        d3 = dn["disc"][(128, False, (2, 3))]
        dw = dn["disc"][(128, False, (39168, 62539))]
        ok = ok and (d3["lo"], d3["hi"]) == (1, 17)
        ok = ok and (dw["lo"], dw["hi"]) == (23371, 420029)
    scale = (" at scale: dense W = 128 all-below-critical spectrum "
             "exact, hot windows only at W = 64 (252/177), plain-cap "
             "failures 22,196/6,457/12, D_w ranges exact;" if full
             else ":")
    checker.check(
        f"MF1 spectra + discrepancy{scale} RL2's unconditional form "
        "r (b - a) <= D_w - m_w holds in EVERY window at both alphas "
        "(the plain cap r (b - a) <= D_w fails -- D must be "
        "anchored); battery hot windows 3 @ W=128 (max run 60), "
        "1 @ W=256 (max run 181)", ok)


def check_mf3(checker, accs, full):
    accd = dict(accs)
    bat = accd["battery"]
    hot = bat["strata"][(128, True)]
    cold = bat["strata"][(128, False)]
    ok = (hot["n"], len(hot["ded"]), hot["deep"], hot["maxd"],
          hot["pd"]) == (36, 36, 7, 7, 31)
    ok = ok and (cold["n"], len(cold["ded"]), cold["deep"],
                 cold["maxd"], cold["pd"]) == (1659, 347, 97, 9, 1612)
    ok = ok and hot["deep"] + cold["deep"] == 104
    if full:
        dn = accd["dense"]
        ok = ok and (128, True) not in dn["strata"]
        dcold = dn["strata"][(128, False)]
        ok = ok and (dcold["n"], len(dcold["ded"]),
                     dcold["pd"]) == (294463, 21, 294459)
    scale = ("; dense-leg hot stratum EXACTLY EMPTY (0 of 294,463 "
             "eligible; cold collapses to 21 distinct values, the "
             "trivial-cycle neighborhood)" if full else "")
    checker.check(
        "MF3 strata per run: battery critical-or-above stratum 36 "
        "raw = 36 distinct (deep 7, max depth 7, pd 31/36) vs "
        "below-critical 1,659/347 (deep 97, max depth 9, pd "
        f"1,612/1,659); hot-deep/total-deep = 7/104{scale}", ok)


def check_mf4(checker):
    ok = True
    # (a) schedules
    for kind, exp_hops, exp_funded in (("DEEPTOP", 108, 9),
                                       ("TOWER", 139, 0)):
        word, sched = build_schedule(kind, SCHED_CAP)
        n = len(word)
        x0 = crt_lift(word)
        xs = orbit(x0, n + SCHED_POST)
        ok = ok and all((xs[i] & 1) == word[i] for i in range(n))
        ok = ok and all(v(xs[s]) == j for s, j in sched)
        prof = d3_profile(xs)
        _pdt, hops = hop_records(xs, prof)
        in_word = [h for h in hops if h[1] <= n]
        funded = [h for h in in_word if h[4] >= 0]
        ok = ok and (len(in_word), len(funded)) == (exp_hops,
                                                    exp_funded)
        ok = ok and x0.bit_length() == n      # 1 seed bit per step
        if kind == "DEEPTOP":
            ok = ok and n == 250
            rows = [(h[0], h[1], h[1] - h[0], h[2], h[3],
                     v(xs[h[0]]), v(xs[h[1]])) for h in funded]
            ok = ok and rows == DEEPTOP_TABLE
            ok = ok and all(h[2] == (h[1] - h[0]) - 3 for h in funded)
            ok = ok and all(h[4] == 1 and h[6] and not h[7]
                            and h[5] >= 41 for h in funded)
            fset = {h[0] for h in funded}
            ok = ok and not any(h[1] in fset for h in funded)
            blocks = dict(sched)
            for h in funded:
                sb = max(s for s in blocks if s <= h[0])
                ok = ok and v(xs[h[1]]) == blocks[sb] + 4
        else:
            ok = ok and n == 268 and 2 * sum(word) == n
    # (b) cascades
    for t0, bits, nhops, fdep in zip(CASC_T0, (282, 383, 323),
                                     (115, 157, 136), (116, 159, 138)):
        word, stages = cascade_word(t0)
        n = len(word)
        x0 = crt_lift(word)
        xs = orbit(x0, n + CASC_POST)
        ok = ok and all((xs[i] & 1) == word[i] for i in range(n))
        ok = ok and x0.bit_length() == bits and bits <= n + 1
        ok = ok and stages[-1] == {4: 116, 6: 158, 9: 136}[t0]
        pos = 0
        for i, ti in enumerate(stages):
            if i:
                pos += 1
            if i < len(stages) - 1:
                ok = ok and v(xs[pos]) == ti     # interior: exact
            else:
                # the final stage's depth is pinned only from below
                # (the post-word parity is not engineered): realized
                # 116/159/138 vs engineered lengths 116/158/136
                ok = ok and v(xs[pos]) == fdep and fdep >= ti
            pos += ti
        prof = d3_profile(xs)
        pdt, hops = hop_records(xs, prof)
        in_word = [h for h in hops if h[1] <= n]
        ok = ok and len(in_word) == nhops
        ok = ok and not any(h[4] >= 0 for h in in_word)
        gmax = max((b - a - 1 for a, b in zip(pdt, pdt[1:])),
                   default=0)
        ok = ok and gmax == 5
    checker.check(
        "MF4 engineered families: DEEPTOP word 250 realizes its "
        "schedule at 1 seed bit/step with 108 in-word hops, 9 funded "
        "reproducing the frozen calibration table row for row "
        "(O = N - 3, sign +1, tail-loud, no quantum, isolated, "
        "v_b = next block depth); TOWER word 268 (density exactly "
        "1/2) has 139 hops, 0 funded; cascades t0 = 4/6/9 realize "
        "interior stage depths exactly (finals 116/159/138 >= the "
        "engineered 116/158/136) at 282/383/323 seed bits with "
        "115/157/136 hops, ZERO funded, max pd-free stretch g = 5 "
        "(engineered loudness does not defer)", ok)


def check_mf5(checker):
    ok = True
    words = [(k, build_schedule(k, SCHED_CAP)[0])
             for k in ("DEEPTOP", "TOWER")]
    words += [(f"cascade{t0}", cascade_word(t0)[0]) for t0 in CASC_T0]
    frozen = {"DEEPTOP": (3966580, 4084084, True),
              "TOWER": (-2116798, 93484, False),
              "cascade4": (6215388, 6215388, True),
              "cascade6": (8575859, 8575859, True),
              "cascade9": (7236138, 7236138, True)}
    a, b = ALPHAS[1]
    for label, word in words:
        cur, dmax, dmin = 0, 0, 0
        for w in word:
            cur += (b - a) if w else -a
            dmax = max(dmax, cur)
            dmin = min(dmin, cur)
        above = sum(word) * b > len(word) * a
        exp_end, exp_max, exp_above = frozen[label]
        ok = ok and (cur, dmax, above) == (exp_end, exp_max,
                                           exp_above)
        if label.startswith("cascade"):
            ok = ok and dmin == 0
    checker.check(
        "MF5 wall touchpoint: exact full-word discrepancies at "
        "alpha = 39168/62539 reproduce -- DEEPTOP 3,966,580 end / "
        "4,084,084 max (above the wall), cascades end = max = "
        "6,215,388/8,575,859/7,236,138 with min 0 (above), TOWER "
        "-2,116,798 end / 93,484 max (below; the word that dies "
        "post-word)", ok)


def main():
    arguments = evidence_parser(
        'Verify L305 (the arrival-depth atlas part II): re-execute '
        'the manufacture-instrument census from first principles '
        'and reproduce its frozen exact counts.').parse_args()
    full = not arguments.quick
    checker = Checker()
    accs = []
    for label, orbs in legs(full):
        acc = new_acc()
        for xs in orbs:
            analyse(xs, acc)
        accs.append((label, acc))
    check_mf0(checker, accs)
    check_mf2(checker, accs, full)
    check_mf1(checker, accs, full)
    check_mf3(checker, accs, full)
    check_mf4(checker)
    check_mf5(checker)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
