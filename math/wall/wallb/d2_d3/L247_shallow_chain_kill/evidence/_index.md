---
name: wall/wallb/d2_d3/L247_shallow_chain_kill/evidence
desc: |
  Fresh machine leg for the shallow-chain kill: backward-step
  arithmetic (legality, unit classes, ord_9(2) = 6), dichotomy
  invariance, the 27 < 32 no-3-deep recursion, the X4 trick, and
  the kill exhibits rebuilt fresh (start bitlens match the
  committed envelope; r = 12/16 starts reproduce the committed
  sha256 digests; live no-3-deep assertion; osc/r ceilings).
  Quick ~0.1 s (r <= 5); full ~0.8 s (r <= 16 + digests + the
  m = 4 +9/2 datum). Exit 0 = green.
created: 2026-07-24T02:37:50Z
updated: 2026-07-24T02:37:50Z
---

# wall/wallb/d2_d3/L247_shallow_chain_kill/evidence

[[wall/wallb/d2_d3/L247_shallow_chain_kill/_index|..]]

[[wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/main.py|main.py]]: ...

***

The single `main.py` vendors the trimmed backward constructor
(doubling / odd backstep, stage invariant, X4 escalation, z-ladder)
as a fresh re-derivation per the evidence self-containment ruling.
Every chain stands on its FORWARD hop-by-hop verification; the
constructor is only the search procedure. The no-3-consecutive-deep
lemma is asserted live inside every stage, so a margin-event
violation (fence F-a) cannot pass silently.
