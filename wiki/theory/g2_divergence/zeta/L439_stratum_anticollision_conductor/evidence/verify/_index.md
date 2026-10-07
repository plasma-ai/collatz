---
name: theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/verify
desc: |
  Second-route check for L439 from the fresh-context adversarial
  review: an independent hash route to the conductor (bucket
  counting, linear not quadratic) pushed to A <= 18 -- six levels
  past the filed depth -- confirming C injective mod 2^(A-1) in
  every stratum and colliding mod 2^(A-2) in every nondegenerate
  stratum, plus exhaustive pairwise equality at A = 13 middle
  strata k in {5, 6, 7, 8} (4,598,022 pairs, v2 equal to the
  first-differ index everywhere). Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:50:00Z
updated: 2026-10-07T22:41:35Z
---

# theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/verify

[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/_index|..]]

[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` is the harness of a fresh-context
adversarial review of this claim, a complete self-contained script
filed here verbatim (a machine-local path shim removed, the only
edit; no flags parsed -- `--quick` is accepted and ignored).

**What it adds.** A genuinely different computational route (hashing instead of
pairwise v2) to A <= 18, six levels and 64x the word count past the filed depth
A <= 12, plus a pairwise-exact battery at A = 13 (4,598,022 same-stratum pairs
over the middle strata k in {5, 6, 7, 8}), a depth the primary never reaches.

**Runtime.** ~5 s.
