---
name: theory/models_computation/sparse_transport/L5163_exponent_ladder_certificates/_proof
title: "Proof: exact exponent-ladder certificates and their boundary"
desc: "Same-unit smaller states have literal class certificates when both affine itineraries coincide; unrestricted ladder production is convergence-equivalent."
tags: []
sources: []
created: 2026-10-26T19:30:00Z
updated: 2026-10-26T19:30:00Z
---

# Proof: exact exponent-ladder certificates and their boundary

***

The residue of X0 modulo 2^(m-e0), and that of Y0 modulo
2^(m-ek), are fixed by the class of Z. Inductively, parity words of
those lengths are fixed: changing a starting integer by 2^M times
an integer changes its r-th iterate by 3^(odd count)2^(M-r)
times that integer. The affine expressions F_i and G_l are therefore
literal on the entire positive class. Their equality proves an actual
integer meeting. If it is even, continue to the common odd value; if
it is odd, continue through its burst. The finite fibers of L5150
then give a common Q state.

Equality of the coefficients of Z reads

\[
\frac{3^{q_x}}{2^{e_0+i}}
=\frac{3^{q_y-k}}{2^{e_k+l}}.
\]

Unique factorization gives the two matching conditions. At Z=-1,
X0=-1 has only odd letters and e0=1. A class certificate containing
this point would therefore force q_y=i+k and e_k+l=i+1. Hence
q_y=l+e_k-1+k>l, impossible. The dyadic point is used solely to
exclude a class identity; it is not a positive source or an orbit
counterexample.

Suppose now every core state merges with a lower same-unit state.
Use strong induction on H. At j=1 and H>1, H=1 mod 4 and
T^2(H)=(3H+1)/4<H, so its canonical state has smaller height.
For a B state, L5150 merges it with (j-1,v). For a core state use
the assumed (j-k,v). Each smaller state terminates by induction,
and the merger gives termination of the original state. The base is
o=(1,1). Every positive integer reaches an odd number whose canonical
state has no larger height, so all positive integers terminate.
Conversely, if all terminate then every such pair meets at o. This
proves the unrestricted equivalence, without a claim that all such
mergers match slopes or fit one bounded catalogue.

If the two Q prefixes have lengths A,B before their common state,
then, with the absorber killed,

\[
\delta_x-\delta_y=(I-L)
\left(\sum_{s<A}L^s\delta_x-\sum_{s<B}L^s\delta_y\right),
\qquad \|k\|_1\le A+B.
\]

This is the transport interface. In the old scale one may choose the
largest integer c with (9/8)^c<=2^k if A+B<=8c, and still test the
original label's stored record. The eighth-power guard permits the
same rule with charge 8c. No cost bound is asserted for arbitrary
mergers.

The proof uses positivity for height induction and literal integer
words for every certificate. The analogous production assumption is
false at nontrivial cycle minima in the 3x-1 and 5x+1 controls, so
this conditional equivalence supplies no decay estimate for them.
