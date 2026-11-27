---
name: theory/g1_tower/L3841_intermediate_coefficient_price/_proof
desc: Proof and scope of L3841.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T15:30:00Z
---

# theory/g1_tower/L3841_intermediate_coefficient_price/_proof

***

Here q=3. All logarithms are base two. For a nonzero integer zero relation x,
let g be its full gcd, H=max_i |x_i/g|, W=product_i out_q(x_i/g), and
Phi=log(H/W), where out_q removes factors two and q. We write R=H/W.
Nondegenerate means that no nonempty proper subsum vanishes.

The source x=2 in y=x+1 has four-step complete row
48=27+9+12, whose primitive normalization is 16=9+3+4.
The column-preserving operation of
[[theory/g1_tower/L3839_coupled_phase_transport/_index|L3839]] gives

    9+3a=3^(d+1),
    3-3a+4beta=28-3^(d+1),
    (1-beta)4=-12.

All three comparison relations are nondegenerate and primitive. For
the full row the largest absolute coordinate is 3^(d+1), and the
only nonunit outside part is 3^(d+1)-28, which is odd and prime to
three. For the inside row, L is odd and prime to three; its largest
coordinate is 3^d. For the boundary row, the largest coordinate is
3L and its outside product is L(3^(d+1)-28). Thus

    R_full=3^(d+1)/(3^(d+1)-28),
    R_inside=3^d/L,
    R_boundary=3/(3^(d+1)-28).

These identities prove the exact factor L, which tends to infinity.
It arises because the intermediate outside coefficient occurs in both
local norms but is absent from the final four-coordinate norm. This
is a real chain-rule term, not numerical cancellation between logs.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/_index|finite control replay]]
also lifts the operation from the fixed cycle prefixes x=10 for 3x-1
and x=8 for 5x+1, retaining their source charts. The positive family
already disproves a generic bounded bookkeeping term. It does not
disprove a bound on the net intermediate cost along H1, where the
actual ordered-word hypothesis supplies additional structure not used
here. That stronger input remains open.
