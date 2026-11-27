---
name: theory/g0_cycles/L2786_one_arc_transfer_conductor_bound/_proof
desc: "Two complementary arc numerators yield the exact transfer criterion and its size bound."
tags: []
sources: []
created: 2026-10-27T10:38:05Z
updated: 2026-10-27T10:49:49Z
---

# theory/g0_cycles/L2786_one_arc_transfer_conductor_bound/_proof

Only the prefixes ending between the receiver and donor change. Thus
c_new-c_old=(2^t-1)B. Source integrality means ell|c_old, so target
integrality is exactly ell/gcd(ell,B)|(2^t-1). All rotated target phases
are integral by the odd fixed-point denominator argument.

Let v=(e_1,...,e_b) have counts (r,s), and let u be its complementary
cyclic arc. The factor relating B to c_v is a power of 2 times a power
of 3, hence a unit modulo ell. Source closure on the rotation vu gives

\[
 \ell\mid 3^{K-r}c_v+2^s c_u.
\]

It follows that g=gcd(ell,c_v)=gcd(ell,c_u), and the transfer criterion
gives ell/g<=2^t-1. Since the last exponent of v is at least t+1,
each prefix term of c_v is bounded by its all-one prefix times
2^(s-r-t). Hence

\[
 c_v\le 2^{s-r-t}(3^r-2^r),\qquad
 c_u\le 2^{A-s-K+r}(3^{K-r}-2^{K-r}).
\]

Both carries are positive and divisible by g, so g^2<=c_v c_u.
Combining the inequalities, with r and K-r positive, yields

\[
 \ell^2\le(2^t-1)^2 c_v c_u
 <2^{2t}2^{A-K-t}3^K=2^{A-K+t}3^K.
\]

The proof uses one contiguous transferred interval and its complement.
Opposite residues from several disjoint intervals need not satisfy either
individual divisibility condition, so the same bound cannot be assigned
to arbitrary height profiles.

A nontrivial conductor example is forcing d=4759 and source word
(1,1,1,1,1,4,1,1,1,1,4,4), whose primitive period is 12 and maximum
71219. Rotate by four positions, transfer t=1 from exponent index 6
to index 0, and take the least rotation. The target is
(1,1,1,1,2,4,1,1,1,1,3,4), still primitive of period 12, with maximum
49835. Here ell=329 and gcd(ell,B)=329. The exact criterion admits
the move while the whole-ell order condition ell|(2^t-1) rejects it.
The shared evidence checks both complete integer orbits and the inverse.
