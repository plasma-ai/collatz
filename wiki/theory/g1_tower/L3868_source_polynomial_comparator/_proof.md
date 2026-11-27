---
name: theory/g1_tower/L3868_source_polynomial_comparator/_proof
desc: Binomial expansion retains all endpoint powers, and the same nonzero integer satisfies both valuation and ordinary-height bounds.
tags: []
sources: []
created: 2026-10-28T05:10:46Z
updated: 2026-10-28T05:10:46Z
---

# theory/g1_tower/L3868_source_polynomial_comparator/_proof

The complete normalized carry identity gives
F-sigma*E=-sigma*q^h*u. Expand

    sum_j p_j(F-sigma*E)^j
      =sum_j p_j F^j
       +sum_(l=1..d) E^l*(-sigma)^l
          sum_(j>=l) binom(j,l)p_j F^(j-l).

The left side is sum_j b_j*u^j, giving the stated exact identity.
No endpoint power or residual coefficient is discarded. Since q and v are
odd, v2(E)=K; all displayed contribution valuations are therefore exact.
The valuation of their sum is at least their minimum, and equals that
minimum if it occurs once. This last condition proves nonvanishing for any
odd endpoint satisfying the same complete prefix.

Multiplication by D and division by the full gcd G gives integer primitive
coefficients a_j. It shifts every valuation by v2(D)-v2(G), proving the
stated V. For u>=1,

    |sum a_j*u^j|<=M*sum_(j=0..d)u^j<=M*(u+1)^d,

because all binomial coefficients in (u+1)^d are at least one. A nonzero
ordinary integer divisible by 2^V has absolute value at least 2^V, also
when V is negative. Both bounds concern the same polynomial at the same
fixed positive integer. Its coefficients can depend on the complete word,
but its source cannot change between prefixes in an infinite application.

In the finite construction, rational polynomials P_j(X) are chosen first
and p_j=P_j(z). Every power of the complete carry F_N(X) is retained in R,
even above the cancellation window. Canceling initial formal coefficients
therefore changes the exact residual rather than deleting it. Clearing only
the formal polynomial denominators would be insufficient: D clears the
evaluated b_j.

The algebra holds in the negative-toll chart y=x-1 and the multiplier-five
chart y=3x+1. The latter still requires its bank congruences modulo three.
Actual control cycles may make an arbitrary form zero, so divisibility alone
is not used as a nonvanishing certificate. These controls explain why the
comparator is not an unconditional convergence theorem.
