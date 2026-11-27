---
name: theory/spine_potential/paid_excursion/L9006_primitive_rank_price_consumer/_proof
desc: "Proof of L9006."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:13:00Z
---

# theory/spine_potential/paid_excursion/L9006_primitive_rank_price_consumer/_proof

***

Put theta=log(3/2)/log q<1. By [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|the record inequality]]
and the assumed rank price,

    lambda_u<=(3/2)^D(x_u)<=[C(x_u+1)]^theta
                  =[C Gamma_u lambda_u]^theta.

Dividing by the positive lambda_u^theta and taking the positive
power 1/(1-theta) gives lambda_u<=(C Gamma_u)^r. Every Gamma_u
belongs to the same original orbit; no smaller predecessor replaces
that original in the price. On an infinite coefficient survivor,
L8999 gives finite Gamma_infinity and lambda_u tending to infinity.
The displayed uniform bound contradicts this. L6001 then excludes
all divergent positive orbits by its survivor-suffix implication.

For q=8/5, r=log(3/2)/log(16/15). Without the finite-Gamma
survivor premise, the elementary bound Gamma_u<=m+1+u gives only
lambda_u<=[C(m+1+u)]^r. This does not supply the smaller clock
exponent in L8995 or L8996. Native five requires q>5/2 instead;
q=8/5 cannot give the same consumer there.
