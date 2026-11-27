---
name: theory/g2_divergence/L4923_primitive_relative_carry_criterion
title: "Primitive cancellation and the exact relative-carry budget"
desc: "At actual integer cuts the reduced slope fixes the full affine denominator; on unit-gap input returns a bounded relative carry is exactly a summable source-deposit budget."
tags: []
sources: []
id: L4923
statement: |
  At an actual comparison of positive integer z-coordinates Y=aX+b with
  positive rational a=A/N in lowest terms, b=B/N with B=NY-AX, and N is
  the least joint denominator of a and b. Transport along actual input and
  source words, with gains P_j and Q_j from their fixed initial cuts, gives
  a_j=a_0 Q_j/P_j. Suppose the input cuts are consecutive literal returns
  1^(d_j)0 with d_j>=2 and the source cuts are strictly increasing and cofinal.
  Put rho_j=b_j/(a_j X_j) and alpha_j=Y_(j+1)/(G_j Y_j)-1>=0,
  where G_j=Q_(j+1)/Q_j. Then
  X_0<=X_j/P_j<X_0+4 and Y_j/Q_j=a_0(X_j/P_j)(1+rho_j).
  Consequently sum_j alpha_j is finite if and only if sup_j rho_j is finite.
  A bound rho_j<=R gives every partial sum the explicit upper bound
  ((X_0+4)/X_0)(1+R)/(1+rho_0)-1. It suffices that the bound holds at
  cofinally many cuts. Finite completion implies source divergence, but no
  cofinal full-depth bound follows. For synchronous single bits i,o, the
  primitive update, whenever the numerator A can be kept fixed, is
  N'=N 3^(i-o), B'=(3^i B+N'(1-o)-A(1-i))/2; otherwise reduce the
  rational slope and affine pair. No bounded-carry supplier from a hypothetical
  J9 minimum is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T18:20:16Z
updated: 2026-10-28T21:00:46Z
---

# Primitive cancellation and the exact relative-carry budget

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4923_primitive_relative_carry_criterion/_proof|_proof]]: At actual integer cuts the reduced slope fixes the full affine denominator; on unit-gap input returns a bounded relative carry is exactly a summable source-deposit budget.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent review or
formal verification is asserted. This exact criterion removes unnecessary separate-centre height charges; it does not bound the remaining primitive carry.

## How to verify

Read the proof and run, from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/primitive_carry_bank/evidence/main.py
```

The [[research/g2_original_source_carry/primitive_carry_bank/evidence/_index|exact evidence]] checks the displayed identities,
original guards and finite witnesses with optimization-immune obligations.
Its finite replays do not prove an infinite supplier.

## Roadmap

The stated proposition is complete at author standing.
[[research/g2_original_source_carry/primitive_carry_bank/_index|The whole descent sketch]] keeps arbitrary-H2 acquisition,
a same-original carry bound and cofinal full-depth coverage open.
[[theory/g2_divergence/L4931_original_completion_divergence_equivalence/_index|The completion-divergence equivalence]]
extends the interpretation to arbitrary divergent input using the finite
nonrepeating reciprocal theorem at its recorded author standing; it supplies
neither the carry bound nor H2.
