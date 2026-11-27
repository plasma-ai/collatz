---
name: theory/g1_tower/L12391_formal_h1_irrational_source/_proof
desc: One fixed formal H1 source is irrational and has unbounded margins in every rank-two image lattice.
tags: []
sources: []
created: 2026-10-29T21:26:42Z
updated: 2026-10-29T21:26:42Z
---

# theory/g1_tower/L12391_formal_h1_irrational_source/_proof

***

Use the single unchanged L12389 word

    O^(i+8) E^floor(7(i+9)/5),  i=1,2,...

Its complete future-score argument proves formal H1. Its two-adic source C2=-F(2/3) is irrational by the following argument.

If x0=C2-1 were rational, let q be its odd denominator. All states lie in q^(-1)Z. At the starts y_i of the long odd runs,

    y_(i+1)=a_i y_i+b_i,
    a_i=3^(i+8)/2^(i+8+floor(7(i+9)/5)),
    b_i=a_i-2^(-floor(7(i+9)/5)).

Both a_i and b_i tend to zero. Eventually a_i<=1/2 and |b_i|<=1, so y_i is bounded; then the recurrence gives y_i tending to zero. But every y_i is an odd state in the fixed denominator lattice and is nonzero, so |y_i|>=1/q. Contradiction. This proves irrationality only for this designed formal source.

At every fixed rank-two image lattice, L12386 consequently gives unbounded primitive margins at C2. Explicitly, among (M+1)^2 pairs 0<=a,b<=M with M=ceil(sqrt(2^v)), two coincide modulo 2^v under aC2+b. Their nonzero difference has height <=2M and valuation >=v. Irrationality excludes an exact root. Primitive division leaves margin >=v/2-3. Multiplying by the fixed image index realizes the direction in the image lattice without changing its margin.

Thus a bound on ALL through-run contacts by the finite truncation benchmark plus O(1), at a fixed anchor of this formal source, is **false**, not merely unsupported by samples.
