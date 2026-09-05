---
name: theory/g2_divergence/bx/L156_wsat_engine_witness/evidence/verify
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
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/bx/L156_wsat_engine_witness/evidence/verify

[[theory/g2_divergence/bx/L156_wsat_engine_witness/evidence/_index|..]]

[[theory/g2_divergence/bx/L156_wsat_engine_witness/evidence/verify/main.py|main.py]]: ...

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
