---
name: theory/g1_tower/L3835_bank_elimination_price/_proof
desc: Proof and scope of L3835.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:30:00Z
---

# theory/g1_tower/L3835_bank_elimination_price/_proof

***

All logarithms are base two. For a nonzero integer zero relation x,
let g be its full gcd, H=max_i |x_i/g|, W=product_i out_q(x_i/g), and
Phi=log(H/W), where out_q removes factors two and q. We write R=H/W.
Nondegenerate means that no nonempty proper subsum vanishes.

## Exact price

The gcd is odd because Y is odd; moreover delta<=b. Directly,

    H=M/(q^delta d),
    W=out_q(Y) out_q(Y') out_q(Q)/d^3.

Substitute |Q|=2^a q^b out_q(Q) and
M=2^K|Q|2^eta. This proves the asserted identity. Every term apart
from the two displayed outside costs is nonnegative, giving

    Phi >= K-log out_q(Y)-log out_q(Y').               (1)

All three coordinates are nonzero and sum to zero, so the relation
is nondegenerate. The case Q=0 is excluded; it is literal normalization.

## Fixed-dimensional consequence

The only external premise is the already retained
[[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2,
page 228, display (14)]], at its published, fixed-dimensional strength.
Its source card records claims checked and proof unverified. Specialize to
K=Q and S=T={infinity,2,q}. From a primitive nondegenerate zero relation
of a fixed number k of coordinates, omit a nonmaximal coordinate. The
remaining coordinates still have gcd one, have ordinary maximum H, and
have no nonempty vanishing subsum. Their product of maximum 2-adic and
q-adic norms is one. The theorem's left side is exactly W, including
the outside factor of their sum. Hence, for every epsilon>0,

    Phi <= epsilon log H + C_(q,k)(epsilon).          (F)

The constant depends on the fixed dimension, q and epsilon only. There
is no assertion of a numerical constant, an effective onset, or a bound
uniform in growing dimension.

Combining (F) at k=3 with (1) proves the one-comparison price. For the
accumulated statement, fix epsilon first and sum it:

    sum log out_q(Y_i') >= N-sum log out_q(Y_i)
                              -epsilon sum log H_i-j C_q(epsilon).

Divide by N, take the limit inferior, then let epsilon decrease to zero.
This order is essential; no constant is used uniformly in j.

## Same-bank application and its limits

For two phase choices of the same odd U at the same cut K,
q^P U+Y and q^(P-h)U+Y' are divisible by 2^K. Eliminating U gives
the exact relation in the statement. Its quotient retains sign -sign(Q),
dyadic level K+v2(Q), q phase vq(Q), and dependence on that original U.
A smooth common multiplier leaves its primitive norm unchanged, but
cannot turn repeated copies into independent contributions to another row.

For independent least local corrections, |Y_i|<2^K_i,
|Y_i'|<=2^(K_i-1), and phase drops h_i<=D_i imply
log H_i<=K_i+log2(q)h_i+1. Thus a linear total local phase supplies
the summed-height hypothesis. An arbitrary joint re-expression does not.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/residue_boundaries|maximum-height counterfamily]]
shows that max_i log H_i=O(N) cannot replace the sum. Negative tolls
and q=5 obey the same exact algebra; the positive H1 lower margin is
an additional input, not a conclusion of this claim.
