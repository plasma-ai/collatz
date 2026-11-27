---
name: theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_proof
title: Proof of a dyadic joint-hit criterion for P5
desc: |
  L1016: an infinite positive depth-{2,3} unit-gap orbit must meet the
  joint finite-window predicate in every sufficiently large dyadic band.
  Cofinal empty bands suffice for exclusion; no all-scale count is proved.
tags: []
sources: []
created: 2026-10-24T21:23:56Z
updated: 2026-10-24T21:23:56Z
---

# Proof of a dyadic joint-hit criterion for P5

***

Use the conventions of [[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|the statement]].

Writing `lambda_d=3^d/2^(d+1)` gives

```text
z_(j+1)=lambda_(d_j)z_j+1/2,
lambda_2=9/8, lambda_3=27/16.                         (1)
```

Every anchor is at least four. Thus successive anchors strictly
increase, tend to infinity, and have ratio at most
`27/16+1/8<2`. A strictly increasing unbounded sequence with
successive ratio less than two meets every sufficiently large interval
`[2^b,2^(b+1))`: the first crossing of its lower boundary cannot
jump over the upper boundary.

Let `J_j=sum_(i<j)(d_i+1)`, `K_j=sum_(i<j)d_i` and
`P_j=3^K_j/2^J_j`. Iterating (1) gives

```text
z_j=P_j(z_0+sigma_j),
sigma_j=(1/2)sum_(i=1)^j P_i^(-1),     0<=sigma_j<4,
3^K_j/(2z_j)=2^J_j/[2(z_0+sigma_j)] -> infinity.      (2)
```

The bound four follows from `P_i>=(9/8)^i`. Suppose z_j is in
`[X,2X)`. Minimality of K_b gives `3^K_b<=6X<=6z_j`. Equation (2)
therefore implies K_j>=K_b at every sufficiently late anchor. Its
actual past supplies the required inverse window; its infinite P5
future supplies the forward window and endpoint. Its band is counted
by N_b, proving eventual hits.

Solving (1) backward gives exactly
`z_prev=2^d(2z-1)/3^d`. If it is integral, its quotient by 2^d is
odd, so its depth is exactly d. Positivity at least four ensures it
is an allowed anchor. This justifies the backward definition with no
unspecified divisibility condition.

If infinitely many N_b vanish, eventual hits are impossible. Likewise,
eventual hits imply `sum_(b=3)^B N_b>=B-O(1)`, ruling out a
sublinear sum. This completes the conditional consumer. ∎
