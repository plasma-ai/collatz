---
name: g2_divergence/kl/L102_kl_profile_transport/evidence/verify
desc: |
  Second-route check for L102 from the fresh-context adversarial
  round: end-to-end transported floors on both tracks at
  m in {3, 5, 8} with empirical per-root (theta, c) from genuine
  predecessor trees, checked at ~4000 x-points per combination in
  exact rational arithmetic (closing the primary's
  near-tautological transport check), the c <= 1 gap-range
  necessity by counterexample, Corollary-3 brackets recomputed, and
  Part 1 verified by forward-scan BFS. Exit 0 = all attacks
  survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/kl/L102_kl_profile_transport/evidence/verify

[[g2_divergence/kl/L102_kl_profile_transport/evidence/_index|..]]

[[g2_divergence/kl/L102_kl_profile_transport/evidence/verify/main.py|main.py]]:
four-attack independent implementation: tests the lemma end to end on
both tracks at m in {3, 5, 8} with genuine charter-map predecessor
sets and empirical per-root (theta, c) floors, the transported floor
checked at every integer x in range by exact rational 64th-power
comparison; constructs a c > 1 counterexample documenting the (0,1]
pin as load-bearing; recomputes the Corollary-3 brackets by an
opposite-arrangement Fraction scheme with a tightness probe; and
verifies Part 1 by BFS inside the witness C-presentation at m = 3.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the KL-interlock band during L102's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim.

**What it closes.** The primary evidence's transport instance check
is near-tautological: the pushforward inequality it verifies follows
from phi's growth bound (already checked separately) for ANY set P,
so the lemma's constants and gap range went untested there. This
route tests the full lemma end to end — real predecessor sets, both
tracks, three m-values, boundary roots included, at the Corollary-3
exponent 27/64 — and documents the (0,1] pin on c as load-bearing
(a c > 1 instance genuinely breaks the gap-range absorption).

**Runtime.** ~2 s on this box (the 18 exact-arithmetic sweeps
dominate); no quick/full split (the `--quick` flag is accepted and
ignored).
