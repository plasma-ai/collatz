---
name: theory/g2_divergence/L4772_switched_run_target_height/_proof
title: "Proof of the switched target-height identity"
desc: "The last block gives exactly two factors of three; an invariant real centre interval gives the full height bounds."
tags: []
sources: []
created: 2026-10-27T22:00:00Z
updated: 2026-10-27T22:00:00Z
---

# Proof of the switched target-height identity

***

**Standing.** Author argument for the [statement](_index.md).

Set F_d(z)=(3^d z+2^d)/2^(d+1), Dset={z>=4:v2(z) in {2,3}}.
Write Z_N=7(3^N-1)/22 and use one fixed ordinary N throughout a certificate.
For a prefix W with affine data (T,O,E), put

    B_W=-7*3^O+22E,
    (q,e)=(1,4) for the next depth 2, and (11,8) for depth 3,
    X=7q*3^(N+O),
    Y=q B_W+22e*2^T.

Then X+Y=22*2^T(q z_W+e). The next constant-depth run of total dyadic
time m forces
v2(X+Y)>=1+T+m. All coefficients here are attached to this same source.

**Proved, author level.** At every switch after a nonempty prefix,

    v2(Y)=0,  v3(Y)=2,
    q*3^O <= kappa(Y)=Y/9 <= 9q*3^O.                 (C1)

Here kappa is the part coprime to six. This is independent of N.

Proof of the valuations: B_V is odd and prime to three for every prefix V,
including V empty. If W=V3 and the new centre is depth 2, writing t=T_V gives

    Y=9(3 B_V+8*22*2^t).

If W=V2 and the new centre is depth 3, then

    Y=9(11 B_V+12*22*2^t).

The brackets are units at three, and Y is odd. For the size, the real inverse
maps on positive centres,

    r_d(c)=(2^(d+1)c+2^d)/3^d,

preserve [8/11,4]. Hence

    8/11 <= (E+2^T e/q)/3^O <= 4,
    9 <= Y/(q*3^O) <= 81.

Dividing by nine proves (C1). This also recovers the denominator phenomenon
already recorded in L4050. It applies algebraically to both retained nonpower
controls, since their B and D are the same; their original X has its additional
ordinary core, which must still be charged.
