---
name: theory/g2_divergence/L4908_chronological_source_correction
title: A bounded source correction has exact bounded primitive quality
desc: An integral source correction repairs the pulse price but returns an explicit bounded original-completion quotient.
tags: []
sources: []
id: L4908
statement: |
  Under the actual arrival hypotheses and column order of L4907, put
  P=3^O, z0=n+1 and P*z0+E=2^t(14*3^ell-1). The vector
  gamma_u=(0,-10,0,-1,0,11,0), of coefficient l1 norm 22, has successive
  row evaluations 0,0,0,1. Its complete content is 80 and its primitive
  pair is (3^(O-ell),(E+2^t)/3^ell), with evaluation 7*2^(t+1).
  Its exact quality is Q=2^(t+1)*3^ell/(P+E+2^t)<=z0/7.
  If one divergent source has finite completion kappa and cofinally many
  such arrivals, these qualities tend to kappa/[7(1+kappa-z0)].
  The image of the two independent zero-row constraints in coordinates
  (target,A/[2*3^(O-ell)]) is precisely {(j,c) in Z^2:c=j mod 3}.
status: proved
tier: 0
depends_on: [L4907]
created: 2026-10-27T09:50:00Z
updated: 2026-10-27T10:03:01Z
---

# A bounded source correction has exact bounded primitive quality

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4908_chronological_source_correction/_proof|_proof]]: An integral source correction repairs the pulse price but returns an explicit bounded original-completion quotient.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination, grade or Lean warrant is asserted. The [complete proof](_proof.md)
establishes exactly the statement above.

The finite-completion limit is conditional; bounded quality follows already from the exact source formula. Multiplying this vector by eight keeps the same primitive image.

**How to verify.** Read the [proof](_proof.md) and the
[[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/dictionary|complete original-source dictionary]]. The
[[research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence/_index|shared exact finite evidence]] checks the stated
finite domains and arithmetic witnesses. Its computations do not establish
the infinite conclusions in place of their written proofs.

## Roadmap

The displayed result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/proper_source_descent|whole-target sketch]] keeps its original-source
coverage and full-depth exit obligations open.
