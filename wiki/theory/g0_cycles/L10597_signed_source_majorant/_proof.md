---
name: theory/g0_cycles/L10597_signed_source_majorant/_proof
desc: "Signed mixtures of actual rotation clocks give exact rank bounds; dyadic approximation succeeds conditionally for a nonsingular source matrix."
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# theory/g0_cycles/L10597_signed_source_majorant/_proof

***

The proof of
[[theory/g0_cycles/L10595_rotation_minimum_return/_index|L10595]]
shows that bL^(-1) has strictly positive entries and that the actual
rotation states R^j_i=A_ij x_(i+j) satisfy LR^j=b A_.j.
For any rational c, linearity therefore gives

    R^c=sum_j c_j R^j=b L^(-1)(Ac).

The desired state is R^h=b L^(-1)q. Since Ac-q>=0, strict positivity
gives R^c-R^h>=0, with every coordinate strictly positive if Ac-q
is nonzero. Dividing by q_i>0 proves the bound. The argument uses
positivity of the forcing difference, not signs of the coefficients.
In particular signed c is permitted, although its forcing generally
is not a vector of powers of two and is not a literal target.

Suppose A is nonsingular. Then w=A^(-1)q exists over the rationals.
Choose dyadic vectors w_tilde approaching w. Since H^0=0, the zeroth
column of A is the all-one vector. Set

    delta=max(0,max_i(q_i-(A w_tilde)_i)),
    c=w_tilde+delta*e_0.

All entries of A and q are dyadic, so delta and c are dyadic, and
Ac>=q. Continuity gives delta->0, c->w and R^c_i/q_i->y_i for
every i. If every y_i<max x, the minimum of the finitely many positive
rank margins stays positive for all sufficiently fine rounding.
This proves the conditional approximation assertion. The finite
implementation uses nearest dyadics of precision0 through32; failure
of that finite cap is reported, not interpreted as singularity or a
universal impossibility.

For one ordinary source every R^j arises from its actual phases and
literal rows. The majorant can certify the rank of a height chosen by
the full-D constructor before its target values are evaluated. It
cannot supply an admitted height: the extra condition D | bQ C_h
and all positive target exponents remain necessary.
