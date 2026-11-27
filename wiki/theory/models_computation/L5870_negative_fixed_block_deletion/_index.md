---
name: theory/models_computation/L5870_negative_fixed_block_deletion
title: "L5870 \u2014 deleting a block with a negative integer fixed point"
desc: "An exact cofactor criterion for integer cycle deletion, with terminal recovery for three primitive negative-cycle blocks."
tags: []
sources: []
id: L5870
statement: |
  For the shortcut map T(x)=x/2 on even integers and (3x+1)/2 on odd
  integers, let XY be a complete positive integer cycle word, with initial
  state x, counts (n,k), and D=2^n-3^k. Let the nonempty prefix X have
  counts (a,b) and negative integer periodic point h. Suppose Y is
  nonempty, has a one, and D'=2^(n-a)-3^(k-b)>0. Put
  u=(x-h)/2^a and g=gcd(D,D'). Then u is a positive integer,
  g=gcd(D',2^a-3^b), and the periodic point z of Y satisfies
  z-h=D u/D'. In particular z is integral iff (D'/g) divides u;
  if so z=h+qD/g for an integer q>0. A terminal z in {1,2} requires
  (D/g) to divide z-h. If X is a single cyclic rotation of one of
  1, 110, 11110111000, then z cannot be terminal. No terminal assertion
  for arbitrary powers of these blocks is included. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:17:11Z
---

# L5870 — deleting a block with a negative integer fixed point

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5870_negative_fixed_block_deletion/_proof|_proof]]: An exact cofactor criterion for integer cycle deletion, with terminal recovery for three primitive negative-cycle blocks.

***

The deletion removes an entire prescribed block and retains the literal offset 1. It provides a decoder and an exact test, not an existence theorem for successful deletions.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or formal verification is asserted. The
[[theory/models_computation/L5870_negative_fixed_block_deletion/_proof|proof gives the complete argument and its scope]].

**Evidence.** The shared
[[research/models_computation/integer_geometry_transfers/cycle_compression/evidence/_index|exact checks reconstruct the witnesses and test the stated finite obligations]].
Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/integer_geometry_transfers/cycle_compression/evidence/main.py
~~~

## Roadmap

The stated result is complete at author standing. It supplies no universal
integer-cycle selector. The
[[research/models_computation/integer_geometry_transfers/cycle_compression/_index|compression sketch identifies the remaining selection obligation]].
