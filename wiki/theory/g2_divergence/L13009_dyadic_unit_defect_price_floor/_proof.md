---
name: theory/g2_divergence/L13009_dyadic_unit_defect_price_floor/_proof
title: "Proof of L13009"
desc: "Complete author-recorded proof of L13009, with the finite and source-conditioned scopes separated."
tags: []
sources: []
created: 2026-10-30T12:18:36Z
updated: 2026-10-30T12:18:36Z
---

# Proof of L13009

***

The congruence2^a=1 modulo3^b implies that a is even. Write a=2h.
Elementary lifting gives

    v3(2^a-1)=v3(4^h-1)=1+v3(h).

Thus3^(b-1) divides h and a>=2*3^(b-1). The complete nonnative price is v,
so rho=v/2^a=(1-2^(-a))/3^b. Since a>=2 and3^b<=3a/2,

    rho>=(3/4)/(3a/2)=1/(2a).

The height bound implies a<=1+4log_2 X. A reciprocal logarithm eventually
exceeds every fixed B X^(-delta), proving the conclusion. The argument is a
specific order calculation for2 and3, not a blanket restriction on all
source-supported blocks or on the native-five map.
