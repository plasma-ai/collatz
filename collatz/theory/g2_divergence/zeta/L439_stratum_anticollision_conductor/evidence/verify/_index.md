---
name: theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/verify
desc: |
  Second-route check for L439 from the fresh-context adversarial
  round: an independent hash route to the conductor (bucket
  counting, linear not quadratic) pushed to A <= 18 -- six levels
  past the filed depth -- confirming C injective mod 2^(A-1) in
  every stratum and colliding mod 2^(A-2) in every nondegenerate
  stratum, plus exhaustive pairwise equality at A = 13 middle
  strata (~5.9M pairs, v2 equal to the first-differ index
  everywhere). Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T04:50:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/verify

[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/_index|..]]

[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier of the
zeta/gf tail band during this claim's adversarial verification
round, delivered as a complete self-contained script and committed
here verbatim (the verifier-worktree path shim dropped where
present, the only edit; no flags parsed -- `--quick` is accepted
and ignored).

**What it adds.** a genuinely different computational route (hashing instead of
pairwise v2) at 64x the filed depth, plus a pairwise-exact battery
at a depth the primary never reaches.

**Runtime.** ~5 s.
