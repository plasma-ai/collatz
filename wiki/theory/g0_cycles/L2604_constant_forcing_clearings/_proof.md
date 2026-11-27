---
name: theory/g0_cycles/L2604_constant_forcing_clearings/_proof
desc: Primitive integer constant-forcing solutions on one fixed affine word are its reduced unit numerator vector.
tags: []
sources: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:35:00Z
---

# theory/g0_cycles/L2604_constant_forcing_clearings/_proof

***

The determinant is nonzero because 2^(sum e_i) differs from m^K.
Thus A*Y=c*1 forces Y=c*y=c*z/q. If Y is integral, q divides each
c*z_i. Bezout applied to gcd(q,z_all)=1 gives q dividing c. Writing
c=kq gives Y=kz, and taking the joint gcd gives exactly k. Conversely
every positive k supplies those rows, so this describes all clearings.

If q is invertible modulo M, c=1 modulo M says k=q^(-1) modulo M.
Therefore kz and z/q have the same residue at each actual vertex. Positive
scaling preserves their order, including the same edge incidences.

For M=12d, all admissible k are odd and differ by multiples of M. The
ordered adjacent rank excesses are (k*z_min-3)/2 and
k*(z_next-z_prev)/2-1. Each increases without bound because z_min and
every ordered difference are positive. Their residues modulo 6d stay
fixed when k increases by M. Eventually every excess exceeds its residue,
which is exactly the original rank-floor condition. This argument does
not change the unit rational solution itself.

The conclusion explains the precise limit of a common-divisor supplier:
on a fixed word it recovers only the existing denominator q. Requiring
primitive joint content removes k but does not exclude q=1 modulo M.
The literal counterexamples in
[[theory/g0_cycles/L2605_primitive_central_exclusion/_index|L2605]] show that
the latter congruence can coexist with nonzero central tails.

For comparison, put D=2^E-3^K and q=D/g. If E>=3, then
v2(D-1)=v2(3^K+1), which is one for even K and two for odd K. Thus a
dyadic d>=2 with q=1 modulo 12d requires g>1 and g=D modulo 12d.
This necessary congruence is not an exclusion of that cancellation.

The proof uses ordinary integer divisibility of one shared numerator
vector. It applies to other multipliers and signs where its positive
solution hypotheses hold and therefore proves no cycle exclusion.
