---
name: research/g1_tower/theorem_nd_l380/doors/twin_dd3_corner
desc: |
  The twin per-pair naked rate beyond Dd <= 2: the surviving corner
  8 (E_0 + N_2) <= 3 Dd, priced at the 65 - 41 log2 3 certificate
  slack and realized at Dd = 3 by the recorded witness
  x_0 = 25104713858611985 (walked in the claim's evidence), so the
  per-pair rate fails there — a true wall at Dd = 3; a per-pair rate
  holds, if anywhere, only on a part of the corner that excludes it.
tags: []
sources: []
status: open
created: 2026-07-23T22:10:00Z
updated: 2026-10-07T22:30:02Z
---

# research/g1_tower/theorem_nd_l380/doors/twin_dd3_corner

[[research/g1_tower/theorem_nd_l380/doors/_index|..]]

***

**The corner.** On the twin lane the naked rate 41 A_2 > 17 O is
proved per-pair only for Dd <= 2: a violating pair requires
8 (E_0 + N_2) <= 3 Dd, so the first open case is Dd = 3 with
E_0 + N_2 = 1. The twin eps ledger has eps_- < 0 — the corner needs
no premium supply — and the ND-style assembly leaves only the
sliver (24/17)(65 - 41 L3) A_2 < 9 Dd + 3 - 24 k - |SUM eps_-|
(k = E_0 + N_2), whose width is the C1 certificate slack
65 - 41 L3 ~ 0.0165. The recorded witness x_0 = 25104713858611985
(with class siblings x_0 + 2^57 and x_0 + 3 2^57, walked end to end
in the claim's `evidence/main.py`) realizes a Dd = 3 twin violation of the naked
rate exactly at the corner's first open case (E_0 + N_2 = 1,
Dd = 3), so the Dd <= 2 scope is sharp: the corner is a genuine
region of the twin lane, not an artifact of the proof path.

**Why it is a true wall.** At Dd = 3 the witness settles it: the
per-pair rate is false there. The twin constants are
certificate-sharp: any sign-blind (lane-symmetric) closure of the
corner would sharpen past the 17-cycle's margin (_proof.md sec 7),
proving a rate the 17-cycle violates. Any successful
attack must consume the sign of the +1 — the exact asymmetry that
kills the plus corner (_proof.md sec 6) and funds nothing on the
twin side.

**What an attack needs.** No per-pair resource can close the whole
corner, since the witness is a Dd = 3, k = 1 twin pair that violates
the rate. What stays open is whether the per-pair rate holds on some
part of the corner that excludes the witness configuration (for
instance Dd >= 4, or Dd = 3 with a further side condition); there a
twin-specific replacement for LEMMA ND-B would need some resource
other than eps positivity that such a pair must spend. Candidates
already identified: the quantized dwell obligation (the s1-door genre
on [[theory/g1_tower/L377_u1_residual_collapse/_index|L377]],
transported to the twin), or per-pair depth-tax rigidity. Chain forms
already cover the corner cumulatively. This framing replaced, on
2026-10-07, one that asked for a resource every Dd >= 3, small-k twin
pair must spend, which the witness already refutes at Dd = 3.
