---
name: theory/g1_tower/L3341_bounded_noise_content_barrier
desc: |
  A recursively constructed binary depth perturbation has formal H1 and only quadratic multiplier-prime content in the original mixed-grid family at every order.
tags: []
sources: []
id: L3341
statement: |
  For each a in {3,5} there is an explicitly recursive binary sequence
  epsilon_j, with epsilon_0=0, such that the unit-gap reset tape
  d_j=1+ceil(j/3)+epsilon_j has recurrent present-dominated times and
  depths tending to infinity along them. Its binary sequence is not
  eventually periodic. For either eta in {1,-1}, define w_0=X-eta,
  w_j(q,X)=q^d_j w_(j-1)(q,X)-eta 2^j for j>=1, and
  Z_n(q,X)=det(w_(i+3j)(q,X))_(0<=i,j<n).
  For every n>=3, v_a(Z_n(a/2,0))=floor(2n(n-1)/3).
  Consequently the a-adic valuation of the full coefficient gcd of
  Z_n(a/2,X), after clearing powers of two, is at most this quadratic
  quantity. The same upper bound holds after X=-a M.
  Present domination uses the formal shortcut depth score
  3 depth(t)-2t. At a=5 the state chart is y=3x+eta, and the
  integer-state filter y=eta modulo 3 remains required.
  [formal reset tapes; no integer realizer, all-prime content bound,
  or bound for other determinant families is asserted]
status: proved
tier: 0
depends_on: []
created: 2026-10-26T15:41:08Z
updated: 2026-10-26T15:41:13Z
---

# theory/g1_tower/L3341_bounded_noise_content_barrier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3341_bounded_noise_content_barrier/_proof|_proof]]: Two binary cofactor choices keep the first-level minor nonzero at every order, giving an exact quadratic specialized constant coefficient.

[[theory/g1_tower/L3341_bounded_noise_content_barrier/evidence/_index|evidence/]]: Exact cofactor induction checks and direct rational constant determinants for bounded binary noise, with multiplier and sign controls.

***

**Standing.** Author-recorded proof. A cofactor induction constructs
one infinite tape for each multiplier; finite tests do not provide the
all-order quantifier. The [proof](_proof.md) reduces the lowest formal
q-coefficient to an explicitly nonsingular binary minor, then specializes
at q=a/2 with that coefficient still a unit at a.

The [evidence](evidence/_index.md) checks both induction identities,
prefix consistency, direct rational determinants, and both offset signs.

This refutes a uniform extension of the cubic multiplier-prime dividend
in [[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|the exact-ramp mixed-grid supplier]]
to every bounded binary perturbation satisfying formal H1. It supplies an
upper bound on one prime of the complete coefficient gcd, rather than
mistaking a formal divisor for that complete gcd. The other odd primes,
different orbit-selected polynomials, and one positive integer realizer
remain outside the conclusion.

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|whole-target sketch retains the required primitive-size supplier]]
with these qualifications. This theorem does not decide L1467, whose
determinants are different, or exclude L527's integer-orbit supplier.

## Roadmap

The stated obstruction is closed at author standing. An all-prime estimate
or a different selected family would be a separate mathematical input.
