---
name: theory/g2_divergence/L9392_cofinal_free_extensions_without_completion
title: "Cofinal free extensions do not imply ordinary completion"
desc: "A negative rational cycle in the expanding pole grammar has cofinally many zero extension digits but no stabilization of its least positive finite seeds."
tags: []
sources: []
id: L9392
statement: |
  Use the two literal return blocks of L9390 and repeat the code
  W=1110010101000010010 indefinitely. For each nonempty finite block prefix,
  let r_k be its least nonnegative compatible initial parameter
  residue and h_k its binary precision. Infinitely many k satisfy
  r_(k+1)=r_k, but the sequence r_k does not eventually stabilize.
  All r_k are positive. Its 2-adic limit is the negative rational
  fixed point of R_W, where R_W(s)=(3^236 s+C_W)/2^369 and
  C_W is determined by composing the stated maps. Thus cofinally
  many zero-cost extensions do not suffice for one positive
  ordinary infinite initial parameter.
status: proved
tier: 0
depends_on: [L9390]
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:24:48Z
---

# Cofinal free extensions do not imply ordinary completion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9392_cofinal_free_extensions_without_completion/_proof|_proof]]: An exact periodic return parameter has a pure periodic binary tail containing a zero block aligned with return boundaries.

***

**Standing.** Author-recorded proof, tier 0. The
[argument](_proof.md) has no independent examination or Lean warrant.

**Scope.** The counterexample is a negative rational orbit with positive finite lifts. Those lifts use different initial payments; it is not a positive ordinary counterexample to L528.

**Dependency roles.**
[[theory/g2_divergence/L9390_expanding_pole_grammar/_index|L9390 supplies the exact literal return maps and their binary cylinders]].

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ordinary_completion|ordinary-completion sketch states the remaining construction obligations]].
The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|executable evidence replays the exact witnesses and controls]]
from retained inputs; passing it confers no verification tier.
