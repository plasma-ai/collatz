---
name: theory/g1_tower/L12387_complete_block_phase/_proof
desc: Full coefficient elimination and orthogonal projection retain the strengthened old order and integral correction phase.
tags: []
sources: []
created: '2026-10-29T19:50:00Z'
updated: '2026-10-29T19:50:00Z'
---

# theory/g1_tower/L12387_complete_block_phase/_proof

***

Use [S]_<h for the terms of degree less than h in a formal series S.
The remainder of any grade-(n+s) contact is forced to be [QF]_<n+s.
Writing Q=P+z^s q gives exactly

    R=[PF]_<n+s+z^s[qF]_<n.

The remaining contact equations are the coefficients of QF at degrees
n+s through N+r-1. At degree m+s they are

    sum_(i=0)^n q_i c_(m-i) = -sum_(j=0)^(s-1) p_j c_(m+s-j).

These are precisely Aq=-Bp. Integral solvability for q is equivalent
to p belonging to J_s. If p=0, contact also forces the first s
coefficients of R to vanish, and dividing both polynomials by z^s
gives exactly K(n,N+r-s). Multiplication by z^s gives the inverse
on this kernel. This proves exactness with the strengthened old order.

For r=s, let h_i Z be the leading-coefficient image of K(n+i,N+i).
The first coordinate of J_s has image h_s Z; its kernel is the jet
image of length s-1 from the preceding diagonal lattice. Induction on
s gives [Z^s:J_s]=product_(i=1)^s h_i if all h_i>0. When some h_i=0,
the full-rank index assertion is not made. Even a unit jet index contains
no coefficient-height estimate for an integral solution of Aq=-Bp.

Now fix an affine contact class U0+L, including every imposed binary,
ternary and jet condition. Let T have the images of a Z-basis of L as
rows. Since the embedding is injective, G=T T^t is positive definite.
The vector e_perp=e-alpha T is orthogonal to every row of T. For any
z in Z^rank L, Pythagoras gives

    ||e-zT||^2 = ||e_perp||^2+(alpha-z)G(alpha-z)^t.

The positive definite form has a minimum on the integer lattice.
Changing U0 by a member of L changes alpha by an integer vector and
leaves e_perp unchanged. Thus alpha modulo Z^rank L is the exact
integral phase of this affine class, independent of its chosen lift.
For rank zero the formula means simply ||e||^2.

Nearest-plane rounding in the row basis successively reduces the
Gram--Schmidt coordinates to absolute value at most one half. It bounds
the second summand by sum ||b_i*||^2/4. It does not remove e_perp.
When a fixed jet lowers the correction rank, discarding e_perp would
be an incorrect extension of the full-rank rounding estimate.

For the price assertion, take

    Phi(U)=(wc coeff_g(U), wi I_g(U)/d0),

where coeff_g retains all 2g+1 coefficient slots and I_g is the
complete integral image at the original source. The known odd positive
integer d0 divides both image entries throughout the affine class;
the same holds for its homogeneous differences. Cauchy--Schwarz on
the two blocks of an exact minimizer gives the stated coefficient bound
and ||I_g(U)||_1/d0<=B, where B=floor sqrt(2delta^2/wi^2). The image
is nonzero by the nonzero-value hypothesis, so B>=1.

Write its complete image gcd as 2^e g_o with g_o odd. With H the
primitive image height,

    e+bit_length(H)=bit_length(||I_g(U)||_1/g_o)
                    <=bit_length(||I_g(U)||_1/d0)<=bit_length(B).

Subtracting from the exact raw value valuation V proves the margin
bound. Full polynomial gcd division is a separate operation; actual
primitive image price is invariant, but a prescribed common valuation
floor must be justified again after division. When wi=0, the same
phase identity still applies to a coefficient metric but gives no image
price bound.

For a transported prefix the image and all coefficients must be those
of the original pair. The construction cannot replace the old source
with the later source. The retained finite checks use the full mixed
classes and compare exact minima only before formal coefficient division.
They do not optimize primitive price, l1 norm, other classes or all jets.
