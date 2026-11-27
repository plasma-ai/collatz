---
name: theory/models_computation/sparse_transport/L5171_fixed_period_binary_reserve/_proof
title: "Proof: binary reserve for each fixed return period"
desc: "Every fixed compound period of expanding closed returns has an exact decreasing binary valuation; switching centers need not decrease it."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Proof: binary reserve for each fixed return period

***

Every coefficient 3^k/2^(k+11) exceeds one for k>=19, so A>D.
The additive constant C is positive, hence S(Y) is a positive integer
for positive integral Y. Direct substitution gives

\[
S(F(Y))=(A-D)\frac{AY+C}{D}+C
=\frac AD\big((A-D)Y+C\big)=\frac AD S(Y).
\]

A is odd and D a power of two. Each legal copy of the period therefore
reduces v2(S(Y)) by log2(D). This nonnegative integer cannot decrease
indefinitely, giving the stated bound and the eventually periodic
consequence after any finite initial segment.

For a single k the quantity is

\[
S_k(Y)=(3^k-2^{k+11})Y+8\cdot3^k+295\cdot2^k.
\]

For k=19, a retained example has values of v2(Sk) equal to
273,243,213,183,153,123,93,63. For the fixed compound period
(19,20), an example gives 457,396,335,274,213,152, decreasing by
61 each time. These examples check the identities, not their proof.

The center depends on k:

\[
\frac{8\cdot3^k+295\cdot2^k}{3^k-2^{k+11}}
=8+\frac{16679\cdot2^k}{3^k-2^{k+11}}.
\]

The active-center statistic is not globally decreasing. Use the CRT
construction in L5170's proof with the full guarded word
(19,20,19,20,19), and choose its least positive representative Y.
Its first switch has v2(S19(Y))=49 and
v2(S20(F19(Y)))=50. The sequence (19,32,19,32,19) gives 49 to
62 at its first switch. The exact construction and checks are retained
with the shared evidence. These are counterexamples to single-center
monotonicity, not to a potential which also retains the period or the
complete original source. The fixed-period proof itself is elementary
affine arithmetic and is not an arithmetic exclusion of all control maps;
the literal 3,+1 guard is supplied by L5169.
