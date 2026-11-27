---
name: theory/models_computation/L7725_automatic_halving_sparse_peels/_proof
title: "An automatic halving order with sparse finite peels and full limit: proof"
desc: "Author-recorded argument with its exact domain, guards and limitations."
tags: []
sources: []
created: "2026-10-28T00:40:00Z"
updated: 2026-10-28T00:48:33Z
---

# An automatic halving order with sparse finite peels and full limit: proof

***

This is the author-recorded proof of [[theory/models_computation/L7725_automatic_halving_sparse_peels/_index|L7725]].

A synchronous binary well order of type omega squared can include every
positive halving edge, have every finite peel power saving with a fixed
exponent, and have their union equal to the whole domain. The sparse-deletion
lemma survives, but these properties alone cannot control its limit.

Write n=sum_i b_i 2^i, let p(n)=v2(n) mod 2, and define

    A(n)=sum_(i>=0) b_(2i+p(n)) 2^i,
    x R0 y iff (A(x),x) >lex (A(y),y).

The first set bit chooses one of the alternating bit tracks; A reads that
track as an ordinary positive binary integer. Every positive a occurs:
put its bits in the even positions and zero in odd positions. Each fibre
is infinite: insert arbitrary sufficiently high bits in the unused track.
Each fibre in numerical order has type omega. R0 therefore has type omega
squared, and is strict, transitive and well founded.

For even n, if v2(n) is odd then A(n/2)=A(n); if v2(n) is even then it
is at least two and A(n/2)=A(n)/2. In the first case the second coordinate
strictly decreases, and in the second the first does. Thus every literal
halving edge descends.

R0 is synchronous regular on canonical LSB-first binary words with right
padding. Read digits in blocks of two, padding a final missing bit by zero.
On each track keep the parity of the first set bit once it appears. Before
it appears all selected digits are zero. At the end of a two-bit block a
one-bit buffer selects the appropriate A digit. Compare the selected streams
by retaining their most recent nonzero difference, at their highest differing
bit. Maintain ordinary numerical comparison of the original streams likewise.
Only finitely many parity, buffer and comparison states are needed. Add the
canonical and terminal-padding guards. This constructs the needed LSB
presentation directly and does not appeal to word reversal.

For the finite-fibre peeling definition, exactly

    S_k = {n : A(n)<=k}.

A point of the least remaining A-fibre has only finitely many numerically
smaller points in that fibre. Every later fibre has infinitely many R0
successors in the least remaining fibre. Induction proves the formula.
Each S_k is regular: the selected alternating track is bounded by a fixed
integer, and a finite parity flag checks its selection.

For numbers of bit length at most H, fixing the selected parity and its
value a<=k leaves at most ceil(H/2) arbitrary bits. For X>=1 this gives

    |S_k intersect [1,X]| <= 2k*2^ceil(bitlen(X)/2) <= 4k sqrt(X).

Every finite peel has the same saving exponent 1/2. Nevertheless their
union is all positive integers, and the limit is regular. Neither limit
regularity nor a uniform exponent repairs the inference: the multiplicative
constants grow with k.

The first missing positive Collatz edge is 3->5, since A(3)=1 and A(5)=3.
The new input in the ordinal route must use the odd edges and control the
count constants, or an equivalent escape to later strata. General automatic
order structure and even-edge inclusion alone cannot supply it. This is no
refutation of a full comparison and no counterexample to C.

The signed and quinary cycles cannot all descend in R0 either. Their literal
replays locate failures. The shared executable ordinal calibration checks the finite
comparator against direct A-values on every pair through 256, all even edges
through 10000, and the count bound. These finite checks calibrate this explicit
argument, not L7724.

## Reading-direction guard

Reversing a padded convolution reverses its padding too;
arbitrary right-padded two-tape relations are not automatically invariant
under separately reversing their words. The construction above avoids that
issue. Single-word weighted series have a different, valid matrix-transpose
reversal construction. No same-state-count or two-tape reversal claim is used.

For an elementary warning example, the prefix relation is right-padded
regular, but reversing both words gives the suffix relation. Intersect its
convolutions with (1,0)* (pad,1)*. The result is exactly
(1,0)^a (pad,1)^c with c>=a, which is not regular: pumping the first run
in a word with a=c makes that inequality fail. Thus separate reversal
cannot be invoked as a general closure property for this convention.
