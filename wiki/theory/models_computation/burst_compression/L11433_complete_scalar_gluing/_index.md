---
name: theory/models_computation/burst_compression/L11433_complete_scalar_gluing
title: Gluing complete integral scalar lifts
desc: Complete Bezout identities construct integral polynomial preimages of a scalar gcd and retain
  every coefficient cost.
tags: []
sources: []
id: L11433
statement: 'Let A(Y) be an integral n by m polynomial matrix, m>n, and q=8/s with s=9 or 25. For
  each selected n-column pivot, suppose a common polynomial factor of its determinant and all
  one-column replacement minors has integral quotients of degree at most L_i and does not vanish
  at q. Write d_i=s^L_i det(A_Bi)(q)/f_i(q), and assume these integers are not all zero. If g=gcd_i(d_i)>0
  and L=max_i L_i, then g(ker A(q) intersect Z^m) is contained in {s^L R(q): R in Z[Y]^m, AR=0,
  deg R<=L}. In particular g=1 gives equality with the integral kernel, and odd g preserves every
  specified odd coordinate.'
status: proved
tier: 0
lean: Collatz.L11433.claim
depends_on: []
created: '2026-10-29T11:17:03Z'
updated: 2026-11-24T18:27:42Z
---

# Gluing complete integral scalar lifts

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11433_complete_scalar_gluing/_proof|_proof]]: The complete argument, its exact finite inputs where needed, and its scope.

***

Let A(Y) be an integral n by m polynomial matrix, m>n, and q=8/s with s=9 or 25. For each selected n-column pivot, suppose a common polynomial factor of its determinant and all one-column replacement minors has integral quotients of degree at most L_i and does not vanish at q. Write d_i=s^L_i det(A_Bi)(q)/f_i(q), and assume these integers are not all zero. If g=gcd_i(d_i)>0 and L=max_i L_i, then g(ker A(q) intersect Z^m) is contained in {s^L R(q): R in Z[Y]^m, AR=0, deg R<=L}. In particular g=1 gives equality with the integral kernel, and odd g preserves every specified odd coordinate.

**Current verification record.** Author-recorded, tier 0. The [[theory/models_computation/burst_compression/L11433_complete_scalar_gluing/_proof|proof]] and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/evidence/_index|exact finite evidence]] retain the stated costs and scope. The declaration named in the `lean:` field, `Collatz.L11433.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, so the card stays author-recorded (tier 0).

## Roadmap

The algebraic inclusion is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/remaining_gap|The cofinal supplier]] still needs the actual scalar gcd and the selected odd minimum priced together.
