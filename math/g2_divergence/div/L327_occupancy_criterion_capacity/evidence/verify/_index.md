---
name: g2_divergence/div/L327_occupancy_criterion_capacity/evidence/verify
desc: |
  Second-route check for L327 from the fresh-context adversarial
  round: capacity +/-2 constants by CLOSED FORM for all j <= 2000 at
  every alignment, the localization density floor by closed form for
  q <= 500 and j in [5, 60] (both far beyond the primary's
  enumerated ranges), and an in-vivo sweep of 19,999 full orbits
  verifying capacity, the +2 strengthening, and the mod-3 lemma.
  Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:30:00Z
updated: 2026-07-24T04:28:55Z
---

# g2_divergence/div/L327_occupancy_criterion_capacity/evidence/verify

[[g2_divergence/div/L327_occupancy_criterion_capacity/evidence/_index|..]]

[[g2_divergence/div/L327_occupancy_criterion_capacity/evidence/verify/main.py|main.py]]: Replaces
enumeration with closed-form floor arithmetic: the capacity +/-2
constant verified for all j <= 2000 at every alignment, and the
localization density floor for every q <= 500, every r, and every
j in [5, 60] -- the primary enumerates j <= 20, q <= 24. An in-vivo
sweep of every block of every odd-seed orbit below 40000 checks
capacity, the away-from-first-block +2 strengthening, and the mod-3
lemma.

***

**Provenance.** `main.py` was written by the fresh-context verifier of the div
rows band during L327's adversarial verification round, delivered
as a complete self-contained script and committed here verbatim
(the verifier-worktree path shim dropped, the only edit; no flags
parsed -- `--quick` is accepted and ignored).

**What it adds.** legs A/B replace enumeration with floor arithmetic, reaching
j <= 2000 and q <= 500 where the primary enumerates j <= 20 and
q <= 24; leg C is the first broad in-vivo exercise of the capacity
bound (every block of every swept orbit, incl. the
away-from-first-block +2 form).

**Runtime.** ~3-40 s depending on load; no quick/full split.
