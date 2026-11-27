---
name: theory/g0_cycles/shifted_gcd/L11916_minimum_reference_continuation_control/_proof
title: "Proof: Global minimum reference cost need not continue"
desc: "A universal binary cost floor is attained by changed-offset ordinary sources whose every minimum fails the next full future."
tags: []
sources: []
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T13:25:00Z
---

# Proof: Global minimum reference cost need not continue

***

Use the conventions on the [claim page](_index.md).


## The divisibility floor

The two contexts prescribe m+1 future letters. Denominators of complete
periodic references are prime to six. At the end of those letters both
the reference and source have another A/B input, hence valuation at
least 422. Transporting q*(source-reference)=M_i*k through the
m+1 prescribed inputs gives

\[
v_2(k)\ge422+\sum_{t=0}^{m}(422+w_{i+t})-v_2(M_i)
       =843+w_i.
\]

Requiring the additional context protects m+2 future letters and gives
(2) by the identical argument. Integrality of k uses both shared past
and future congruences, as proved in
[[theory/g0_cycles/shifted_gcd/L11910_reference_interchange_arithmetic/_index|L11910]].
This is stronger than merely being a rational point in a dyadic class:
the complete next A/B input is retained on both sides.

## Exact attainment

For each row, compute P,Q,S from the full displayed source word and
c=(Q-P)/gcd(Q-P,S). The fixed phase at every rotation is then an
integer with its exact prescribed valuation. Compute the reference
using its full displayed word at this same c and reduce its fraction.
The evidence recomputes both neighboring context moduli, their CRT
representatives, both integer coordinates and all m+1 future inputs.
It verifies 5*z<M and the stated equality k=+/-2^(843+w_i), not
merely a bound on k. Its reference denominator has respectively
2957, 3382 and 3381 bits.

The first unprotected future input differs in each row. More generally,
(1) and the attained value show that the minimum over all nonzero
compatible periodic references is exactly 2^(843+w_i). Any reference
continuing to the next pair would have strictly larger absolute
coordinate by (2). Thus every global minimum fails continuation.
The witness, together with the universal divisibility floor, proves
global minimality; a finite reference search is not being used for it.

The same computation verifies gcd(C,d0(w))=1 for these source words.
Scaling their phases to C therefore leaves denominator d0(w)>1.
The controls do not satisfy the actual ordinary-source hypothesis.

## The missing payment in a minimum rank

Suppose the ordinary source word contains both letters. Let d_i be the
least nonzero absolute coordinate among all references protecting the
adjacent pair at i. The family is nonempty: a nontrivial
equal-count change in the free block of w^3 supplies a reference for
any mixed source word. Integer coordinates give an attained minimum.
Transporting a reference to the next phase gives

\[
k_{i+1}=\gamma_i k_i,\qquad
\gamma_i=3^{266+w_{i+1}}/2^{422+w_i}.
\]

It is a candidate for the next pair only if it also follows the next
unprotected input. The positive numbers
B_i=d_(i+1)/(gamma_i*d_i) satisfy exactly

\[
\prod_i B_i=Q(w)/P(w)>1.
\]

Thus some reference change must be paid; contraction of gamma alone
cannot give a strict rank. The exhibited controls show that minimizing
over every reference does not remove this obligation. They do not
exclude another actual-C selection rule that pays the changes.
