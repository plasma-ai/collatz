---
name: theory/g2_divergence/L4686_guarded_sparse_gap_descent
title: Guarded sparse-gap descent from one originally paid source
desc: An exact changing-count recurrence closes eight macro types for one positive original source, including arbitrarily long depth-two stretches.
tags: []
sources: []
id: L4686
statement: |
  For the positive shortcut map T put d(x)=v2(x+1),
  J9(x)=(x+1)^9/2^(8d(x)), and D(x)=sup_{s>=0}(3d(T^s(x))-2s).
  Write I=110, W_r=I^r0, P=11110110111011011110, and Q=P W_8 W_8.
  Suppose an ordinary positive integer n has parity word Q followed by
  an infinite concatenation of macros chosen independently from
  W_r W_s (r in {6,7,8,9}), W_10 W_18 W_s, W_16 W_17 W_15 W_s,
  W_20 W_70 W_s, and W_24 W_17 W_15 W_s, where each s>=6 may vary
  without bound. Then m=(129n-239)/256 is a positive integer with
  J9(m)<J9(n), both n and this same original m diverge, and
  D(T^t(m))<=195 for every t>=70. In particular m is H2.
  No ordinary infinite realization of this language, or coverage of
  arbitrary H2 input words, is asserted.
status: proved
tier: 0
depends_on: [L4506]
created: 2026-10-28T02:30:00Z
updated: 2026-10-28T02:45:41Z
---

# Guarded sparse-gap descent from one originally paid source

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4686_guarded_sparse_gap_descent/_proof|_proof]]: A finite graph and exact rational reset recurrence retain one paid original through all stated macro words.

[[theory/g2_divergence/L4686_guarded_sparse_gap_descent/evidence/_index|evidence/]]: Exact guarded word identities, original-price and full-depth witnesses, positive carry bounds, failed repairs, and native controls for the sparse-gap argument.

***

The statement and [proof](_proof.md) are author-recorded, tier 0.
The source is paid at the original cut and retained through all transitions.
The unbounded parameter belongs to proved self-loops; it is not an inference
from a finite search. This result does not settle L528.

**Dependency role.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 converts the complete future depth bound into cofinal bounded-depth pd times]].
The price, word identities, integrality and divergence are proved directly.

**Area frame.**
[[theory/g2_divergence/_index|The divergence chapter fixes ordinary positive originals and their complete futures]].

## How to verify

Read the proof's general reset recurrence, endpoint guards, and finite word
table. The [[theory/g2_divergence/L4686_guarded_sparse_gap_descent/evidence/_index|shared exact evidence reconstructs the two positive originals, all retained tiles, and native controls]].
It checks the finite certificates used by the proof and has no private inputs.

## Roadmap

The stated restricted-language implication is complete at author standing.
[[research/g2_original_source_carry/sparse_gap_descent|Arbitrary-H2 acquisition and a complete output envelope outside this grammar remain open]].
[[theory/g2_divergence/L4687_sparse_gap_positive_excess/_index|A reachable odd-denominator branch prevents universal return through this graph]].
