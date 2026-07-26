---
name: g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/verify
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
updated: 2026-07-24T04:40:22Z
---

# g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/verify

[[g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/_index|..]]

[[g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/verify/main.py|main.py]]:
a genuinely different computational route to the conductor: bucket
counting (linear in 2^A, no pairwise loop, no v2 calls) for every
A in [2, 18] -- six levels past the filed depth -- confirming C
collision-free mod 2^(A-1) within every stratum and colliding mod
2^(A-2) in every stratum with 1 <= k <= A - 1. A second leg checks
pairwise v2 equality to the first-differ index over the middle
strata k in {5, 6, 7, 8} at A = 13, one beyond the filed sweep.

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
