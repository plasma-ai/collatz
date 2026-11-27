---
name: theory/g0_cycles/L12668_equal_cell_content_compression/_proof
desc: "An admitted equal-cell block-content average with coprime denominator gives a shorter literal binary cycle. Argument and exact scope."
tags: []
sources: []
created: 2026-10-29T18:17:06Z
updated: 2026-10-29T18:17:06Z
---

# theory/g0_cycles/L12668_equal_cell_content_compression/_proof

***

Let X_i be the boundary before block i, indices modulo r. Each
block satisfies 2^a X_(i+1)=3^n X_i+rho(w_i). Summing yields

    delta Y=rho(v),   Y=(sum X_i)/r.

Positive ordinary closure implies 2^(ra)>3^(rn), hence delta>0.
The reduced denominator of Y divides r from the average formula and
delta from the content formula. Coprimality makes Y integral. Since
delta and rho(v) are odd, Y is odd.

To check literalness rather than merely affine closure, rotate v one row
at a time. If rho_i is a rotated content and e_i its first exponent,

    2^e_i rho_(i+1)=3rho_i+delta.

Because delta is odd and delta|rho_0, induction gives delta|rho_i for
every i. Each X'_i=rho_i/delta is positive and odd, so the displayed
row has exact valuation e_i. These rows close to Y and give precisely
the literal binary word v. The average Y>1. If its cycle met 1, the
ordinary orbit of 1 would force the whole cycle to equal 1; therefore
it is wholly above one. Its primitive period divides n and is below rn.

Finally delta is odd, so any power-of-two r is coprime to it. This
proves the consumer. Equal-cell compression cannot reduce the same
slope when gcd(K,A)=1: a target of slope A/K has K dividing its length.
Repeating a source word does not remove this primitive-period obstruction.
