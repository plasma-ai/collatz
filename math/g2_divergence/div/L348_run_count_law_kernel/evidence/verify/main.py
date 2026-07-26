#!/usr/bin/env python3
"""V13 original attack on L348: the law where the evidence never went.

Threats:
 A. Large NON-DYADIC windows (evidence stops at P = 2000): full
    brute force of dichotomy, zones, pinning, balance, complexity,
    law, and linear cap on random P up to 60000 -- if the
    general-window claim silently relies on dyadic structure, a
    random large P breaks it.
 B. Degenerate windows P = 4..9 (smallest legal and the cut's mod-3
    edge cases P == 0,1,2 mod 3).
 C. Near-threshold cap boundary: windows with 3^{L-1} = 2P +- small
    (P = (3^{L-1} -+ d)/2) -- the exactly-linear cap must hold the
    moment 3^{L-1} > 2P and the cover bound just below.
 D. Left-special uniqueness counted directly per length on every
    tested window.
Exit 0 iff no witness.
"""
import random
import sys

random.seed(13348)
fails = []


def s_step(x):
    y = 3 * x + 1
    v = (y & -y).bit_length() - 1
    return y >> v, v


def probe_window(P, deep=False):
    W_lo, W_hi = P, 2 * P
    c = (4 * P - 2) // 3 + 1
    dwell = {}
    words = {}  # m -> {word: [realizers]}
    for x in range(W_lo | 1, W_hi, 2):
        # walk in-window
        pts, cur = [x], x
        letters = []
        while True:
            nxt, v = s_step(cur)
            if W_lo <= nxt < W_hi:
                letters.append(v)
                pts.append(nxt)
                cur = nxt
            else:
                break
        d = len(pts)
        dwell[x] = d
        # dichotomy + zones along the in-window prefix
        for i in range(d - 1):
            xi, vi = pts[i], letters[i]
            if vi not in (1, 2):
                fails.append(("letter out of range", P, xi, vi))
            if (vi == 1) != (xi < c):
                fails.append(("dichotomy breach", P, xi, vi))
            y2 = 2 * pts[i + 1]
            if vi == 1 and y2 < 3 * P + 1:
                fails.append(("zone1 breach", P, xi))
            if vi == 2 and y2 > 3 * P - 1:
                fails.append(("zone2 breach", P, xi))
        for m in range(1, d):
            words.setdefault(m, {}).setdefault(
                tuple(letters[:m]), []
            ).append(x)
    max_d = max(dwell.values())
    # pinning + balance + per-word cover + convexity + complexity
    for m, table in words.items():
        if len(table) > m + 1:
            fails.append(("complexity breach", P, m, len(table)))
        lspecial = 0
        for w, xs in table.items():
            E = sum(w)
            if 3**m >= 2 ** (E + 1):
                fails.append(("balance breach", P, m, w))
            if len(xs) > 1:
                base = xs[0]
                if any((a - base) % 2**E for a in xs[1:]):
                    fails.append(("pinning breach", P, w))
            if len(xs) > (2 * P) // 3**m + 1:
                fails.append(("per-word cover breach", P, w, len(xs)))
            # interval convexity: consecutive odd realizers
            if any(b - a != 2 for a, b in zip(xs, xs[1:])) and any(
                dwell.get(t, 0) >= m + 1
                for t in range(xs[0] + 2, xs[-1], 2)
                if t not in xs
            ):
                # a hole in the odd interval realizing a DIFFERENT word
                # of the same length would be fine only if it realizes
                # another word; realizing none of length m breaks
                # convexity of the stratum -- check word identity
                for t in range(xs[0] + 2, xs[-1], 2):
                    if t in xs:
                        continue
                    # t must realize some length-m word (dwell >= m+1)
                    if dwell.get(t, 0) < m + 1:
                        fails.append(("convexity hole", P, w, t))
                        break
            # left-special: does some in-window point map to xs' word
            # with letter 1 AND another with letter 2?
        # count left-special words directly
        for w, xs in table.items():
            exts = set()
            for v in (1, 2):
                for x0 in range(W_lo | 1, W_hi, 2):
                    nxt, vv = s_step(x0)
                    if vv == v and W_lo <= nxt < W_hi and dwell[x0] >= m + 2:
                        # word of x0 starts with v then w?
                        cur2, lw = x0, []
                        for _ in range(m + 1):
                            nx2, v2 = s_step(cur2)
                            lw.append(v2)
                            cur2 = nx2
                        if lw[0] == v and tuple(lw[1:]) == w:
                            exts.add(v)
                            break
            if len(exts) == 2:
                lspecial += 1
        if lspecial > 1:
            fails.append(("left-special breach", P, m, lspecial))
    # the law + linear cap
    for L in range(1, max_d + 2):
        n = sum(1 for d in dwell.values() if d >= L)
        if n > L * ((2 * P) // 3 ** (L - 1) + 1):
            fails.append(("law breach", P, L, n))
        if 3 ** (L - 1) > 2 * P and n > L:
            fails.append(("linear cap breach", P, L, n))


# --- B: degenerate windows ------------------------------------------
for P in range(4, 10):
    probe_window(P)

# --- C: near-threshold windows --------------------------------------
for L in (7, 8, 9):
    T = 3 ** (L - 1)
    for d in (-3, -1, 1, 3):
        P = (T + d) // 2
        if P >= 4:
            probe_window(P)

# --- A: large random non-dyadic windows ------------------------------
for P in [random.randrange(2001, 60000) for _ in range(6)] + [59049, 43690]:
    probe_window(P)

print(f"fails={len(fails)}")
for f in fails[:10]:
    print("WITNESS:", f)
sys.exit(1 if fails else 0)
