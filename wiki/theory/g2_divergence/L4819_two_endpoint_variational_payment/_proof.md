---
name: theory/g2_divergence/L4819_two_endpoint_variational_payment/_proof
title: "Proof of L4819"
desc: "Author proof of L4819: A bounded endpoint perturbation changes a quadratic variational minimum by a summable scale error, paying both original orbit endpoints once at each cut."
tags: []
sources: []
created: 2026-10-27T17:05:33Z
updated: 2026-10-27T17:05:33Z
---

# Proof of L4819

***

All norms and inner products use normalized Haar measure. The strictly positive quadratic form gives a unique minimizer in V. If q minimizes the Q functional, its normal equation with test vector q gives

    E = ||q||_2^2 + lambda||Qq||_2^2
      = Re <1,q> = 1-beta_V(Q,lambda) <= 1.

Set U=||q||_2 and W=sqrt(lambda)||Qq||_2. Thus U^2+W^2<=1. Using the same q as a trial for P and the pointwise bound on P-Q,

    beta_V(P,lambda)-beta_V(Q,lambda)
      <= 4 sqrt(lambda) UW + 4 lambda U^2
      <= 2 sqrt(lambda)+4 lambda.

Interchanging P and Q proves the absolute bound. Both minima lie in [0,1], since the zero trial has cost 1, so the bound can also be capped by 1. No normalization of q by an unproved pointwise estimate is used.

For lambda_r=4^(-r), the cap contributes 1 at r=0 and r=1. The sum over r>=2 is

    sum_(r>=2) (2*2^(-r)+4*4^(-r)) = 1+1/3.

The total is 10/3. For the original history the exact forcing identity gives |F_N-Q_N|<=2, including the initial and terminal monomials with their time phases. Applying the perturbation bound in each unchanged trial space and summing proves the comparison of finite sums.

L4807 supplies

    M_N <= log(4) sum_(r<J)v_(N,r)+N4^(-J).

Substitution proves the stated mass estimate. Multiplying Q_N by s^(-1) changes no norm, so the same minimum can be evaluated with L F_N. Neither the shallow support nor its coefficients may be rebuilt from that shifted sequence.

This pays the endpoints once per final cut. A difference of two upper bounds for mass is not an upper bound for the mass increment: for that purpose an upper bound at the later cut must be paired with a certified lower bound at the earlier cut.
