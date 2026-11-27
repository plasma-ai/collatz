---
name: theory/g1_tower/L3722_source_circuit_corrections
title: Normalized corrections from fixed-source circuits
desc: Primitive actual-source circuits give complete normalized corrections; a full depth-sixteen return admits a bidisk even circuit with an exactly paid but tiny closure gain.
tags: []
sources: []
id: L3722
statement: |
  A nonzero balanced integer relation among distinct points (t,x_t)
  of one finite positive shortcut orbit, with zero cardinality, time
  and spatial sums, gives a finite time-positive monomial space with
  h_0=1 by ordering positive-time difference steps before negative ones
  and deduplicating partial vertices. Its complete Gram gives its exact
  normalized minimum. For a verified unit cycle Gram lambda I+Adj(C_L),
  L>=3 and lambda>2, put U_-1=0,U_0=1 and U_(k+1)=lambda U_k-U_(k-1).
  The minimizer is h_j=(-1)^j[U_(L-j-1)+(-1)^L U_(j-1)]/U_(L-1),
  and its energy is E=lambda-2[U_(L-2)+(-1)^L]/U_(L-1).
  Its full squared multiplier norm is E'(lambda). At the positive 3x+1 source
  65535, cut 23, the relation at times (2,4,6,22) with coefficients
  (7537,-10978,2929,512) gives an actual bidisk correction whose
  full Gram has lambda=24 and L=10978. Relative to the full affine
  two-arm reference of lengths 5488 and 5489, its positive gain lies
  in [10^(-15142),10^(-15141)). Its multiplier and product end at
  times 15074 and 15096. The corresponding odd circuit at times
  (0,4,10,22), coefficients (315,-397,18,64), has negative gain
  against its full two-arm reference. No cofinal energy bound is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:58:00Z
updated: 2026-10-27T18:05:42Z
---

# Normalized corrections from fixed-source circuits

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3722_source_circuit_corrections/_proof|_proof]]: Balanced source relations construct normalized spaces, complete affine and actual Grams separate closure cost, and continuants compute both paid norms of verified cycles.

[[theory/g1_tower/L3722_source_circuit_corrections/evidence/_index|evidence/]]: Primitive four-point circuit enumeration, complete sparse overlap checks, exact normal equations and continuant evaluation retain both norms of the long original-source bidisk witness.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) constructs
the space and derives the exact recurrence. The
[evidence](evidence/_index.md) verifies every overlap of the two large
finite witnesses, rather than assuming an isolated-cycle Gram. It
also retains both full norms. No independent tier or whole-target
claim is recorded.

General circuit corrections may have signed spatial exponents, but
every nonconstant term has positive time, so h_0=1. The two displayed
large witnesses additionally have nonnegative spatial exponents after
removing a common covering factor. They are genuine bidisk polynomials
with origin coefficient one. Both concern the same fixed source and
include its full depth-16 run, following halving return and next odd state.

The source labels distinguish these circuits from universal carry
relations. Their source equations are -32256n+2113896960=0 and
-4032n+264237120=0, respectively. The gain of a source closure must
be compared with both reference arms. Comparing only one forward
arm credits a missing arm as if it were a source-specific saving.

## Roadmap

The finite construction, cycle formulas and stated witnesses are closed
at author standing. The tiny positive gain does not pay an entire return.
Joining these source-specific circuits with mixed profiles and full
gradients is compatible with
[[theory/g1_tower/L3721_timed_affine_source_grams/source_budget|the signed source budget]].
The [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|L527 sketch]]
still needs a cofinal cumulative estimate using H1 and the same integer
at all source levels. Neither isolated cycle nor fixed-support floors
exclude that enlarged construction.
