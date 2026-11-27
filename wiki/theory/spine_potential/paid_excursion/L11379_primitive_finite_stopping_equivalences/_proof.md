---
name: theory/spine_potential/paid_excursion/L11379_primitive_finite_stopping_equivalences/_proof
title: "Argument for L11379"
desc: "Polylogarithmic and subpower primitive length bounds are equivalent to their finite coefficient-stopping counterparts."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Argument for L11379

***

The published input is
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's
Proposition, p.160, equation (7)]], consumed as published with its
claims-checked, proof-not-verified source standing. With kappa=133/10,

    |h log 3-ell log 2|>=max(ell,2)^(-kappa)
    for ell>=1 and 0<=h<=ell.                         (1)

For ell>=2 take (u_0,u_1,u_2)=(0,-ell,h), so the source height is ell.
For ell=1 use log 2>1/2 and log(3/2)>1/3. Unique factorization
ensures nonzero forms. This uses the all-height 13.3 statement,
not the 7.616 companion with an unspecified threshold.

Let s=sigma(n)<infinity. Even n gives s=1. Otherwise the last step
is even and lambda_(s-1)=2lambda_s<2. The unique primitive
factorization of the live prefix of length s-1, supplied by
[[theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_index|L9017]],
has boundary coefficients no larger than lambda_(s-1). At a live time
Gamma_t<=n+1+t because every even increment is at most one.
Thus all primitive endpoints satisfy x_t+1<2(n+s+1).

If every factor has length at most Lambda>=2, (1) gives a logarithmic
coefficient at least Lambda^(-kappa) per factor. Their sum is below
log 2, so their count is below (log 2)Lambda^kappa and

    s<=1+(log 2)Lambda^(1+kappa).                     (2)

Conversely, for a primitive word ending at z,
[[theory/spine_potential/paid_excursion/L11378_primitive_new_low_decomposition/_index|L11378]]
puts every finite excursion start below (3/2)(z+1) in shifted height.
If each excursion length is at most Lambda>=2, (1) and the contraction
budget give

    number of excursions < (log(3/2))Lambda^kappa,
    L(V)<=1+(log(3/2))Lambda^(1+kappa).                (3)

For PL(K), put Lambda=max(2,A[1+log(2(n+s+1))]^K) in (2).
Write p=(1+kappa)K=143K/10. If s<=n+1, substitute
n+s+1<=2(n+1). If s>n+1, then s<=D[1+log(4s)]^p,
which allows only bounded s because s/[1+log(4s)]^p tends to
infinity. The bound is independent of n, so it is absorbed into the
constant of SL(p). This includes p=0. Formula (3) proves the reverse
implication using Lambda=max(2,B[1+log((3/2)(z+1))]^K).
If sigma(y) is finite, L(V)<sigma(y) and y<z also give the same
exponent K for that subclass.

For the subpower forward direction, at any delta>0 take
Lambda=max(2,A_delta[2(n+s+1)]^delta). Then

    s<=D_delta(n+s+1)^p, p=delta(1+kappa).            (4)

For a desired epsilon>0 choose p=min(epsilon,1/2). When s<=n+1,
(4) is the required bound. Otherwise n+s+1<2s gives
s^(1-p)<=D_delta 2^p, an absolute bound depending only on delta.
No inequality is applied to an infinite s. For the reverse implication
use (3) with excursion bounds O((z+1)^delta), and choose
delta=epsilon/(1+kappa). All excursions are finite by construction,
even if V itself starts on a hypothetical survivor.

This is a statement about all admitted primitive words. The
nonrepeating first-arrival envelope used for common endpoints has a
narrower domain and cannot be substituted without a separate argument.
Likewise a length bound is not the logarithmic run bound PR. The
proof does not derive an unchanged-source price from either growth class.
