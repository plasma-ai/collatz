---
name: theory/spine_potential/paid_excursion/L9004_primitive_predecessor_cylinder_mass/_proof
desc: "Proof of L9004."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/paid_excursion/L9004_primitive_predecessor_cylinder_mass/_proof

***

For W of length k with o odd letters, write T_W(n)=(P n+B)/Q,
P=3^o and Q=2^k. Endpoint integrality is exactly

    z=B Q^(-1) mod P,

a cylinder of mass 3^(-o). It is a ternary unit: the final odd
contribution to B is a power of two, so B is not divisible by three.
For a positive endpoint in this cylinder the reversed word has an
integer predecessor. Reversal also preserves positivity: an admitted
odd inverse (2z-1)/3 at a positive endpoint has z>=2, and even
inversion doubles a positive integer. Literal parity follows from
integer inversion, or the parity-word residue bijection. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

If such an endpoint z is an infinite coefficient survivor, its smaller
positive predecessor is also a survivor: the live word pays every
prefix before z, and multiplication by its coefficient greater than
one pays every subsequent prefix from z. Consequently a least positive
survivor, if one exists, has no live predecessor and avoids this entire
cylinder union. The measure bound below does not exclude that remaining
set of integers.

Reverse a primitive word. Its inverse coefficient products stay at
least one until the last product a=2^k/3^o enters [2/3,1).
Under fair inverse symbols, its first-passage probability is 2^(-k),
and its cylinder mass is 2^(-k)*a. The process exp(-S), where S
is log inverse product, is a nonnegative martingale because its mean
factor is ((1/2)+(3/2))/2=1. After a first inverse even step S=log2.
Bounded optional stopping, or the maximal inequality for this
nonnegative martingale, gives probability at most 1/2 of subsequently
reaching S<0. At a hit exp(S)<1. The first inverse odd step
contributes mass 1/3, and the even-first branch contributes at most
(1/2)(1/2). Thus rho<=1/3+1/4=7/12.

Every live word has a shortest suffix with coefficient greater than
one. Every proper suffix of that suffix has coefficient less than
one; multiplicative independence excludes equality. This is exactly
a primitive word. Its endpoint cylinder contains the original live
word's endpoint cylinder. Conversely a primitive word is live.
The unions therefore agree. Unit Haar measure is 2/3, leaving at
least 2/3-7/12=1/12 uncovered.

A concatenation of N primitive words has modulus 3^(sum o_W).
Summing its cylinder mass over all tuples and using nonnegative
countable additivity bounds the union by rho^N. Overlaps only reduce
the measure. This gives no lower bound on the least positive integer
in the union, nor an upper natural-density conclusion from an
infinite cylinder union. Native five has inverse-martingale mean
((1/2)+(5/2))/2=3/2, so this particular proof does not transfer.
