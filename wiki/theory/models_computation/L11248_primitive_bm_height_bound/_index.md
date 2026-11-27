---
name: theory/models_computation/L11248_primitive_bm_height_bound
title: "A primitive BM coefficient bound fails"
desc: "A 119-sign native word refutes the stated height bound for the selected rational BM output; much smaller minimum-order rows exist on the same word."
tags: []
sources: []
id: L11248
statement: "For every nonempty finite word h in {-1,1}, let L and C be the output of the rational Berlekamp--Massey recursion specified on this page. Let W be the primitive integer polynomial proportional to X^L C(1/X). Then norm1(W)^2 <= (L+1)^(L+1)."
status: refuted
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T01:37:21Z
---

# A primitive BM coefficient bound fails

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11248_primitive_bm_height_bound/_refutation|_refutation]]: Rational BM, a full-rank smaller-order window matrix and explicit integer replacement rows isolate the failed coefficient bound.

[[theory/models_computation/L11248_primitive_bm_height_bound/evidence/_index|evidence/]]: Recomputes the primitive recurrence, minimum order, native endpoints, replacement rows and 700 finite band checks using exact arithmetic.

***

**Standing.** Refuted at author tier 0 by the exact finite witness in the
[refutation](_refutation.md). There is no independent review or Lean proof.
The statement concerns the specified algorithm's chosen polynomial, not the
existence of a smaller recurrence. It does not refute a source-conditioned
cofinal height estimate.

## Algorithm convention

Work over Q. Set C(z)=B(z)=1, L=0, m=1 and b=1. At index j starting at zero,
put d=h_j+sum_(i=1)^L C_i h_(j-i), treating absent coefficients as zero.
If d=0, increase m by one. Otherwise save T=C and set

    C <- C-(d/b)z^m B.

If 2L<=j, also set L<-j+1-L, B<-T, b<-d and m<-1; otherwise increase m
by one. The output uses coefficients C_0 through C_L. Reverse into forward
window order, clear every denominator, and divide by the positive gcd of
all integer coefficients. This defines W up to the immaterial global sign.

## Scope and verification

The witness has 119 signs, minimum order 60, and 59 forward contact windows.
Its primitive BM norm squared exceeds 61^61. Every sign occurs in one finite
positive ordinary native path with q=128, p=243 and b_i=230t_i-17.
The retained source is fixed throughout that replay. The two replacement
rows have the same degree and window contact with much smaller norms; their
existence does not provide a uniform useful-row estimate.

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/L11248_primitive_bm_height_bound/evidence/main.py

The [evidence](evidence/_index.md) recomputes the BM output, checks the
minimum-order rank, reconstructs all native endpoints, and checks the
retained replacement rows. It also replays the finite-tail band on six
explicit words. The
[[research/models_computation/source_arithmetic_tools/logarithms/bm_band|band analysis]]
keeps the separate coefficient, nonvanishing and horizon-rate gaps.

## Roadmap

The stated universal bound is refuted. The useful cofinal integer-kernel
metric and complete original-source price remain open; changing the selected
polynomial does not discharge them.
