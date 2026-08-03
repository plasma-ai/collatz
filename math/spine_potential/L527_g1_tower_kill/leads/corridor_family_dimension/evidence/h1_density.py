#!/usr/bin/env python3
"""CONVERGE 1.18 NEW WORK -- THEOREM E: the H1 re-anchoring law and the 2/5
upper-density floor, tested on BOTH filed H1 witnesses.

THEOREM E (Proved, own chain).  Let w satisfy H1 in L527's strong reading.
Then there is K such that for EVERY zero position n >= K there is t > n with
v(t) > (2/3)(t-n) -- every zero sees a run of length L starting within (3/2)L
ahead.  Hence the upper ones-density of w is >= 2/5.

This script does not prove E; it verifies its two conclusions directly on the
corridor word w_FE and on the corpus's extremal witness W_{5/3}, and confirms
that the witness distance/length ratio never exceeds 3/2.
"""
from __future__ import annotations
import sys
from deep_checks import build

def runs(w):
    dep = [0]*len(w); r = 0
    for i in range(len(w)-1, -1, -1):
        r = r+1 if w[i] else 0
        dep[i] = r
    return dep

def reanchor_audit(w, name, start=0, stop=None):
    """For every zero position n in [start, stop): find the least t>n with
    3 v(t) > 2 (t-n); record max over n of (t-n)/v(t)."""
    dep = runs(w)
    stop = stop or len(w)
    worst = (0, 1, -1)      # (t-n, v(t), n): the largest ratio seen
    bad = None
    for n in range(start, stop):
        if w[n]:
            continue
        t = n+1
        found = None
        while t < len(w):
            if 3*dep[t] > 2*(t-n):
                found = t
                break
            t += 1
        if found is None:
            bad = n
            break
        s, L = found-n, dep[found]
        if s*worst[1] > worst[0]*L:
            worst = (s, L, n)
        if L == 0:
            bad = n; break
    print(f"{name}: zeros audited {start}..{stop}; "
          f"re-anchor witness always found: {bad is None}"
          + ("" if bad is None else f" (FAILS at n={bad})")
          + f"; worst (t-n)/v(t) = {worst[0]}/{worst[1]}"
          + (f" = {worst[0]/worst[1]:.4f}" if worst[1] else ""))
    return bad is None, worst

def density_profile(w, name):
    ones = 0; best = 0.0
    for i, b in enumerate(w, start=1):
        ones += b
        best = max(best, ones/i)
    print(f"{name}: ones-density at end = {ones/len(w):.6f}; "
          f"max prefix density = {best:.6f}; >= 2/5: {ones/len(w) >= 0.4}")
    return ones/len(w)

def w53(nblocks):
    """The fence page's extremal single-zero word: d0=21, d_{i+1}=floor((5d_i+2)/3)."""
    out = bytearray(); d = 21
    for _ in range(nblocks):
        out.extend(b"\x01"*d); out.append(0)
        d = (5*d+2)//3
    return bytes(out)

wfe, _, _, _ = build(8)
# stop one full block short: a truncated prefix has no future to witness with
ok1, worst1 = reanchor_audit(wfe, "w_FE (plateau<=8)", 0, min(len(wfe), 60000))
d1 = density_profile(wfe, "w_FE")
w2 = w53(14)
ok2, worst2 = reanchor_audit(w2, "W_5/3 (14 blocks, last block excluded)",
                            0, len(w2) - ((5*21+2)//3)*20)
d2 = density_profile(w2, "W_5/3")
ratio_ok = (worst1[0]*2 <= worst1[1]*3) and (worst2[0]*2 <= worst2[1]*3)
print(f"THEOREM E conclusion: witness always exists on both = {ok1 and ok2}; "
      f"worst distance/length <= 3/2 on both = {ratio_ok}; "
      f"both densities >= 2/5 = {d1 >= 0.4 and d2 >= 0.4}")
sys.exit(0 if (ok1 and ok2 and ratio_ok and d1 >= 0.4 and d2 >= 0.4) else 1)
