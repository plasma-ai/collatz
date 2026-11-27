---
name: theory/models_computation/L9887_monotone_count_barrier
desc: "Actual climbing endpoints with componentwise increasing dense counts exclude coordinatewise monotone reserve substitutions, including finite lexicographic tuples."
tags: []
sources: []
id: L9887
statement: |
  Let C be the complete transition-count vector of a complete finite
  ternary DFA reading canonical words from the most significant end, and
  H=bitlen. Let g have finite range and b consist of finitely many fixed
  two-adic-center valuations defined on the positive ternary units. For
  each fixed g,b, let each coordinate of G_(g,b)(H,C) be coordinatewise
  nondecreasing, with values in R. No finite lexicographic tuple of these
  coordinates strictly decreases on every halted shortcut unit edge.
  Adding finitely supported functions of (g,H,b), or terms nondecreasing
  in H with g,b fixed, does not change the conclusion. Arbitrarily
  oscillatory local functions of H are not covered.
status: proved
tier: 0
depends_on: [L9886]
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9887_monotone_count_barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9887_monotone_count_barrier/_proof|_proof]]: Author-recorded argument, with exact scope and remaining limitations.

***

The [proof](_proof.md) makes every recurrent transition count increase
while all transient counts agree, on endpoints of one positive orbit.
Finite local lookups disappear at sufficiently large binary lengths.

**Standing: author-recorded, tier 0.** No independent examination or
convergence conclusion is asserted.

**Dependency role.** [[theory/models_computation/L9886_uniform_lipschitz_readout_barrier/_index|L9886 supplies the deterministic word estimates and literal-source machinery]].

## Verification

Read the proof and its linked literal-climb derivation. The finite
nonnegative quadratic counterexamples are replayed with [[theory/models_computation/L9884_joint_halving_reserve/_index|L9884]];
they do not substitute for the universal monotone argument.

## Roadmap

This closes nonnegative polynomial coefficients in the original count and
height variables. Squared centered contrasts have signed expanded
interactions and remain outside the theorem, as the
[[research/models_computation/nonlinear_divisibility_reserves/_index|joint reserve sketch]] explains.
