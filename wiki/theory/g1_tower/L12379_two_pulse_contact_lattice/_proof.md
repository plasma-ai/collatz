---
name: theory/g1_tower/L12379_two_pulse_contact_lattice/_proof
desc: Full two-pulse contact lattices and their weighted nonroot minima.
tags: []
sources: []
created: 2026-10-29T15:06:18Z
updated: 2026-10-29T15:06:18Z
---

# theory/g1_tower/L12379_two_pulse_contact_lattice/_proof

***

Write Q=sum_(i=0..d+1)q_i z^i and set R=[QF]_<d+1. The contact row at
d+1 is q_(d+1)+Aq1=0. The subsequent rows up to 2d-1 impose
q2=...=q_(d-1)=0. Thus q0,qd,q1 are arbitrary integers and the
complete pair basis is U0,Ud,V as stated. Empty ranges at d=2 cause
no additional constraint.

The row at 2d is Bq0+Aqd=0. Its primitive integer solutions are
(q0,qd)=((A/h)t,-(B/h)t), with t arbitrary. Together with free q1=s
this gives T,V. The next complete row is

    C1 q0+Bq1+Aq_(d+1)=C1(A/h)t+(B-A^2)s.

This term includes the actual following pulse C1. Its integer kernel,
computed by dividing the two row coefficients by their gcd, is the
full final lattice. If both coefficients vanish, the row adds no
constraint and T,V remain a basis.

For the image determinant, direct polynomial subtraction gives

    T_Q V_R-T_R V_Q = A(A^2-B) z^(2d+1)/h.

Multiplying its value at 2/3 by 3^(2d+2) proves the determinant formula.

The Q supports of U0,Ud,V are disjoint; so are those of T,V. Therefore
for positive weights w_i the weighted coefficient norm of an integer
combination is exactly the sum of the absolute basis coefficients times
the individual norms. Any combination with nonzero value under the
chosen functional uses at least one row whose value is nonzero. Its norm
is at least the cheapest such row, and choosing that row attains equality.
For the final rank-one kernel this statement is immediate. The zero-row
rank-two case retains the same disjoint-support argument.

On a literal source take w_i=u_(n-i) and the functional psi_n from
[[theory/g1_tower/L12378_literal_orbit_floor/_index|the exact orbit-value
identity]]. The resulting minimum is over the whole integral contact
lattice. This weighted norm is not the primitive original-image price.

A concrete family is obtained from positive odd m,m' and g>=1 satisfying

    3^d m+2^g-1=2^(g+d)m',  x0=2(2^d m-1).

There is one even step, d odd steps, g even steps, then d odd steps.
Both depths are exact. If the following even block has length r, then
A=2(2^g-1) and B=2^(g+1)(2^r-1). At d=10,g=1 the retained example
has x0=5453822, m=2663, m'=76781, A=2 and B=12. Its minimum divided
by the integral orbit floor is 7989 at N=20, 81350655/512 at N=21,
and 309155325/1024 at N=22. The corresponding primitive bit-margins
are 9,6,8. All eighteen retained cases reconstruct the full lattice.

Every example uses one actual positive integer for its prefix and value.
The family varies that integer and is not an infinite H1 source. The
minimum calculation is a local test of one weighted correction measure,
not a lower bound for every primitive image selection.
