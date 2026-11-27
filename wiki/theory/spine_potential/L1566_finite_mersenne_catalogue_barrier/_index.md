---
name: theory/spine_potential/L1566_finite_mersenne_catalogue_barrier
desc: The negative parameter minus thirty-nine prevents any finite catalogue of fixed shifted-Mersenne suffix pairs from covering every large odd exponent.
tags: []
sources: []
id: L1566
statement: |
  Let T be shortcut 3x+1. A fixed shifted-Mersenne suffix entry is a triple
  (k,u,v), where k is an integer and u,v are finite chronological binary
  words. It covers a positive odd exponent r with 2r+k>0 when u is literal
  at 9^r-5, v is literal at 3^k*9^r-1, and their endpoints are equal.
  No finite set of such entries covers every sufficiently large odd r.
  In particular no finite suffix catalogue proves all the joins from
  8^r-5, after (110)^r, to donors 2^(2r+k)-1, after 1^(2r+k).
  The same impossibility holds if each entry also specifies a fixed
  positive odd q, replacing its donor row by q*3^k*9^r-1 and its
  donor source by q*2^(2r+k)-1.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:40:00Z
updated: 2026-10-28T06:57:49Z
---

# theory/spine_potential/L1566_finite_mersenne_catalogue_barrier

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1566_finite_mersenne_catalogue_barrier/_proof|_proof]]: A finite-cylinder argument at a negative parameter, with every shifted-Mersenne exponent handled by parity counts or explicit rational trajectories.

***

This excludes a particular finite covering method, without a donor-height
restriction. Allowing more height cannot repair this finite catalogue.
The theorem does not exclude an infinite catalogue, suffix lengths that
grow with the source, or a donor odd part that varies with the source.

[[theory/spine_potential/L1565_shifted_mersenne_shadow_join/_index|L1565 supplies a successful fixed entry on one exponent class]].
The present obstruction concerns coverage by finitely many such entries,
not the correctness of any covered class.

## Verification

Author-recorded, tier 0. The proof gives an elementary reduction to
eight explicit rational trajectories and two inequalities. No external
theorem, computational enumeration, independent examination or
formalization is required or claimed. Recompute the listed trajectories
and check the finite-cylinder closure argument in [_proof.md](_proof.md).

## Roadmap

The stated finite-catalogue obstruction is proved.
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/proper_height_joins/_index|The original-source JOIN sketch]]
still permits variable-length source-dependent words and varying donor
odd parts. Neither their coverage nor a strict weakening of the
conjecture is established here.
