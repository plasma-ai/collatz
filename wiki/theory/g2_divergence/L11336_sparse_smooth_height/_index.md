---
name: theory/g2_divergence/L11336_sparse_smooth_height
title: Counting integers admitting small smooth-value height
desc: "An elementary dyadic upper bound for cheap primitive local rows; it supplies no distribution theorem for a fixed orbit."
tags: []
sources: []
id: L11336
statement: |
  For integer X>=1 let mu(X) be the minimum of max(a,abs(b))*K over
  primitive integer pairs (a,b) with a>0 and a*X+b nonzero, where K is
  abs(a*X+b) after removing all powers of 2 and 3. For real Y>=4 and
  1<=M<=Y/4, the number of integers X in [Y,2Y] with mu(X)<=M is at most
  2*(1+floor(log_3(9*M*Y/4)))*M*(3+2*log(M))*(1+log(M)),
  where un-subscripted logarithms are natural. Consequently, for fixed
  D>0 and 0<gamma<1, mu(X)<=D*X^gamma holds on a set of natural density zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T11:58:38Z
updated: 2026-12-04T02:12:50Z
---

# Counting integers admitting small smooth-value height

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11336_sparse_smooth_height/_proof|_proof]]: An elementary dyadic upper bound for cheap primitive local rows; it supplies no distribution theorem for a fixed orbit.

***

The exact statement is the proposition in the frontmatter. The
[_proof.md](_proof.md) gives its author argument and limitations.

**Standing.** Author-recorded, tier 0. No independent verification or
whole-pillar result is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/literal_joint_renewal/renewal_schedules/value_provenance/_index|smooth-value and literal-provenance construction]]
explains its use in the still-open paid-schedule supplier and gives the
portable finite replay, including native-five and signed-three controls.

## Roadmap

The stated elementary proposition is closed at author scope. Its use does
not supply a uniform source budget, new independent literal directions,
or a proof of L528. Those obligations remain with the linked construction.
