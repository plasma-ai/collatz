---
name: theory/models_computation/L9615_midpoint_paid_factor_selector/_refutation
title: "Refutation of L9615"
desc: "paid-factor midpoint selection in the unit-size range."
tags: []
sources: []
created: 2026-10-29T04:57:34Z
updated: 2026-10-29T04:57:34Z
---

# Refutation of L9615

***

Take the gap vector

    a=(1,1,1,1,1,1,1,1,1,1,1,3,3,1,3,1,5).

It has (p,k)=(27,17), D=5077565=71*71515, g=71 and primitive conductor d=71515. Exact native iteration gives minimum2054309 and maximum275746364. Thus the normalized minimum exceeds28, the normalized maximum is below2^27, and p<2k. The prime gap length17 and nonconstant vector make it primitive. Every midpoint has integer positive gaps and strict rational height decrease by L9612, but none of the16 nonzero shifts pays71.

Here is an exact certificate covering every shift. Write a_i=1+2c_i, C_i=sum_(j<i)c_j and h=sum c_i=5. Modulo71 take lambda30, which satisfies3*lambda^2=2 and lambda^17*2^5=1. Put t_i=lambda^i*2^C_i, extended periodically. Expansion of the numerator gives

    S_source=3^16*sum_i t_i^2,
    S_mid,r=3^16*lambda^(-r)*2^(-C_r)*sum_i t_i*t_(i+r)

modulo71. The zero-shift correlation is0. Correlations at shifts1,...,8 are

    21,44,5,41,68,65,50,64,

and those at shifts9,...,16 are the reverse. All prefactors are units, so no target numerator is divisible by71. The evidence verifies the source conductors, every native source phase and both correlation identities directly.

This refutes the stated paid-factor rule, not its full ordinary UNIT-source specialization. The offset pays the remaining71515, and full D|S at offset1 is absent. The weighted cumulative-rounding repair does escape this exact failure: rotation2 at theta5/8 produces numerator205545923=71*2895013 and a native target maximum170993438<275746364. Its complete source-derived prefix vector and every target edge are retained as executable evidence. A successful native repair is not a universal unit theorem.
