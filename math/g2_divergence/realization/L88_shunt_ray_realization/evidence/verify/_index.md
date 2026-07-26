---
name: g2_divergence/realization/L88_shunt_ray_realization/evidence/verify
desc: |
  Second-route check for L88, preserved from the fresh-context
  adversarial verification round: a fully independent census to 2^45
  with the closed-form n(x) cross-checked at every event both signs,
  independent reproduction of the 399/418 pins at 2^40, count-bound
  stress, an exhaustive class-0 gap sweep to 2^30 (all sub-3 gaps
  exactly the x1/x2 dyadic multiples of the forced collisions), and
  max n(x)/x by a different traversal. Exit 0 = all attacks
  survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/realization/L88_shunt_ray_realization/evidence/verify

[[g2_divergence/realization/L88_shunt_ray_realization/evidence/_index|..]]

[[g2_divergence/realization/L88_shunt_ray_realization/evidence/verify/main.py|main.py]]:
four-leg attack independent of the primary's methods: n(x) computed
by explicit closed-form summation and cross-checked at every event
against an independently generated, deduplicated census to 2^45
(beyond the primary's 2^40), both signs, reproducing the 399/418
full-mode pins; exact rational count bounds stressed at every event
with the consecutive-ratio bridge to all real x; an exhaustive
class-0 gap sweep to 2^30 proving every sub-3 gap is a predicted
forced collision; and max n(x)/x recomputed by a different traversal.
Exit 0 iff the attack fails to kill.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the realization band during L88's adversarial verification round
and delivered as a self-contained script. One committer repair,
declared: the secured copy's leg [C] enumerated only the base forced
collisions as predicted sub-3 gaps; the filed version predicts their
x1 and x2 dyadic multiples (the gap scales with the multiple, so
exactly those stay below 3), matching the campaign verdict's own
recorded figures (25 pairs at eps = +1, 26 at eps = -1). Re-run
green after the repair; everything else is verbatim.

**What it closes.** The campaign found the primary evidence's census
integrity has full teeth only in full mode (a halved census passes
every quick-mode check); this route is an independent census
generator to 2^45 that reproduces the 399/418 pins and closes the
gap as a second route. The class-0 gap-structure leg proves the
sub-3 census gaps are exactly the dyadic family of forced
collisions — no anomalous near-collisions exist in range.

**Runtime.** ~13 s (the 2^45 census dominates); no quick/full split
(the `--quick` flag is accepted and ignored).
