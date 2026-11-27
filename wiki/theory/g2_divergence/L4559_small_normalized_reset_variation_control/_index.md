---
name: theory/g2_divergence/L4559_small_normalized_reset_variation_control
title: "Small normalized reset variation does not transfer formal H2"
desc: "An explicit formal H2/H1 pair admits zero-gap point fits with arbitrarily small total normalized logarithmic variation."
tags: []
sources: []
id: L4559
statement: |
  For successive integers u>=68 concatenate the words
  X_u=1^(21u) 0 1^(35u-1) 0^(32u-1) 1 and
  Y_u=1^(56u) 0^(32u). Their formal odd-run envelopes have H2 and
  H1 respectively, their prefix odd counts differ by zero or minus one,
  and both prefix multipliers tend to infinity. Give these prescribed
  ternary branch histories any positive real starts n,m. With
  a_t=(y_t+1)/(x_t+1), b_t=a_t-1 and C_t=a_t*P_x(t)/P_y(t),
  every point fit has zero pole gap, C_t stays positive and bounded,
  and sum_t|log C_(t+1)-log C_t|<10/(m+1)+30/(n+1).
  Thus this variation can be arbitrarily small without formal H2
  transport. These fits are not successive affine branch identities;
  the infinite histories are not asserted to be ordinary integer orbits.
  Separate finite positive integer realizations exist and retain their
  entire prescribed words, but their sources vary with the horizon.
status: proved
tier: 0
depends_on: ["L4551"]
created: 2026-10-26T21:05:28Z
updated: 2026-10-26T21:07:55Z
---

# Small normalized reset variation does not transfer formal H2

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4559_small_normalized_reset_variation_control/_proof|_proof]]: Exact argument and scope of L4559.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
examination or Lean warrant is asserted. The precise statement is in the
frontmatter and its [proof](_proof.md) retains the hypotheses and controls.

**Role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/_index|companion and reset sketch]] explains which
transport link this supplies and why original-source coverage remains open.

**Dependency role.**
[[theory/g2_divergence/L4551_count_balanced_formal_horns/_index|L4551 supplies the exact opposite horns and multiplier growth of these formal words]].
The normalized total-variation bound is derived in this claim's proof.

## How to verify

Read the proof and the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/evidence/_index|finite evidence scope]].
From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/evidence/main.py
~~~

The written argument proves the universal statement; the executable checks
exact identities, specified finite inputs and the separately scoped controls.
No numerical extrapolation or infinite integer realization is inferred.

## Roadmap

The stated result is complete at author standing. Its use toward L528 still
requires the original-source supplier in the linked sketch.
