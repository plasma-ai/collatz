---
name: theory/g1_tower/L3713_mellin_haar_energy_separation
desc: The untwisted source has bounded complete Mellin energy on nonrepeating integer orbits, but a normalized spatial Haar repair has unbounded cost.
tags: []
sources: []
id: L3713
statement: |
  Let x_t be a nonrepeating positive integer shortcut orbit with odd
  a>=3 and c in {-1,1}, and let Y_t=2^t*x_t/a^o_t. For any probability
  measure mu on real tau with second moment V<infinity, the complete
  time-Hardy energy of h=1-s against sum_{t<N}s^t*Y_t^(i*tau) is at
  most 4+2V/(a-1)^2, for every N. In full prime-character Haar measure,
  set U_N=sum_{t<N}s^t*chi(Y_t) and r_N=#{t<N-1:x_t odd}. For r_N>2,
  every spatial factor b with integrable logarithm and integral
  log|b|>=0 satisfies the complete-energy lower bound
  ||(1-s)b||_2^2+||(1-s)b*U_N||_2^2
  >=4^(2/r_N)*(r_N+4)^(1-2/r_N), which tends to infinity.
  The finite-Mellin analogue of the integer-Hardy rationality consumer
  is false: f_t(tau)=(t+1)^(i*tau) has uniformly bounded (1-s) energy
  for every such mu but all its leading Hankel determinants are
  nonzero analytic Dirichlet polynomials. No uniform arithmetic
  logarithmic-determinant lower bound survives on a fixed nontrivial
  finite Mellin interval.
status: proved
tier: 0
depends_on: [L3710, L3712]
created: 2026-10-27T02:54:52Z
updated: 2026-10-27T02:54:52Z
---

# theory/g1_tower/L3713_mellin_haar_energy_separation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3713_mellin_haar_energy_separation/_proof|_proof]]: Reciprocal-square summability bounds Mellin energy, while full Haar moments obstruct spatial repairs and Hilbert determinants refute the changed consumer.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
both full-energy calculations and an explicit nonrational countermodel
to the changed-measure consumer. No independent verification is claimed.

**Dependency roles.**
[[theory/g1_tower/L3712_shared_character_consumers/_index|L3712]] supplies
the untwisted marking and its valid full-Haar consumer. The filtered-Hankel
identity proved with [[theory/g1_tower/L3710_depth_multiplier_criterion/_index|L3710]]
quantifies the arithmetic lower-bound failure on a finite Mellin interval.

This excludes only a spatial correction of the particular factor 1-s.
Growing time-dependent full-character multipliers remain outside the
lower bound. The smooth-measure gain also works for signed and quinary
orbits; it is not the missing ternary estimate.

**How to verify.** Read the proof. The
[[theory/g1_tower/L3711_mixed_interface_corrections/evidence/_index|exact finite replay]]
checks source ratios, rational interval upper bounds, full Haar moments
and nonzero Hilbert determinant witnesses.

## Roadmap

The measure separation and specified-class obstruction are proved at
author standing. An H1 estimate in the original parameter measure,
or a proved arithmetic replacement for the failed consumer, remains
open in the [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|mixed-block argument]].
