---
name: g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify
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
updated: 2026-07-24T04:55:40Z
---

# g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify

[[g2_divergence/div/L335_circle_pinning_run_count_law/evidence/_index|..]]

[[g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/main.py|main.py]]:
Independent itinerary census reusing none of the primary's arc
logic: C_j is subdivided at all computed cut points, every arc's
left endpoint AND midpoint is iterated in exact rationals, and the
distinct-word count is checked against p_j(m) <= m + 1 for
j = 2..12. A brute-force dwell census beats the law on blocks the
primary never scans (j = 13, 14), the orbit form is re-verified on
a fresh big seed, and boundary probes cover the gamma dwell, the
excluded even point x = 2^j, letter flips around gamma, and the
j = 2 exception p_2(m) = 3.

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
