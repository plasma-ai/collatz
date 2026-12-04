---
name: theory/models_computation/L9728_conditional_flat_pq_exclusion/sector_consequence
title: "Conditional non-flat shape bound"
desc: "The stronger uniform sector assertion gives a conditional excursion lower bound, without excluding arbitrary spread."
tags: []
sources: []
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# Conditional non-flat shape bound

***

For this paragraph only, assume the **uniform sector assertion** in
L2921, which is stronger information than just its final minimum bound.
Write p for the number of P letters. The minimum z>=10 and

    (243/256)^4*(21871/20480)^3<1

show from the product that p<4q/3. The sector coordinates are
N=2p+3q and c=p+q, with 0<c<N/2, and N<6q. In particular N is
**not** bounded by 3q. The assumed bound gives

    Delta >2^(-18433)*(6q)^(-14/3).

Combining this with (M2) yields

    t0 <2^20739*3^(-3/8)*q^(21/4) <2^20739*q^(21/4),
    X/t0 >2^(-20739)*q^(15/4).                     (M3)

The constants and the sector change are checked exactly. (M3) refines
the shape of a possible non-flat source; it is not an exclusion of
arbitrary spread. In particular neither N_Q(t)'s upper bound nor (M2)
forces many cuts close to the global minimum. A cycle could make a
large excursion. Claiming a period bound from (M2) without another
source input would be a gap, not a consequence of multiscale counting.

[[theory/models_computation/L9730_multiscale_q_input_bound/_index|L9730 supplies the unconditional multiscale estimates (M1) and (M2)]]. The uniform-sector premise is the explicit assertion in [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]], not merely its minimum-bound corollary. Its standing is unchanged.
