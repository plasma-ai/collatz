---
name: theory/g2_divergence/L1014_seed_certificate_characterization
title: Unrestricted seed certificates characterize positive nonintegrality
desc: |
  L1014: arbitrarily strong dyadic linear certificates with no positive
  integer root exist exactly for two-adic seeds outside the positive
  integers. This is a coordinate equivalence, not a certificate supplier.
tags: []
sources: []
id: L1014
statement: |
  For nu in Z_2 let Lambda_M={(A,B) in Z^2: A nu+B in 2^M Z_2}.
  Then Lambda_M=Z(1,-R_M)+Z(0,2^M), where R_M is the least
  nonnegative residue of nu modulo 2^M, and det(Lambda_M)=2^M.
  The following are equivalent: nu is not a positive ordinary integer;
  and there exist M_j tending to infinity and nonzero integral pairs
  (A_j,B_j) in Lambda_(M_j) with
  M_j-log_2(|A_j|+|B_j|) tending to infinity and
  A_j k+B_j!=0 for every positive integer k.
  For a fixed positive integer nu=n, any nonzero An+B with
  (A,B) in Lambda_M instead satisfies 2^M<=n(|A|+|B|).
  The equivalence imposes no bound on coefficient lifts in a polynomial
  construction and provides no estimate from parity-depth hypotheses.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:23:56Z
updated: 2026-10-24T21:31:52Z
---

# Unrestricted seed certificates characterize positive nonintegrality

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1014_seed_certificate_characterization/_proof|_proof]]: L1014: arbitrarily strong dyadic linear certificates with no positive
integer root exist exactly for two-adic seeds outside the positive
integers. This is a coordinate equivalence, not a certificate supplier.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The statement and its
proof have no independent examination or Lean warrant. The finite checks
calibrate the stated identities and examples; they do not certify an
asymptotic claim or settle L528.

Here nonintegrality means exclusion from the positive integers, so the
nonpositive integers are also in the affirmative class. Rational seeds
have odd denominator because they lie in Z_2.

Applied wordwise to every positional DIV*/H2 tape, the unrestricted
certificate assertion is equivalent to L528. A smaller explicit family
of forms may still be a useful construction: containment in this lattice
is not an obstruction to proving a structural height bound.

## Roadmap

The equivalence is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|whole-target supplier]]
must construct certificates from the orbit hypotheses without assuming
the seed exclusion it aims to prove.

**How to verify.** Read the [proof](_proof.md) and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/_index|shared exact evidence with its declared finite ranges]].
