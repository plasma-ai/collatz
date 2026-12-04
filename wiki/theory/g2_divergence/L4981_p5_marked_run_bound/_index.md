---
name: theory/g2_divergence/L4981_p5_marked_run_bound
title: 'Marked bilateral hits give long guarded ordinary runs'
desc: |
  A two-to-one oldest-point bound preserves the mark and exact run constants.
tags: []
sources: []
id: L4981
statement: |
  Use the original complete starred sets F_b*,P_b* of L4971, b>=12,
  X=2^b, and N_b=|F_b* intersect P_b*|. In z=x+1 coordinates let
  D={z>=4:v2(z) in {2,3}} and let sigma(y) be the supremum shortcut cost
  of an initial sequence of blocks 1^d0, d in {2,3}, all of whose endpoints
  remain in D. Set a=3/(2 log_2 3), c=9/2+a. Every joint hit has an ordinary
  oldest point y in D and past costs J,K with sigma(y)>=J+b+1,
  J-6<log_2 y<J<ab+c. At fixed b the map from joint hits to y is at most
  two-to-one. Hence N_b<=2 #{y in D:4<=y<2^(ab+c),
  sigma(y)>=log_2 y+b+1}. A uniform bound sigma(y)<=mu log_2 y+C with
  finite positive mu excludes infinite positive P5; if additionally
  mu<1+(2/3)log_2 3 it forces N_b=0 eventually. For any fixed mu>0,
  cofinally many empty dyadic bands for sigma(z)>=mu b also exclude
  infinite positive P5. No unmarked converse or uniform exponent estimate is asserted.
status: proved
tier: 0
depends_on: [L4971]
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:46:02Z
---

# Marked bilateral hits give long guarded ordinary runs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4981_p5_marked_run_bound/_proof|_proof]]: Exact oldest-point size and multiplicity estimates give conditional run consumers.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) establishes the stated
scope; neither infinite P5 exclusion nor L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/L4971_p5_common_oldest_intervals/_index|L4971 defines the original complete sets and common oldest cores]].

## Roadmap

The stated proposition is complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/_index|The marked-run sketch]]
retains the full signed arithmetic estimate and the separate fixed-source
H2 count as open inputs.

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/evidence/_index|the exact finite checks]]. The checks have the declared finite scope and do not certify
a uniform asymptotic bound.
