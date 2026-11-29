---
name: theory/g2_divergence/L9390_expanding_pole_grammar
title: "Expanding pole returns and a paid zero extension"
desc: "Two exact expanding pole branches admit a fixed positive nineteen-block path with a zero extension after seed exhaustion; infinite ordinary completion remains open."
tags: []
sources: []
id: L9390
statement: |
  For the positive shortcut Collatz map, put P_3(s)=(27s-1,7s-1).
  The word pair U/V=0101101101100101111/0111110110111010100 is literal
  exactly on s=384265 mod 2^19, with return
  R_0(s)=(3^12 s+194439)/2^19. The pair 1U/1V is literal exactly on
  s=605702 mod 2^20, with return R_1(s)=(3^13 s+388878)/2^20.
  Every infinite literal concatenation realized by one positive integer s
  has both orbits tending to infinity, all odd runs of length at most five,
  and at most four remaining output odd steps at every insertion.
  For W=1110010101000010010, let s_0 be its least nonnegative compatible
  initial parameter, where code r denotes R_r. Then s_0 is positive of
  bit length 349, and W's first 18 and 19 blocks have the same least
  initial parameter s_0 at binary precisions 350 and 369. The fixed
  pair n=8s_0-1, m=7s_0-1, compared as (T^(t+3)(n),T^t(m)),
  reads all 19 blocks with source above n. The next two-branch guard
  fails; both whole orbits converge. This asserts no infinite ordinary
  realization.
status: proved
tier: 0
lean: Collatz.L9390.claim
depends_on: []
created: 2026-10-28T10:12:00Z
updated: 2026-11-25T01:24:40Z
---

# Expanding pole returns and a paid zero extension

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9390_expanding_pole_grammar/_proof|_proof]]: Exact binary cylinders, positive parameter growth, complete insertion runs, and one fixed post-seed zero extension.

***

**Standing.** Author-recorded proof, tier 0. The
[argument](_proof.md) has no independent examination. The declaration named
in the `lean:` field, `Collatz.L9390.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the tier
stays as recorded.

**Scope.** The infinite conclusion is conditional. The positive witness pays nineteen blocks and then leaves the grammar; it is not a divergent example.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ordinary_completion|ordinary-completion sketch states the remaining construction obligations]].
The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|executable evidence replays the exact witnesses and controls]]
from retained inputs; passing it confers no verification tier.
