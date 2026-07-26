---
name: g2_divergence/b1/L105_odd_step_size_law/evidence/verify
desc: |
  Second-route check for L105 from the fresh-context adversarial
  round: the repaired integer-W Cap-2 face hunted in a 9x extended
  box (22,766 chains, zero integer-W violations, 285 real-W
  violations persisting as control), the filed 2478/85/0 record
  reproduced by an independent enumerator, the boundary W* derived
  from the equality case rather than copied, all 85 real-W failure
  windows verified integer-free, and the analytic core stressed at
  extremes. Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/b1/L105_odd_step_size_law/evidence/verify

[[g2_divergence/b1/L105_odd_step_size_law/evidence/_index|..]]

[[g2_divergence/b1/L105_odd_step_size_law/evidence/verify/main.py|main.py]]: Extends
the integer-W kill-shot hunt to roots <= 100, r <= 5 (~9x the filed
box): every distinct-value chain, every integer floor W -- zero
violations of the repaired Cap-2 face, while the 85 real-W control
violations persist. Its own enumerator reproduces the filed
record of 2478/85/0, re-derives the boundary W* = 35937/3367 from
the equality case rather than copying it, verifies chain-by-chain
that every real-W failure window contains no integer, and stresses
the analytic core in exact Fractions at extremes (up to r = 1000).

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the b1 ladder-tail band during L105's adversarial verification
round — the declared Cap-2 repair got the hardest scrutiny — and was
delivered as a complete self-contained script, committed here
verbatim.

**What it closes.** The filed sweep certifies the repaired face
inside its declared box; this route extends the kill-shot hunt ~9x
in volume (any integer-W violation refutes L105 as filed; none
exists in the extended box while the real-W control violations
persist), and upgrades the "invisible to integer enumeration" claim
from asserted to proved chain-by-chain: every one of the 85
violating chains has an integer-free failure window.

**Runtime.** ~9 s; no quick/full split (the `--quick` flag is
accepted and ignored).
