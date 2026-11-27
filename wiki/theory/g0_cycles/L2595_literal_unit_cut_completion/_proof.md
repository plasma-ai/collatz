---
name: theory/g0_cycles/L2595_literal_unit_cut_completion/_proof
desc: Balanced literal-row constants, complementary strict cuts, and the exact offset and zero-input boundaries.
tags: []
sources: []
created: 2026-10-27T16:42:13Z
updated: 2026-10-27T16:42:13Z
---

# theory/g0_cycles/L2595_literal_unit_cut_completion/_proof

***

All exponent-one rows strictly increase a value above one. All rows
with exponent at least two strictly decrease it, since
(3*y+1)/4<y for y>1. Closure therefore requires both types.

For a more general row system put

    R_i(X)=2^e_i*X_(i+1)-m*X_i,       R_i(y)=d.

If 2^a<m<2^b are two row labels, then

    J=(2^b-m)*R_i+(m-2^a)*R_j

has coefficient sum zero, because
(2^b-m)(2^a-m)+(m-2^a)(2^b-m)=0. Its value is
(2^b-2^a)*d. Specializing m=3,d=1,a=1 gives exactly J and L
in the statement. If two row supports meet, the shared vertex has
the same coefficient contribution and value in both occurrences;
cancelling coordinates does not alter the identity.

Multiplying a balanced integer form by L, and subtracting it from
M*J, preserves balance and integer coefficients. The hypotheses give

    0<L*F(y)<L*M,
    0<M*J(y)-L*F(y)=L*M-L*F(y)<L*M.

On an integer unit realization, M divides F(X) and J(X)=L, so
L*M divides both resulting values. Their positive constant sum is
incompatible with both values vanishing. If F(y)=0 the second
value is exactly L*M and is not strictly small. This equality
cannot be discarded.

For offset d the same row combination gives J(y)=L*d. On an
offset-q integer clearing of a unit rational source, both cut values
scale by q while the proposed integer modulus L*M is unchanged.
Thus the nonzero cleared values, being divisible by L*M, no longer
lie in its strict window. The negative-unit controls change the
constant's sign. Multiplier five requires its own straddling labels
and coefficients; the generic row identity survives, without a
nonzero-small-cut supplier. The trivial unit cycle has no straddling
pair. None of these controls is excluded by the conditional theorem.
