#!/usr/bin/env python3
"""Exploratory probe (calibration, no claim): exact relation E_k at k=9..14,
heights <= 300 — minimal forbidden factors through length 12, and whether the
first Sturmian-only bans ('2221222', '12221222') become window-forbidden."""
import sys

ELL_MAX = 300
FLEN = 12

ns = [None, 1]
while len(ns) <= ELL_MAX + 3:
    ns.append((3 * ns[-1] + 1) // 2)

def preimage(lo, hi):
    return (3 * lo + 1) // 2, (3 * (hi + 1) + 1) // 2 - 1

def r_iter(m, j):
    for _ in range(j):
        m = (2 * m) // 3
    return m

def nfa_lang(states, trans, maxlen):
    full = frozenset(states)
    lang = set([""])
    frontier = [("", full)]
    for _ in range(maxlen):
        nxt = []
        for w, ss in frontier:
            for a in "12":
                tt = set()
                for s in ss:
                    tt |= trans.get((s, a), set())
                if tt:
                    lang.add(w + a)
                    nxt.append((w + a, frozenset(tt)))
        frontier = nxt
    return lang

def minimal_forbidden(lang, maxlen):
    out = []
    for m in range(1, maxlen + 1):
        for i in range(2 ** m):
            w = "".join("12"[(i >> j) & 1] for j in range(m))
            if w in lang:
                continue
            if m == 1 or (w[1:] in lang and w[:-1] in lang):
                out.append(w)
    return sorted(out, key=lambda w: (len(w), w))

for k in range(9, 15):
    wk = list(range(ns[k], ns[k + 1]))
    union = set()
    for ell in range(k + 1, ELL_MAX + 1):
        for u in wk:
            lo, hi = u, u
            for _ in range(ell - k):
                lo, hi = preimage(lo, hi)
            assert ns[ell] <= lo and hi < ns[ell + 1]
            thr = 2 * ns[ell - 1]
            for delta, a, b in ((1, max(lo, thr), hi), (2, lo, min(hi, thr - 1))):
                if ell - delta < k:
                    continue
                a += a & 1
                b -= b & 1
                if a > b:
                    continue
                j = (ell - delta) - k
                w0 = r_iter(a // 2, j)
                w1 = r_iter(b // 2, j)
                for w in range(w0, w1 + 1):
                    union.add((u, delta, w))
    trans = {}
    for (u, d, w) in union:
        trans.setdefault((u, str(d)), set()).add(w)
    lang = nfa_lang(wk, trans, FLEN)
    mf = minimal_forbidden(lang, FLEN)
    probe = {w: (w in lang) for w in ("2221222", "12221222", "1221221221")}
    print(f"k={k} |W_k|={len(wk)} edges={len(union)} "
          f"minimal_forbidden_through_12={mf} sturmian_gap_words_allowed={probe}",
          flush=True)
print("PROBE_DONE")
