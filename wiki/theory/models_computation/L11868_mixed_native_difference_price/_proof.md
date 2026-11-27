---
name: theory/models_computation/L11868_mixed_native_difference_price/_proof
desc: "Nonnegative mixtures of finite-difference orders give an original-source price after a weighted positivity threshold, with every start shift and coefficient charged; proof."
tags: []
sources: []
created: 2026-10-29T14:06:49Z
updated: 2026-10-29T14:06:49Z
---

# theory/models_computation/L11868_mixed_native_difference_price/_proof

***

**Standing.** Author-recorded, with no independent verification.

All polynomials have finite support. The degree of a nonnegative
mixture of x^j(x-1)^q is its largest generator degree, since every
generator has positive leading coefficient. Thus the stated endpoint
also includes every term needed by the displayed decomposition.

Let b be the constant filtered output and put

    A_i=sum_j c_j g_(u+i+j),       Z_i=A_i+b.

For 0<=i<=m the native recurrence gives
8A_(i+1)=9A_i+b and hence 8Z_(i+1)=9Z_i. All these states are
integers. Coprimality of eight and nine gives 8^(m+1)|Z_0.
For 0<=i<=m there is also the exact identity

    Z_i=8 sum_(q,j) (p_q)_j Delta^q K_(u+i+j).

The identity and error bound of
[[theory/models_computation/L11867_sharp_native_difference_threshold/_index|L11867]]
therefore give

    Z_0>=8(M K_u-E)>0.

This removes the exact affine-root exception. Divisibility now implies
Z_0>=8^(m+1), rather than merely a congruence with a possible zero state.

The same native equation gives g_n+1<=r^n(g_0+1), whence
K_n<=(g_n+1)/8<=r^n(g_0+1)/8. Applying the upper error bound yields

    Z_0<=sum_(q,j) 8^(1-q)(p_q)_j(K_(u+j)+T_q)
        <=C r^u(g_0+1)+8E.

Combining the two bounds proves the claimed original-source price.
The denominator contains the complete coefficient height and the shift
r^u; neither is normalized away.

To identify the root, write g_(u+j)=r^j h+b_j with h=g_u and
0<=b_j<=r^j-1. Then K_(u+j)=r^j h/8+beta_j with
0<=beta_j<=(r^j)/8. Substitution in the exact difference identity
shows Z_0=C h+B and

    -8E<=B<=C+8E.

Thus -B/C<=8E/C. Since p_q(1)<=p_q(r), T_q<=T_Q and C>0,
E/C<=T_Q. When Z_0>0 the exact unrounded source bound is
(8^(m+1)-B)/C, which is at most 8^(m+1)/C+8T_Q.
This is an upper bound on prices from this certificate class, not on
all arithmetic lower bounds.

For a pure order c=(x-1)^q p the sharper consequence is

    g_0>=r^(-u)(8^(m+q+1)/p(r)-8T_q p(1)/p(r))-1,

under K_u>T_q. Replacing p(1)/p(r) by one gives a valid weaker bound.
For maximum order one, a representation with positive order-zero mass
has E/M<1. Every positive native K_u is at least one, so this useful
subclass needs no additional source-size exception.

The binary alphabet is a real restriction. On the unrestricted native
system e_n in {0,...,7}, K_n=ceil(g_n/8) is still nondecreasing,
the remainder bound is 7T_q and g_n+7<=r^n(g_0+7). The same proof
gives K_u>7E/M and

    g_0>=r^(-u)(8^(m+1)-56E)/C-7.

Every positive integer has an infinite unrestricted tape. In particular
the retained source 166 survives all qualified test prices. No universal
coverage conclusion can be drawn from the divisibility identity alone.
