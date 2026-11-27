---
name: theory/g1_tower/L11696_modular_source_image/deflation
desc: |
  Common evaluated roots can be divided out without losing the full native price.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11696_modular_source_image/deflation

***

All symbols are those of the [coefficient proof](_proof.md), with
m=3r, n=2r, d=16 and s=m+d+2. In this page H_0 denotes the full
clearing exponent h of that proof. The same complete prefix of
L=m+n+1 rows is used throughout.

## One deflation

Suppose Q(z)=P(z)=0, with Q nonzero and P=[QF]_(<=M), initially M=m.
Write Q=(1-X/z)R. If H=RF, then

    P=(1-X/z)[H]_(<=M-1)+[X^M]H X^M.

Evaluation at z shows [X^M]H=0. Therefore division removes the same
factor from P, and the new pair is (R,[RF]_(<=M-1)).

After any preceding deflations the coefficients still satisfy
q_j in 2^(mj) 3^(-h_j) Z. For 0<=j<deg-bound(Q), the two expressions

    R_j=sum_(k<=j) q_k z^(-(j-k))
       =-sum_(k>j) q_k z^(k-j)

give complementary divisibility information. The first has ternary
denominator at most 3^h_j, since h_k<=h_j for k<=j<=n, and introduces
no other odd prime. The second has binary order at least mj+s. Hence
R'=2^(-s)R has exactly the same allowed coefficient profile:

    R'_j in 2^(mj)3^(-h_j) Z.

If W(Q)=sum |q_j|z^j, summing the first formula gives

    W(R') <= deg-bound(Q) * 2^(-s) W(Q).

Write g_k=[X^k]QF and h_k=[X^k]RF. Since h_M=0,

    h_k z^k=sum_(ell=M+1)^k g_ell z^ell,  k>=M+1.

Thus all new tail coefficients, including the zero coefficient at M,
have evaluated binary order at least E_current-s after scaling R by
2^(-s). This is a statement about every coefficient, not just the value
of the total residual.

## Iteration and the complete price

Iterate only while both evaluated entries vanish. At most n deflations
are possible, since the nonzero polynomial then becomes constant. After t
steps, the polynomial degree is at most n-t, the truncation degree is m-t,
the coefficient profile remains 2^(mj)3^(-h_j)Z, the precision is

    E_t=E-t s,

and

    W_t <= [n!/(n-t)!] 2^(-ts) W_0.

A complete ternary clearing exponent for the new P is

    H_t = [(m-t)(m-t-1)+(n-t)(n+3t+1)]/2
          +(d+1)(m-t)+B_(m-t).

Indeed for k<=m-t and j<=min(k,n-t), the affine part of the denominator
exponent is increasing in k; at k=m-t it is increasing for j<=n-t.
The perturbation B_(k-j) is at most B_(m-t). The same H_t also clears
3^d Q. Its exact saving relative to the old bound is

    H_0-H_t=t(m-n+d+1)+t^2+B_m-B_(m-t).

The native endpoint is unchanged. Every new coefficient is still
2-integral, so its endpoint residual has order at least K_L>=E>=E_t.
The new carry residual has order at least E_t. Clearing the full 3^H_t,
then removing the entire integer content, gives the same primitive refund
inequality as M7. Its potential gain is at least

    E_t-alpha(H_t+d)-log2 W_t
      >= E-alpha(H_0+d)-log2 W_0
          +alpha(H_0-H_t)-log2[n!/(n-t)!].

The last correction is nonnegative for r>=1,d=16, because
H_0-H_t>=t(r+18) and log2[n!/(n-t)!]<=t log2(2r)<t(r+18).
Consequently the nonzero evaluated pair retains at least the entire
formal height gain M8. No common content, native endpoint or carry
residual is omitted.


## Finite scope and the remaining root

The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/evidence/_index|exact evidence]] retains common-root
coefficient vectors at r=2,4,8,16. Each requires one division. The
replay verifies the initial zero image, the initial module and tail
conditions, each division, the denominator saving, full primitive
content, and both residuals on one source fixed across all four orders.

The final certified margins are approximately 8.880049, 19.123714,
61.977374 and 185.975218 bits. These are diagnostic decimal renderings
of exact integer and rational computations. Every finite resulting pair
also passes a nonroot guard, but no such guard is asserted uniformly.
A primitive pair (1,-u_0) can survive polynomial deflation when Q(z)
is nonzero. The theorem therefore claims a nonzero pair only.
