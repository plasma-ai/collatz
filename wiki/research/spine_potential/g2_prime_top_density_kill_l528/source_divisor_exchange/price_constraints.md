---
name: research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/price_constraints
title: "Price constraints and the complete finite bank"
desc: "The variable-core logarithmic lower bound and the exact continued-fraction enumeration used by the finite source searches."
tags: []
sources: []
created: 2026-10-30T00:21:54Z
updated: 2026-10-30T00:21:54Z
---

# Price constraints and the complete finite bank

***

Here is a quantitative necessary condition on a paid source-exchange edge. Let

    Omega=non6(R)non6(S)

for the reduced positive-value ratio R/S at one edge. For fixed positive
C_a,C_Y,c_Y,C_J,B and eta<1, there are positive constants c and X0 such
that every distinct pair with X>=X0,

    a,c<=C_a X^B, 0<y,y'<=C_Y X, Y>=c_Y X,
    Jstar<=C_J X^eta

satisfies

    log Omega >= c log X/(1+log log X)^2 -1.           (N4)

Natural logarithms are used in N4. Constants depend only on the declared
bounds and the fixed primes2,3. This is a necessary arithmetic condition,
not a supplier or an exclusion of an ordinary orbit. It uses the following
published inputs at their statement-level standing:

- Matveev2000 Corollary2.3, in the retained primary transcription and card
  at [[../library/matveev_2000_linear_forms/_index|the Matveev source card]]. The proof is not re-derived here.
  The primary publication record is https://www.mathnet.ru/eng/im314.
- Bugeaud--Laurent1996 Theorem3, retained at
  [[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|the primary Bugeaud--Laurent theorem statement]].
  The proof is not re-derived here; multiplicative dependence is treated
  separately below, rather than ignored.

For large X the hypotheses imply CS/H<1/2, so use the colored tuple described below. Write M=u p^i, Q=v q^j, D=M-Q, with {p,q}={2,3}, M/2<Q<M, and uvD prime to6. Its native exponents are O(1+log X) because H<=C X^(2B+1).

If the positive coordinates are M and Q, then Omega=uv. The nonzero
linear form

    Lambda=i log p-j log q+log(u/v)=log(M/Q)

has 0<Lambda<=2D/M. For u=v=1 omit the third logarithm. Otherwise use
the rational height log max(u,v), the coefficient1 and the two native
exponents in Matveev, with B-star=max(i,j,1). Its bound gives

    log(D/M)>=-C(1+log Omega)(1+log log X).

Since CS/M=Omega D/M<=C'X^(eta-1), this proves the stronger version
of N4 with the first power of1+log log X.

If the positive coordinates are M and D, then Omega=uD and the other
coordinate is Q=v q^j. From Q/M>1/2,

    Omega/(2q^j)<CS/M<Omega/q^j.                     (N5)

Moreover j=v_q(u p^i-D), with u,D coprime to6. Apply the published
p-adic bound to alpha1=p^2, alpha2=(D/u)^2 and exponents i,1. Both
are q-adic units and their squares have fixed principal-unit parameter;
the rational field constants are fixed. The target factor of
p^(2i)-(D/u)^2 has valuation j, and the other factor has nonnegative
valuation. In the independent case Theorem3 yields

    j log q<=C(1+log max(u,D))(1+log(i+2))^2.

Dependence forces D/u to be a rational power of p. Since both u,D
are p-units and coprime, u=D=1. Ordinary lifting the exponent gives
the same bound directly for p^i-1. There is no zero difference here.
Combining this bound with N5 and CS/M<=C'X^(eta-1) proves N4.
These two cases cover all four positive-value orientations.

Thus pure native rescaling at each switch, for which Omega=1, cannot
supply an eventual fixed-power saving under the polynomial leading caps.
Nor can a finite set of prime-to-six R/S parts. This is stronger than
merely saying that one stored ray expires. It does not rule out growing
relative residuals, and it makes no independent-verification claim.



## Complete colored bank

For CS/H<1/2, the native primes occupy the two largest coordinates separately;
otherwise a coordinate at least H/2 remains prime to6. With M=u p^i and
Q=v q^j the cheap inequality is

    v^2 |q^j/p^i-u/v|=uv(M-Q)/M<1/2.

The elementary continued-fraction criterion therefore puts u/v among the
principal convergents of q^j/p^i. Both native powers divide coordinates at
most H. With cap=floor(X^(3/2)), the complete price body has
H<=2 cap^2 X. Enumerating those finitely many powers and their principal
convergents covers the two positive-coordinate choices(M,Q),(M,D), each
in both orientations. The two smaller coordinates alone have sum M and
cannot be the two positive values of this same difference triple.

The implementation also enforces the necessary prototype bound
X CS^16<=2^16 M^16, derived from Y>=X/2 and Jstar^16<=X^15. Each reconstructed
row then pays its exact individual body and price. There is no guessed
residual-core cutoff. Source admission and next-cut transport are applied
to the resulting same-source rational q, not to an independently selected
tuple. Full-triple freshness means sorting(R,S,|R-S|); identifying only a
ratio with its inverse misses complementary orientations such as9/8 and9.

In the p-adic specialization above, the fields for the two rational squared
bases have D=f=1. At q=2 both squares are1 modulo8; at q=3 both are1 modulo3,
so the principal-unit parameter g=1 is fixed. Choose log A1 and log A2 at
least their rational heights and log q. The latter height is
2 log max(u,D), and b'=i/log A2+1/log A1 is O(i+1). These observations
justify the quoted quadratic logarithm factor. Multiplicative dependence
is treated separately and is never silently omitted.
