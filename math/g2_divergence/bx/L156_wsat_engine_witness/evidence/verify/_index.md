---
name: g2_divergence/bx/L156_wsat_engine_witness/evidence/verify
desc: |
  Second-route check for L156 from the fresh-context adversarial
  round: a periodic-root completeness sweep over all admissible
  labels <= 2e5 both gauges (the walled unfenced door's witness
  lists are complete in range), the general-quantifier region the
  primary skips (five (C1, S0) pairs including the tight boundary,
  at five non-canonical non-periodic roots per gauge), independent
  lap-map recomposition, and a depth-17 injectivity probe. Exit 0 =
  all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/bx/L156_wsat_engine_witness/evidence/verify

[[g2_divergence/bx/L156_wsat_engine_witness/evidence/_index|..]]

[[g2_divergence/bx/L156_wsat_engine_witness/evidence/verify/main.py|main.py]]:
attacks the quantifier regions the evidence skips with an own tree
builder and cycle detection: a completeness sweep proving the
admissible periodic roots within labels <= 2e5 are exactly
{10, 34, 68, 82, 136} at eps = -1 and {2} at eps = +1, a general
(C1, S0) sweep including the tight boundary S0 = 2C1, non-integer
C1, and non-canonical roots in both gauges, and the affine lap maps
recomposed edge-by-edge from the surgery rather than the
slope-product shortcut, with a depth-17 injectivity probe at the
canonical roots.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the bx-engines band during L156's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim; no imports from the primary evidence.

**What it closes.** The primary evidence exercises the canonical
instances and the walled door's refuters; this route (a) proves the
refuter list COMPLETE in range rather than merely present — any
missed periodic root would have surfaced in the sweep — and (b)
exercises the statement's general quantifiers (all C1 >= 1, all
S0 >= 2C1, all fenced roots) at the tight boundary and at
non-integer C1, where the primary tests only the named instances.

**Runtime.** <1 s; no quick/full split (the `--quick` flag is
accepted and ignored).
