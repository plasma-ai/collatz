---
name: theory/g1_tower/L10759_bounded_contact_defect/_proof
desc: Shifted polynomial row reduction bounds the common cross factor and exact division isolates the missing coefficient price.
tags: []
sources: []
created: 2026-10-29T00:20:00Z
updated: 2026-10-29T00:20:00Z
---

# theory/g1_tower/L10759_bounded_contact_defect/_proof

***

## The degree bound

Put delta(Q,R)=max(deg Q,deg R+1), with deg0=-infinity. Reduce
a generating set of M=sum Q[X]v_i by canceling equal leading
positions, using weights0,1 on Q,R. Each cancellation does not
increase the largest generator grade. Since M has rank two, this
gives a basis B_1,B_2 of grades delta_1,delta_2<=n with distinct
leading positions. Polynomial row reduction is over Q; it supplies
no integer coefficient-height estimate.

The predictable-degree property gives

    dim_Q M_(delta<=n)=2n+2-delta_1-delta_2.

The determinant of this basis generates the ideal of all generator
crosses. Its degree is delta_1+delta_2-1=T+deg F. Since the
displayed space contains the j independent given pairs,

    j<=2n+1-T-deg F.

Every cross is used; integer coefficient gcds affect only the
nonzero rational unit and cannot remove an actual polynomial root.

## Ensuring rank two

A rank-one rational-function line of contact pairs has a minimal
polynomial contact generator. To see this, take a coprime pair
(Q_0,R_0) generating its rational-function line. If
t_0=ord_X(Q_0G-R_0)<T, every contact multiplier contains X^(T-t_0).
If t_0>=T, including the zero residual case, no such factor is needed.
After retaining this required X factor, every polynomial contact
pair on the line is a polynomial multiple of its minimal generator.
If s is the least nonzero contact grade in the full module, the
line's grade<=n part has dimension at most n-s+1.

[[theory/g1_tower/L10758_one_flip_contact_border/_index|L10758 gives s>=c-r for the one-flip source]].
For b=r+C+1, the rank-one dimension is at most b+r+2, whereas
j=2b+2-C=b+r+3. Rank one is impossible and the common residual
degree is at most C. Dividing a pair by its entire polynomial gcd
without retaining the required X factor would invalidate this argument.

## Exact local division

Let D=BX-A, 0<A<B, gcd(A,B)=1. If a pair specializes to zero,
divide both its components by D. The quotients are integral by
Gauss's lemma, since D is primitive. Otherwise two proportional
nonzero specialized vectors admit coprime integers alpha,beta with
alpha V(w)=beta U(w), alpha!=0. Then

    W=(alpha V-beta U)/D,
    det(U,W)=alpha det(U,V)/D.

More generally replace alpha,beta by polynomials H,J with
H(w)V(w)=J(w)U(w), H(w)!=0. The same determinant formula holds
with H. D is a unit at X=0 over Q, so division preserves the full
X^T contact. The D-multiplicity of the cross drops by one. For any
polynomial P, the reverse triangle inequality gives

    ||(BX-A)P||_1>=(B-A)||P||_1.

Applied to both components, this proves the stated norm bound.
The grade decreases by one after paying max(deg H,deg J).
Common integer coefficient division can only improve this norm.

Some generator cross has D-multiplicity ord_D F. Choose its pair
and repeat the repair, dividing a zero-specializing pair whenever
necessary. After at most ord_D F divisions the specialized cross
is nonzero. Constant alpha,beta always exist, but their complete
reduced height is an unpaid input. The bound on the number of
divisions is not a bound on that height.

## Why dimension and integer saturation do not exclude the root

The full rational contact module has determinant X^T. Choose a
polynomial basis U,V and replace V by D V. Whenever these grades
fit below n, its residual gcd is exactly D, its grade<=n dimension
is 2n-T, and its intersection with integer coefficient space is
saturated as an integer lattice. Thus a degree-one actual-clock
defect is compatible with dimension kappa-1 and integer saturation.
This does not contradict a theorem about a sufficiently short
selected subspace; the example imposes no such bound.

The exact one-flip examples at (T,n)=(255,157),(1023,543) have
minimal basis grades (128,128),(512,512). The modified modules
have dimensions59,63 and common residual X-w. Their independent
short-space witnesses instead have common residual1. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/_index|finite evidence separates these constructions and their heights]].
