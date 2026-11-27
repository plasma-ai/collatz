---
name: theory/g2_divergence/L9348_common_future_minimum_conditions
title: "Necessary local conditions on a common-future minimum"
desc: "Original-price descent excludes even sources, depth one, odd parts divisible by three and one immediate source-pair merger residue; these conditions do not characterize a global minimum."
tags: []
sources: []
id: L9348
statement: |
  For T(x)=x/2 on even positive integers and (3x+1)/2 on odd
  positive integers, let C be a nonempty class of positive integers
  closed under sharing a common forward state, and suppose 1 is not
  in C. If n minimizes (oddpart(n+1),v2(n+1)) on C and n=u*2^e-1
  with u odd, then e>=2, 3 does not divide u, and
  3^(e-1)*u is congruent to 1 modulo 4. These are necessary conditions;
  no converse or existence of such a class is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T04:22:02Z
---

# Necessary local conditions on a common-future minimum

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9348_common_future_minimum_conditions/_proof|_proof]]: Positive preimages and actual short common futures prove the necessary restrictions without discarding the rest of the inverse tree.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The
[proof](_proof.md) is elementary and consumes no unexamined source
result. No independent review or target-level conclusion is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/minimum_information|corresponding ordinary-source attempt]]
explains the mathematical use, exact failures and remaining gap.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|shared exact evidence]]
replays the finite examples and native controls; the universal statement
rests on the proof, not extrapolation from those checks.

## Roadmap

The stated result is complete at author standing. It does not establish
GE exclusion or L528. The linked research keeps the source-dependent
paid merger or exit requirement open.
