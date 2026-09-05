---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify
desc: |
  Second-route check for L335 from the fresh-context adversarial
  round: an independent itinerary census by arc-endpoint + midpoint
  sampling in exact rationals (no reuse of the primary's arc
  logic) at j = 2..12, the law brute-forced on blocks outside the
  primary's scan (j = 13, 14) with hover linearization, the orbit
  form on a fresh 18-digit seed, and boundary probes (gamma dwell 1
  at every even j <= 18, in-block letter dichotomy, integer step
  equality). Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T05:10:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/_index|..]]

[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier of the div
rows band during this claim's adversarial verification round,
delivered as a complete self-contained script and committed here
verbatim (the verifier-worktree path shim dropped where present,
the only edit; no flags parsed -- `--quick` is accepted and
ignored).

**What it adds.** a census route sharing no arc logic with the primary, the law
exercised on blocks the primary never scans, and the in-block
dichotomy fence confirmed load-bearing (the verifier's own
unconditional misreading produced false witnesses that vanish
under the claim's correct scoping -- recorded in the Standing).

**Runtime.** ~0.5 s.
