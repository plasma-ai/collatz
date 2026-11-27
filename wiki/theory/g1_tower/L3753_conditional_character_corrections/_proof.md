---
name: theory/g1_tower/L3753_conditional_character_corrections/_proof
title: Conditional factors and the full old weight
desc: Circle and finite-root conditional laws give the signed term; centered old-variable tilting preserves normalization and has an exact convex complete price.
tags: []
sources: []
created: 2026-10-28T19:54:03Z
updated: 2026-10-28T19:54:03Z
---

# Conditional factors and the full old weight

Use normalized Haar measure on time and all prime circles. Only finitely
many characters occur in a finite graph. Write D_L=1+w+...+w^(L-1).
The original first-head factor has modulus one and does not affect any
mass or boundary energy.

## Pointwise factorization

Set W=1+|B|^2 and U=|P|^2. The larger root Lambda of

    lambda^2-(W+U)lambda+(W-1)U=0

is the expression in the statement. With q=conjugate(B)P/Lambda,

    1+|B+eta P|^2=Lambda |1+q eta|^2.                 (1)

The polynomial at lambda=W has value -U. Thus Lambda>=W, strictly
when U>0. The positive discriminant also gives |q|<1; alternatively
the left side of (1) is at least one for all eta, precluding |q|=1.
Write delta=log(Lambda/W)>=0.

For t=|P|<=L and x=|B|,

    |q|/(1+|q|^2)=xt/(1+x^2+t^2)
                  <=t/(2 sqrt(1+t^2)).

The last step is the elementary inequality
1+x^2+t^2>=2x sqrt(1+t^2). The function rho/(1+rho^2) increases on
[0,1], so solving its quadratic bound gives

    |q|<=t/(sqrt(1+t^2)+1)<=rho_L.

## Conditional root law

Condition on the sigma field of the old character lattice Gamma. The
conditional j-th moment of eta is zero unless eta^j belongs to Gamma;
in that case it is that old character. One proof projects Fourier
characters onto the closed span of Gamma. Equivalently, restrict eta
to the compact subgroup on which all old characters equal one. Its image
is the circle or a finite group of roots of unity. Conditional Haar
measure is uniform on the corresponding coset.

If no positive power is old, the conditional law is uniform on the
circle. Jensen and |q|<1 give conditional mean zero for
log|1+q eta|. If m is the minimal positive power and zeta=eta^m,
the conditional law is uniform on the m roots of zeta. The identity

    product_(eta^m=zeta)(1+q eta)=1-(-q)^m zeta

then proves

    E(log W_new|Gamma)=log Lambda+kappa,
    kappa=(2/m)log|1-(-q)^m zeta|.                    (2)

Set kappa=0 in the circle case. The bound in the statement follows from
|log|1-z||<=-log(1-|z|)<=|z|/(1-|z|), with |z|<=rho_L^m.

For K=Lambda exp(kappa), g=log(K/W) and gbar=integral g, (2) gives

    integral log W_new-integral log W=gbar
                  =integral delta+integral kappa.     (3)

Finite order does not fix a favorable sign. In particular, when m=1
the new head is old measurable, K=W_new and the fibre has one point.

## Normalization and the literal old weight

For a finite graph, W>=1. Since |P|<=L, both W_new/W and its reciprocal
are at most C_L=2(1+L^2), by applying the squared triangle inequality
in each direction. Consequently |g|<=log C_L. The conditional geometric
mean K lies between W/C_L and C_L W; thus K/W_new is also bounded
above and below. All factors below have integrable logarithms and keep
finite energy for any fixed real theta.

Start with an old-character measurable S>0 with integrable logarithm,
integral log S>=0 and E=integral S W<infinity. The conditional factor
S_cond=S K/W_new has exactly the same integrated logarithm as S, by
(2), and its full energy is integral S K. For an independent head this
is at least E because K=Lambda>=W. For m=1 it is simply the old weight.
Thus this factor alone is not a free return payment.

Now include old-variable redistribution:

    S_new=S(K/W_new) exp[-theta(g-gbar)].              (4)

Both added logarithmic terms have global mean zero. With dnu=S W/E,
the complete energy satisfies

    E_new/E=exp(theta gbar) E_nu exp((1-theta)g).       (5)

The logarithm is convex. Differentiation is justified by bounded g; its
first derivative is gbar minus the tilted mean of g and its second is
the tilted variance. No nonnegative constraint on theta is needed.
At theta=1, (5) is exp(gbar). Iterating this particular choice yields

    S_J=exp(M_J-M_1) S_1 W_1/W_J,
    E_J=exp(M_J-M_1) E_1.

This is an exact accounting identity, not an upper bound: the unresolved
mass is paid in the normalization. An optimized theta may improve a
finite inefficient weight, but no cumulative rate follows from convexity.

## Time-outer realization and scope

For each prime parameter take the time outer function with boundary modulus
squared S_new. Integrability of log S_new and S_new gives a Hardy
function h, with

    integral log h(0,chi)=(1/2)integral log S_new>=0,
    ||h||^2+||h Z_new||^2=integral S_new W_new.

The finite graph is bounded, so the product lies in the same Hardy space.
Alternatively the mass implication needs no factorization: Jensen directly
gives integral log W_new<=log integral S_new W_new. A cofinal bound
therefore invokes
[[theory/g1_tower/L3752_shifted_character_consumer/_index|the shifted integer-orbit consumer]].

The construction keeps all block, shallow and terminal rows. All characters
come from the same original source, and a,c remain in w and the heads.
The statement allows the known periodic multipliers of positive signed and
quinary cycles. It supplies no estimate forcing a cumulative favorable
signed contribution in the ternary H1 setting. The proof is author-recorded.
