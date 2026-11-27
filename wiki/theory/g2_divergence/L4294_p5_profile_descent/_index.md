---
name: theory/g2_divergence/L4294_p5_profile_descent
title: "A smaller H2 orbit from every infinite positive P5 history"
desc: "The construction pays the first original input block and produces a separate bounded-depth orbit."
tags: []
sources: []
id: L4294
statement: |
  Let T be the shortcut 3x+1 map and let n>0 have a literal infinite
  parity tape made of words 1^d0 with d in {2,3}. Write x_j for the block
  anchors, x_0=n. For j>=1, y_j=(17x_j-95)/36 is a positive integer,
  and the words 110 for d_j=2 and 0111 for d_j=3 concatenate to the
  literal orbit of m=y_1. That orbit diverges, has all depths at most five,
  and is H2. If d_0=2 then m=(17n-75)/32; if d_0=3 then
  m=(51n-133)/64. Thus 0<m<n. The positive finite completions
  L(a)=lim_t T^t(a)/(3^O_t(a)/2^t) satisfy L(m)/L(n)=17/32 or
  51/64 respectively, and the two orbits have no common future.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T15:21:23Z
---

# A smaller H2 orbit from every infinite positive P5 history

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4294_p5_profile_descent/_proof|_proof]]: Exact argument, hypotheses, computational reduction and remaining scope.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
verification is asserted. The [full argument](_proof.md) and
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/_index|shared exact evidence]] state the proof and computational scope.

The construction pays the first original input block and produces a separate bounded-depth orbit.

[[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500 supplies phase-dependent source formulas]]
with slope 17/32 at either initial P5 depth, and a source descent on
the entire depth-{2,4} unit-gap grammar. It uses lookahead in actual
integer iterates. These are additional operations; the explicit y_1
construction and completion ratios stated here remain unchanged.

## Roadmap

The stated proposition is proved at author standing. It does not resolve
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/_index|the remaining original-source H2 operation and coverage problem]].

## How to verify

Read the proof and, from the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/evidence/main.py
~~~
