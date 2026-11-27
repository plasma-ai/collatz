---
name: theory/g1_tower/L3513_paid_past_congruence_pullback/_proof
title: Paid pullback of past congruences — proof
desc: Affine denominator clearing and the Newton basis give explicit norm and coefficient-content bounds.
tags: []
sources: []
created: 2026-10-27T13:47:48Z
updated: 2026-10-27T13:47:48Z
---

# Paid pullback of past congruences — proof

***

An odd step replaces the unsigned carry $C$ by $pC+2^t$;
an even step leaves it unchanged. Induction gives
$2^t x_t=p^Sx_0+eC$. Multiplication by $-e(p-2)$ gives

$$z_t=\frac{p^Sz_0-(p-2)C}{2^t}.$$

Thus both offset signs have the same affine map in the signed bank
coordinate. Every monomial of $R$ has denominator dividing $2^H$,
so $Q$ is integral. The weighted coefficient norm of $A_i$ is $B_i$.
The triangle inequality and submultiplicativity give

$$W_b(Q)\le 2^H\sum_\nu |R_\nu|\prod_i B_i^{\nu_i}
=2^H W_{\mathbf B}(R).$$

At the same integer orbit the polynomial identity also gives
$v_2(Q(z_0))\ge T+H$. Zero values are assigned only a certified lower
order; no finite exact valuation of zero is asserted.

For the odd-prime content bound, the uniform hypothesis and the fact
that $2^H$ is a $p$-adic unit give $Q(n)\in p^U\mathbb Z_p$ for
every integer $n$. In the Newton expansion

$$Q(z)=\sum_{j=0}^D \Delta^jQ(0)\binom zj,$$

each finite difference is an integer combination of values at
$0,\ldots,j$, hence is divisible by $p^U$. Since
$D!\binom zj$ has integer coefficients, every coefficient of $D!Q$
is divisible by $p^U$. Therefore

$$v_p(\operatorname{content}(Q))
\ge\max(0,U-v_p(D!)).$$

Combining this with the norm bound gives the stated paid-gain
inequality. Other odd factors of the actual content only improve it.
All content is computed after the affine substitution.

For the single-anchor refinement, write

$$A(z)=a+\frac{p^S}{2^t}z,
\qquad a=-\frac{(p-2)C}{2^t}.$$

The constant coefficient of $2^{tD}V(A(z))$ is zero modulo $p^S$
by the hypothesis on $\zeta$. Every nonconstant coefficient contains
a factor $p^S$. The denominators are powers of two, so clearing them
does not change this divisibility. This proves the refinement for
all polynomial congruences $V(\zeta)=0\pmod{p^S}$, without requiring
an exact linear factor in $V$.

## Sharpness of the factorial loss

Take $p=3$, $A(z)=(3z-1)/2$, and the primitive cubic

$$V(y)=\frac{(2y+1)(2y-2)(2y-5)}2
=4y^3-12y^2+3y+5.$$

Then

$$2^3 V(A(z))=108z(z-1)(z-2).$$

For every $z\in\mathbb Z_3$, three consecutive factors contain a
multiple of three. Thus the value is always divisible by $3^4$,
whereas its coefficient content has valuation three. The loss is
exactly $v_3(3!)=1$. Uniform value divisibility is not, in general,
the same as coefficient-content divisibility.

The theorem applies to $p=3$ and $p=5$ with either offset. It provides
no assertion that tending pd depths force a favorable norm or a
nonvanishing value. A new source can still use the word to exploit
coefficient cancellation; expressing it in the original bank is not
a prohibition on that construction.
