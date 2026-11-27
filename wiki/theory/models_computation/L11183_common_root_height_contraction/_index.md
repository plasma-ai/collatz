---
name: theory/models_computation/L11183_common_root_height_contraction
title: "Common-root removal contracts the full-source kernel"
desc: "A complete denominator refund removes joint-zero coefficient pairs without spending the first-minimum height bound."
tags: []
sources: []
id: L11183
statement: |
  In L11178's notation, let lambda be a nonzero integral vector of
  Gamma(n,d,J) with U=V=0. Set eta_j=sum_(i=0..j)W_i*lambda_i and
  lambda_raw_j=eta_j/W_j for 0<=j<d. Then lambda_raw is a nonzero
  integer vector, 3^(8(J+j)) divides its j-th coordinate, and, if g
  is its full positive gcd, lambda'=lambda_raw/g belongs to
  Gamma(n+1,d-1,J). Its weighted sup norm is at most
  (d+1)*3^(-8J) times that of lambda. Thus when 3^(8J)>d+1 a
  shortest nonzero vector of Gamma(n,d,J) has (U,V) nonzero.
  For d=ceil(5n/3), J=floor(12n/5), L11179's exact height bound
  is consequently attained by a nonzero coefficient pair, uniformly
  over binary tapes. No nonzero value at a specified source is asserted.
status: proved
tier: 0
depends_on: [L11178, L11179, L13280]
created: 2026-10-29T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Common-root removal contracts the full-source kernel

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11183_common_root_height_contraction/_proof|_proof]]: Complementary partial sums prove integrality, coordinate divisibility, row preservation and strict contraction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
an exact integral operation, including its mandatory common content.

**Dependency roles.**
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178 defines the source, kernel and weights]].
[[theory/models_computation/L13280_quadratic_source_full_spark/_index|L13280 supplies the nonzero square minors that empty the kernel once rows outnumber columns]].
[[theory/models_computation/L11179_rectangular_weighted_height/_index|L11179 supplies the first-minimum height bound used in the last conclusion]].
The operation itself works for any rational sequence h and any reduced
q=a/b>0 with J>=0, replacing 3^8 by b.

The notation Gamma is extended to any nonnegative number of columns
and rows by the same matrix formula, including when the new kernel is
zero. If it is zero, the hypotheses of the operation cannot hold.

**Source use.** The pair remains (27U,35U+(2^11/3^7)V) at the same
original xi. Nonzero coefficients are insufficient: a pair proportional
to (1,-M) still vanishes at a positive integer M. The
[[research/models_computation/source_arithmetic_tools/mahler/contact|contact condition and exact counterexamples]]
separate this remaining obstruction from common-root removal.

**How to verify.** Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/mahler/evidence/main.py --part common_roots
```

The retained inputs check multiple removal, the necessity of V=0, an
actual-source negative pair, a positive-integer control and a finite
same-sign original pair. The universal claim is proved in prose.

## Roadmap

Common-zero coefficient removal is closed at author standing. A uniform
nonzero value or same-sign pair at the paid height remains open, as does
[[theory/models_computation/L11182_quadratic_odd_coset_height/_index|the affordable odd-coset supplier]].
