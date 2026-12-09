---
name: theory/g2_divergence/L4853_dyadic_cycle_repair
title: Dyadic centers with a paid negative-cycle repair
desc: A finite positive companion connects zero and odd-run centers to a phase that repairs an explicit long output burst.
tags: []
sources: []
id: L4853
statement: |
  Let T be the positive shortcut Collatz map. Define P(x)=(17x-15)/32,
  Z(x)=17x/32 and Q(x)=(17x-95)/32. Consider the following labeled edges,
  written as (start, input word, output word, end):
  (P,1,1,P),
  (P,11111000011000001,01001111100110000,Z),
  (P,111110000000000111111,010000111111001011010,Q),
  (Z,0,0,Z),
  (Z,0000010101,1010000100,P),
  (Z,000001101111,110100011010,Q),
  (Q,111100,110110,Q),
  (Q,111100010,101010110,P),
  (Q,11110100,01011011,Z).
  Suppose the complete literal parity tape of an ordinary positive n is
  the input label of an infinite path starting at P, Z or Q. Then the
  corresponding m=P(n), Z(n) or Q(n) is an ordinary integer with 0<m<n,
  and its complete parity tape is the corresponding output label. If
  instead n has a first input bit 1 followed by such a path starting at Q,
  the same assertion holds with m=Q(T(n))=(51n-173)/64, the output label
  beginning at Q. In all four cases the two actual orbits are divergent
  together and satisfy H2 together. Thus none of these four input
  languages contains a least positive divergent H2 source. H2 means
  cofinally many present-dominated times of one bounded depth.
status: proved
tier: 0
depends_on: ["L4553"]
created: 2026-10-27T08:30:00Z
updated: 2026-12-09T08:08:24Z
---

# Dyadic centers with a paid negative-cycle repair

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4853_dyadic_cycle_repair/_proof|_proof]]: Exact transitions, endpoint guards, complete source payment and an escape repair prove the conditional construction.

[[theory/g2_divergence/L4853_dyadic_cycle_repair/evidence/_index|evidence/]]: Exact replay of nine identities, four acquisitions, 192 ordinary paths and the first burst repair.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g2_divergence/L4853_dyadic_cycle_repair/_proof|proof pays all four original entries and checks the integer guards]].
It uses [[theory/g2_divergence/L4553_finite_affine_h2_transport/_index|L4553's H2 transport for a supplied finite positive affine graph]].
There is no independent examination or whole-L528 proof.

The Q loop repairs the explicit input pattern 1(111100)^r: the original
P companion has an output burst of length at least 6r, whereas the new
original Q(T(n)) companion follows (110110)^r. Both outputs refer to
the same ordinary n, and each is smaller than it. This is an entry choice,
not permission to replace the output source later in an orbit.

[[theory/g2_divergence/L4854_joint_paid_phase_obstruction/_index|L4854 tests the limits of this fixed repair and two further paid choices]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap|variable-gap sketch]]
keeps the actual-source coverage gap separate from these conditional graphs.

## How to verify

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4853_dyadic_cycle_repair/evidence/main.py
```

The [[theory/g2_divergence/L4853_dyadic_cycle_repair/evidence/_index|evidence scope]]
includes the nine identities, four acquisitions, 192 finite ordinary paths,
paid escape tests and cousin controls. Its finite checks imply no infinite
ordinary realization.

## Roadmap

The stated finite positive companion repair for the explicit burst pattern is closed at author standing (tier 0; no independent review or Lean formalization). Closing the actual-source coverage gap in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap|the variable-gap sketch]] remains open.
