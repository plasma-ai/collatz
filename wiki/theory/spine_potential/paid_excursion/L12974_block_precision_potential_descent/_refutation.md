---
name: theory/spine_potential/paid_excursion/L12974_block_precision_potential_descent/_refutation
title: "L12974: Block precision does not pay a local potential"
desc: "Block precision does not pay a local potential."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12974: Block precision does not pay a local potential

***

For each integer r>=0 put L=19755+1492992r and

    V_0=(13*2^(L+1)-1)/243,  V_1=13,
    V_2=(13*3^L+1)/64,      V_3=(243V_2+1)/64.

The finite modular identities

    13*2^19756=244 mod2187,
    13*3^19755+1=320 mod8192,
    2^1492992=1 mod2187,  3^1492992=1 mod8192

show that these are positive odd integers, V_0=1 mod9, V_2=5 mod128,
and the next valuations are L+1,6,6. Prepend the actual prefix110 by
setting V_pre=(64V_0-1)/9 and m=4V_pre-1. The unchanged original has
word110 (1^5 0)(1^L 0)(1^5 0)(1^5 0). Its coefficient after110 is9/8,
and all subsequent block multipliers exceed1, so it is live throughout.

Choose

    t_2=32/179,
    t_1=(2/3)^L*(1+2t_2),
    t_0=(2/3)^5*(1+2t_1),
    t_pre=(2/3)^2*(1+2t_0),
    Gamma=m+1+t_pre.

Every intermediate offset and the final endpoint are strictly in the
forced window. Both initial cylinder bounds therefore remain satisfied.
Using the
[[theory/spine_potential/paid_excursion/L12971_locked_block_coordinates/_index|exact block coordinates]],
at j=1, D_1=L+1, both claimed precision tests hold and a_1=a_2=64/179.
Thus

    Psi_2-Psi_1=log_2((3^L+1/13)/64)+6kappa
      > L log_2 3-6+6kappa,

which is unbounded. The seed is fully replayed by the evidence.

D_j includes the current run length. This family begins its long block
at shortcut time9, whereas the original has L+2 binary digits. It is
not a counterexample to an actual-time restriction; that different
restriction is addressed by the late-tail construction. Neither finite
family refutes an eventual survivor-only estimate.
