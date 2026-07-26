---
name: g0_cycles/L167_marf_no_decrease_certificate/evidence
desc: |
  Machine evidence for L167: the integer-power enclosure, the
  covariance lemmas, family increment vectors re-derived from live
  orbit members on the full grid, exact Farkas cancellation in
  Q[L3] at all 32 template cells (incl. the K = 1 compound and the
  twin mirrors), the congruence-only subclass death, mod-2^m strong
  connectivity, the scale-tuned-form exclusion, and mutation
  falsifiability. Exact arithmetic, no floats; ~0.1 s.
tags: []
sources: []
created: 2026-07-23T17:30:00Z
updated: 2026-07-25T00:56:51Z
---

# g0_cycles/L167_marf_no_decrease_certificate/evidence

[[g0_cycles/L167_marf_no_decrease_certificate/_index|..]]

[[g0_cycles/L167_marf_no_decrease_certificate/evidence/main.py|main.py]]:
Re-derives all 32 kill certificates from live orbit members and verifies the
exact Farkas cancellation; also certifies the supporting identities consumed by
the prose-level layers. Exit 0 = green; --full widens the member sweep to starts
beyond 2^200.

***

The evidence re-derives rather than replays: family vectors come
from fresh windows computed at run time, the certificates are the
proof's stated weight combinations, and every sign decision routes
through the integer-power enclosure. util/ holds the claim-local
symbolic arithmetic (polynomials in log2 3 over exact fractions)
and the family constructors; there is no committed output -- the
run IS the artifact, deterministic and ~0.1 s.
