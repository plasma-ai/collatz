---
name: theory/g1_tower/L10744_reset_transport_norm_two_ceiling/_proof
desc: "Complete author argument with every source, denominator, content and scope condition retained."
tags: []
sources: []
created: 2026-10-28T17:57:00Z
updated: 2026-10-28T18:27:59Z
---

# theory/g1_tower/L10744_reset_transport_norm_two_ceiling/_proof

***

Write s^2=-2. The quadratic (uU+vQ)^2+2v^2 U^2 is Norm((u+vs)U+vQ). Under the exact
reset U'=R U+Q, Q'=lambda Q, its two field coefficients become

    alpha'=(u+vs)/R,
    beta'=(v-(u+vs)/R)/lambda.                        (K)

The second coefficient is normally nonreal. Multiplying both by
conjugate(beta') and clearing all rational denominators gives

    (u' U'+v' Q')^2+2(w' U')^2,                      (L)

with a fully paid scalar and generally w' different from v'. Thus the
two-weight family is not closed under a complete reset. It cannot be
iterated as if only its two existing parameters changed.

The actual depth-one cycle supplies an exact first test: U=3X+1,Q=4,
M=1,R=3,lambda=4. The original parameters u=v=1 give
27X^2+42X+27. Formula (K) gives, after clearing,

    (u',v',w')=(0,1,2),
    8U'^2+Q'^2 = 24(27X^2+42X+27).

Both primitive polynomials are 9X^2+14X+9, with source value and norm 32.
The change of determinant from two to eight carries no new gain.

There is no alternative pair in the two-weight subfamily representing
this same primitive polynomial in U'=9X+7,Q'=16. Its leading and
middle coefficients would be 81(u^2+2v^2) and
126(u^2+2v^2)+288uv. The required ratio 14/9 forces uv=0.
For v=0 its constant-to-leading ratio is 49/81; for u=0 it is
59/27. Neither equals the required ratio one. This proves actual
failure of closure, rather than just a change in one parameterization.

The natural rational norm-two enlargement (L) is closed under such changes
of coordinates. Its unrestricted original optimum, however, is again
source-only: its supremum of primitive ratios at a positive integer M is
exactly M^2, for any original pair U=aX+b and nonzero constant Q.

For a degree-two integer polynomial with nonzero value at M,
2^v2(P(M))<=|P(M)|<=M^2||P||_1, proving the upper bound. For the lower limit write 2^T=p_T M+r_T with
0<=r_T<M and take

    G_T(X)=(p_T X+r_T)^2+2(X-M)^2.

It is strictly positive and G_T(M)=2^(2T). Its entire coefficient content
is a power of two, so primitive division preserves the ratio
2^(2T)/||G_T||_1. Furthermore

    2^(2T)/M^2 <= ||G_T||_1
      <=(2^T/M+M)^2+2(M+1)^2,

so that ratio tends to M^2. To retain the full prefix, write each linear
component of G_T as alpha U+beta Q over Q(s), multiply by conjugate(beta)
to make the Q coefficient real, and clear every denominator. This gives
(L) with exactly the same primitive original polynomial. There is no
hidden new value direction in this unrestricted enlargement.

If the transported coefficient beta is zero, the polynomial is simply
Norm(alpha) Uprime^2; its primitive part is represented directly by
uprime=1,vprime=wprime=0. Thus the conjugation step does not silently
multiply a polynomial by zero. The same case distinction applies in
the reverse coordinate change. All the scalars used when beta is
nonzero are positive rational norms, and full clearing and content
division preserve the primitive original polynomial.
