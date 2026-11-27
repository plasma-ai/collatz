---
name: theory/g0_cycles/shifted_gcd/L2757_higher_pair_exclusion/_proof
title: "Complete higher-level pair exclusions and a necessary amplitude"
desc: "Author-recorded argument for L2757."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:10:00Z
---

# Complete higher-level pair exclusions and a necessary amplitude

***

Write S(l,a)=(u,8^l u-a), with physical numerators 14u-5 and 14(8^l u-a)-5. A cylinder u=c modulo 2^b is parametrized by u=c+2^b z. Each path numerator is an affine integer function of z. The stored exact exponents make its constant odd and its coefficient even after every row, so the valuation is uniform on the whole cylinder. A rejecting leaf has a uniformly forbidden next exponent. A transition leaf advances both paths the same positive number of rows and records their new relation S(l',a') and parameter A u+C.

The asset `pair_levels_three_four.json` contains 24 states, 597 leaves and 30 transition leaves. For each state, the replay verifies disjoint dyadic residues with total measure one, every physical row, every rejecting valuation and every transition endpoint. Finite disjoint cylinders of total measure one cover every ordinary input. There are no uncovered leaves, capped cases or unhandled returns. The state set contains every transition target.

The high-path shadow alone rejects 54 of the 61 level-three offsets. The seven remaining offsets are 124,128,138,143,151,160,168. At level four it rejects 477 of the 487 offsets, leaving 1050,1116,1239,1256,1276,1367,1372,1402,1440,1447. All these roots occur in the closed certificate.

Every edge in a recurrent component is one of the following:

| Source | Target | New parameter |
| --- | --- | --- |
| S(1,0) | S(1,0) | 3u/2 |
| S(1,4) | S(1,4) | (243u+1045)/2048 |
| S(4,3420) | S(4,3420) | (27u+405)/512 |
| S(3,232) | S(3,232) | (243u+820)/2048 |
| S(3,232) | S(5,12583) | (81u+25130)/65536 |
| S(5,12583) | S(3,232) | (2187u+2880)/8192 |
| S(3,295) | S(3,295) | (243u+1045)/2048 |
| S(3,295) | S(4,1575) | (243u+6165)/16384 |
| S(4,1575) | S(4,1575) | (3u+5)/16 |
| S(4,1575) | S(3,295) | 3u/2 |

Assign weight two to S(4,1575), and one to every other nonzero-offset state. On every displayed nonzero-component edge s->t the replay checks 0<w_t A<w_s and w_t(A+C)<w_s. Thus w_t(Au+C)<w_s u for all ordinary u>=1. The positive integer rank strictly decreases. At S(1,0), v2(u) decreases by one. An infinite walk on this finite graph eventually stays in a recurrent component, contradicting its rank. This proves the level-three and level-four infinite-path assertions.

The asset `pair_level_five_subset.json` is a separate complete cycle-pair certificate: 59 states, 2118 leaves, nine terminal leaves and twelve recurrent edges. Its leaf replay is the same direct physical-row calculation. Terminal targets satisfy L2758. In every nonzero recurrent component the rank is the actual maximum of the two U values. On an edge the difference of source and target ranks is affine in u, with positive slope, and the replay checks positivity at the least positive u in the cylinder for which both endpoint pairs are positive. Hence it is positive on the entire allowed cylinder. The remaining component is S(2,0), with sole internal edge 3u/2 and decreasing v2(u). Its exits never return. The certificate contains exactly the 32 specified level-five roots in A.

There are 3901 strict level-five offsets. The high shadow leaves 51; 19 of those remain outside the certificate, beginning with 8048. Thus this proof does not exclude the whole fifth level. Nor does it say that all transitions decrease: the allowed transient transition (41,20832)->(17,70308) increases the maximum.

For the amplitude consequence, L2750 forces a strict crossing if gcd(K,sum k_i)>1. L2748 and the proved level-three/four result make its level at least five. Because u>=1 and a<5(8^l-1)/14,

    U_high/U_low=8^l-a/u >= 8^l-floor(5(8^l-1)/14).

This increasing expression equals 21066 at l=5. No upper bound on the cycle's amplitude or exclusion of the coprime case is asserted.

Both replays are author programs written separately from the certificate generator. This is not an independent examination. Their checks remain active under Python optimization. The finite reductions and ranks above explain how their complete finite covers prove the stated all-input assertions.
