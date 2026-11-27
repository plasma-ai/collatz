---
name: theory/g2_divergence/L4869_negative_lag_original_reset/evidence
title: "L4869 — exact evidence and its scope"
desc: "Deterministic finite domains, exact controls and limits of the mathematical checks."
tags: []
sources: []
created: 2026-10-27T19:15:00Z
updated: 2026-10-27T19:17:30Z
---

# L4869 — exact evidence and its scope

[[theory/g2_divergence/L4869_negative_lag_original_reset/_index|..]]

[[theory/g2_divergence/L4869_negative_lag_original_reset/evidence/main.py|main.py]]: ...

***

The entry point reconstructs each original by CRT from r in {2,3,10}
and q in {2,3,4,5,8,16,32,64,128,256,512,1000}. All 36 originals
are replayed through the entire initial guard, long output odd run and
clearing word. Checks include both original clocks, the exact final lag
and signed difference, the original-price inequality and the displayed
forward floor when claimed. The largest constructed original has 5008 bits.
The q=4,8, r=10 examples are actual mergers with the whole displayed
input floor retained.

The missing-zero family is replayed at q=3,5,7,15,31,63, including the
full original input and half-source words. Six exact clearing values
(q,ell,M) are checked, and the 3x-1 cycle and its zero inverse numerator
are explicit controls. The universal price and counterfamily are proved
algebraically; these finite instances do not supply occurrence on any
hypothetical divergent H2 original.

The driver uses Python integers and fractions, explicit failure conditions
and tools.Checker. It has no external data, writes no result files and
normally runs in a few seconds. Quick mode has the same domain. The card's
command runs from the repository root, including under python -O.
