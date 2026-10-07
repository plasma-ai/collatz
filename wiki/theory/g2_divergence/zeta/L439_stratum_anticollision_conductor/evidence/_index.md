---
name: theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence
desc: |
  Machine evidence for L439: exhaustive within-stratum pairwise
  verification of the valuation-agreement equality, the A - 2
  bound and its attainment, both conductor moduli, the
  cross-stratum failure witness, and a corrupted-C probe.
tags: []
sources: []
created: 2026-07-23T22:51:00Z
updated: 2026-10-07T22:47:23Z
---

# theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence

[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/_index|..]]

[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/evidence/verify/_index|verify/]]: Second-route check for L439 from the fresh-context adversarial
review: an independent hash route to the conductor (bucket
counting, linear not quadratic) pushed to A <= 18 -- six levels
past the filed depth -- confirming C injective mod 2^(A-1) in
every stratum and colliding mod 2^(A-2) in every nondegenerate
stratum, plus exhaustive pairwise equality at A = 13 middle
strata k in {5, 6, 7, 8} (4,598,022 pairs, v2 equal to the
first-differ index everywhere). Exit 0 = all attacks survived.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
~0.1 s `--quick` at A <= 9, ~0.4 s full at A <= 12): the
within-stratum sweep checks the equality against the XOR first-diff
index and the A - 2 bound on every same-stratum pair, verifies both
the constructive attainment pair and the sweep maximum per stratum,
witnesses the conductor at both moduli, re-computes the A = 2
cross-stratum failure, and runs a corrupted-C falsifiability probe.
