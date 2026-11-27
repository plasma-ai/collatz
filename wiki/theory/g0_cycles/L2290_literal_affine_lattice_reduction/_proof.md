---
name: theory/g0_cycles/L2290_literal_affine_lattice_reduction/_proof
desc: "An exact partial integer map encodes a conditional rational counterexample to every zero-sum two-prime certificate."
tags: []
sources: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T21:35:00Z
---

# theory/g0_cycles/L2290_literal_affine_lattice_reduction/_proof

***

Let strip23(m) remove every factor of two and three from the positive
integer m. The hypotheses imply that d is odd, prime to three, and d<M:
equality would contradict gcd(d,M)=1. Every positive z gives the odd
integer n=2Mz-d>d. Conversely every odd n>d in the stated residue class
has this form with z a positive integer. Also gcd(n,d)=gcd(z,d).

Write a=v_2(3n+d). Reducing 2^a*n'=3n+d modulo M shows that a successor
n' is again congruent to -d exactly when 2^(a-1)=1 modulo M. Here a>=1,
and the order of two modulo 2^delta-1 is exactly delta: a smaller positive
power minus one is positive and smaller than M. Thus a=1+delta*r.

Substitute n=2Mz-d and n'=2Mz'-d in the literal row. Dividing by two and
rearranging gives

\[
 2^{\delta r+1}z'=3z+d\frac{2^{\delta r}-1}{M}.
\]

This proves the displayed formula for G. Conversely, if its value is
integral, then (3n+d)/2^(1+delta*r)=2Mz'-d is odd. The valuation is
therefore exact. Uniqueness of the valuation gives uniqueness of r;
no independently chosen congruence edge is admitted.

When r=0 the formula is 3z/2, integral exactly for even z. For r>=1,
S_r is odd. Its numerator is even only when z is odd. Since d<=M,

\[
 G(z)\le\frac12+\frac{3z-1}{2^{\delta r+1}}<z
 \qquad(\delta\ge2,\ r\ge1,\ z\ge1).
\]

The final strict inequality follows already at denominator eight,
where the right side is (3z+3)/8<z. All retained images are positive.

Suppose a retained positive cycle has gcd(z,d)=1 at its states. Then
x=n/d has reduced denominator d, lies above one, and obeys every literal
3x+1 odd row. A shortest traversal gives a primitive cycle. For any
integer coefficients b_i summing to zero,

\[
 \sum_i b_i x_i=\frac{M k}{d}\quad\text{for some integer }k,
\]

because every n_i is -d modulo M. If this value is nonzero, its norm is
strip23(M)*strip23(k)/d, at least strip23(M)/d>=1. Cancellation with d
does not change this formula, since d is prime to six. Pairs are special
zero-sum vectors. Every canonical lowbit circuit also has zero-sum odd
coefficients b_i=c_i*l_i, so it cannot supply a strict certificate.

The row-specific use of q=3,c=1 is the equality 3n+d and the residue -d,
which forces a=1 modulo delta. The norm lower bound itself is arithmetic
and control-uniform. It does not exclude the named 3x-1 or 5x+1 integer
cycles and is not an integer-cycle counterexample.
