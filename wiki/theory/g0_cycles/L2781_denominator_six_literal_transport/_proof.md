---
name: theory/g0_cycles/L2781_denominator_six_literal_transport/_proof
desc: "The intersection Z[1/6] with the literal full-return denominator proves integrality."
tags: []
sources: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:38:05Z
---

# theory/g0_cycles/L2781_denominator_six_literal_transport/_proof

Let the full source and target counts be (K,A), and D=2^A-3^K.
The dictionary identities and the cyclic source boundaries close the target.
One positive boundary implies positivity throughout, because every F_e
preserves positivity. At that boundary, the image of the actual source
integer belongs to Z[1/6]; forward iteration keeps every target phase in
Z[1/6]. The full-word fixed-point formula at each rotation is c_v/D, with
c_v odd and D odd and coprime to 3. Hence every target phase also belongs
to (1/D)Z. Since gcd(D,6)=1, every target phase is an integer, in fact odd.
Each affine row therefore has its exact declared 2-adic valuation.

This proves unit forcing, positivity, literalness, and closure of the
entire target. Local congruences alone would not prove it. The same
argument works for an integer forcing d when the boundary maps use d in
their constant terms; it does not promise ordinary integrality from a
nonintegral rational source. A non-2,3 denominator in a map is not covered.

The decorated inverse at a boundary is (y-b_i)/a_i. It recovers the
given integer source and, by its known source word, all source phases.
There is no assertion of an integer inverse for arbitrary target data.

For a nontrivial ordinary source, the product of its rows gives A<2K.
The target cannot be the all-2 word, so is nontrivial. Using exactly one
primitive source traversal gives K target letters; taking the target's
primitive root can only reduce their number.

A local realization uses states

\[
 H_{h,B}(x)=\frac{p x+B}{q2^h},\quad
 2^e B'=3B+q2^h-p,\quad f=e+h'-h\ge1,
\]

where q has no prime factors other than 2 and 3. These equations give
F_f H_(h,B)=H_(h',B') F_e identically. A closed state path telescopes the
heights, preserves both counts, and meets the lemma's hypotheses if a
boundary image is positive. Existence of such a path is a separate question.
