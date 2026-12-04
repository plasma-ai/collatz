---
name: theory/models_computation/annular_gluing/L9320_uniform_bounded_comparison_height/_refutation
title: "Uniform height 128 for binary comparisons: argument"
desc: "Exact author-recorded argument with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Uniform height 128 for binary comparisons: argument

***

This universal statement is false at N=4096, d=3072. The exact word,
generator and native original are in the
[[research/models_computation/annular_gluing/coupled_payment/original_bank/evidence/_index|retained code-word evidence]].

Work in F_2[X]/f, f=X^13+X^4+X^3+X+1. Exact polynomial arithmetic
checks X^(2^13)=X modulo f and gcd(f,X^2-X)=1. Since 13 is prime,
these conditions imply irreducibility: the first excludes irreducible
factors whose degrees do not divide 13 and the second excludes degree 1.
The class alpha of X is different from 1; the prime 8191=2^13-1
therefore is its multiplicative order. The evidence checks primality by
trial division through sqrt(8191), and checks alpha^8191=1.

Let g be the product of X-alpha^j over the union of binary cyclotomic
cosets containing 1,...,128. Frobenius permutes the roots, so g is
binary; exact multiplication gives degree 832 and g(0)=1. These facts
and each of its first 128 consecutive roots are checked independently.
Define F_N=1/g modulo X^4096, choosing its binary coefficients.

Suppose A,B supplied the claimed comparison. Divide the largest common
power of 2 from B; it also divides A because A is the low-degree part
of BF_N. Reducing the resulting pair modulo 2 leaves nonzero B. Since
BF_N=A modulo X^N, multiplication by g gives B=gA modulo X^N.
But deg(gA)<=832+3072=3904<N, so B=gA exactly over F_2.

Every nonzero multiple of g of degree below 8191 has weight at least
129. Otherwise write its support as i1,...,iw, w<=128. Evaluation at
alpha,...,alpha^w gives a homogeneous linear system with matrix
((alpha^ij)^k), 1<=k,j<=w. Its determinant is a nonzero Vandermonde
determinant times the product of distinct nonzero alpha^ij. The all-one
coefficient vector cannot solve it. The reduced B from a comparison of
integer l1 height at most 128 has binary weight at most 128, contradiction.

Finally, every binary word has a compatible positive integer source:
the equation

\[
243^N y+115\sum_{i=0}^{N-1}\epsilon_i243^{N-1-i}128^i
\equiv0\pmod{128^N}
\]

fixes y modulo 128^N. Choose its least positive lift in the class
106 modulo 115. For this word y has 28679 bits, and
m=36(y+9)/115-5 is one positive odd original. The evidence replays
all 4096 digits and 20480 literal odd valuations from m. It does not
splice separately realized blocks.

The same finite body satisfies the explicit sufficient original-bank
inequality m+4+45N+8 bitlength(m)<K_SR(m). Thus this is a failure
of a uniform comparison-height supplier, not a counterexample to bank
solvency, the conjecture, larger-height comparisons, earlier windows or
a construction required only beyond an original-dependent threshold.
