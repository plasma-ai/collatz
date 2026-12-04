---
name: theory/models_computation/moving_height_blocks/L9781_periodic_ternary_credit/_proof
desc: The shifted affine recurrence isolates the least ternary-valuation term in a repeated word.
tags: []
sources: []
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T22:50:00Z
---

# theory/models_computation/moving_height_blocks/L9781_periodic_ternary_credit/_proof

***

The shifted carry starts at zero and updates at a letter a by
D_next=3D+2^A(2^a-2), where A is the previous accumulated valuation.
Every added term is nonnegative. It is zero exactly for a=1, so the
terminal D is zero precisely for an all-one word.

One realization of the word gives
z+1=[3^t(n+1)+D]/2^A. Iteration of this exact affine identity proves
the stated formula for k repetitions. If D=0, division by the power of
two does not change the ternary valuation, giving its exact increase.

If D>0, the last term of the carry sum, D*2^((k-1)A), has ternary
valuation v3(D). Every other carry term has strictly larger valuation,
because t>=1. When kt+v3(n+1)>v3(D), the initial-source term also has
strictly larger valuation. There is a unique least-valuation term, so
their sum has valuation v3(D). The power-of-two denominator is a
ternary unit. This proves the second case without any cancellation
assumption at tied valuations; the strict guard avoids ties.

For a concrete unbounded obstruction to bounded credit on all expanding
words, x=2^m-1 realizes m-1 initial valuation-one edges, with
n_i=3^i 2^(m-i)-1 for 0<=i<=m-1. Thus v3(n_i+1)=i. On any
valuation-one edge n>1,

\[
\frac{\Phi(S(n))}{\Phi(n)}
=\frac{(3n+1)^2}{12n^2}<1,
\qquad \Phi(n)=\frac{n^2}{3^{v_3(n+1)}}.
\]

Indeed 3n^2-6n-1>0 for odd n>=3. Already 3 to 5 gives the ratio
25/27. Periods containing a letter at least two have the different
positive-D behavior proved above. Neither case asserts infinite
realizability by a positive integer, excludes a payer in an incoming
phase, or changes the original threshold in a multi-block selector.
