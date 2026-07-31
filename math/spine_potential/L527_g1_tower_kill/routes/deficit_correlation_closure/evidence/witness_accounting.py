#!/usr/bin/env python3
"""(b) THE COMPETITION QUANTIFIED -- accounting on the named least witnesses
plus the per-anchor clearance-tail measurement, to DERIVE the cost law and
compare with the measured 1.5-1.6 bits/V.

Decomposition under test: a k=2 witness at threshold V demands the FIRST
F pd anchors of the orbit all carry Q > V, where F = index of the 2nd
post-tape pd anchor; under an independence model,
   P(witness) ~ P(Q > V | pd anchor)^F  =>  bits(least seed) ~ F * theta * V
with theta = the measured per-anchor tail exponent of Q at pd anchors."""

from orbitlib import analyze
from math import log2

NAMED = [  # (seed, V) from whole_history_weld_escape sections 3-4
    (795, 1), (889, 2), (889, 3), (1915, 5), (33019, 7),
    (655961, 10), (7429887, 12),
    (1853211, 1), (480481, 2), (1508911, 3), (907611, 5), (665067, 7),
    (61081, 12), (378043, 15), (378043, 20),
]

print("== Leg 1: named witnesses -- full pd/Q/compliance accounting ==")
print(f"{'seed':>9} {'V':>3} {'bits':>5} {'cp':>3} {'pre':>4} {'post':>5} "
      f"{'F=pre+2':>8} {'pd anchors (r,d,Q) of compliant prefix':<48}")
for seed, V in NAMED:
    st = analyze(seed, V=V)
    cp = st["compliant_prefix"]
    pre, post = st["pre_tape_in_prefix"], st["post_tape_in_prefix"]
    desc = " ".join(f"({A['r']},{A['d']},{A['Q']})"
                    for A in st["pd_list"][:min(cp, 8)])
    print(f"{seed:>9} {V:>3} {st['bits']:>5} {cp:>3} {pre:>4} {post:>5} "
          f"{pre + 2 if post >= 2 else '-':>8} {desc:<48}")

print("\n== Leg 2: per-anchor clearance tail at pd anchors (census) ==")
# distribution of Q at pd anchors over odd seeds in [3, 2^17)
from collections import Counter
tail = Counter()
tot = 0
for n in range(3, 1 << 17, 2):
    st = analyze(n)
    for A in st["pd_list"]:
        tot += 1
        tail[A["Q"]] += 1
qs = sorted(tail)
cum = 0
print(f"{'V':>3} {'P(Q>V)':>10} {'-log2 P':>9} {'theta=-log2P/V':>15}")
surv = {}
for V in (1, 2, 3, 5, 7, 10, 12, 15, 20, 25, 30):
    c = sum(v for q, v in tail.items() if q > V)
    p = c / tot
    surv[V] = p
    print(f"{V:>3} {p:>10.6f} {-log2(p):>9.3f} {(-log2(p)/V):>15.3f}")
print(f"total pd anchors in census: {tot}")

print("\n== Leg 3: derived vs measured cost law ==")
print("model: bits(least k=2 seed at V) ~ -log2[ P(Q>V)^F ] with F = pre+2")
meas = {1: 9.6, 2: 9.8, 3: 9.8, 5: 10.9, 7: 15.0, 10: 19.3, 12: 22.8}
for seed, V in [(795, 1), (889, 2), (889, 3), (1915, 5), (33019, 7),
                (655961, 10), (7429887, 12)]:
    st = analyze(seed, V=V)
    F = st["pre_tape_in_prefix"] + 2
    pred = -log2(surv[V]) * F
    print(f"V={V:>2}  F={F}  predicted bits={pred:6.1f}   measured bits="
          f"{meas[V]:5.1f}")
