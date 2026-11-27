---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/finite_controls
desc: "Exact original-word controls for packet costs, internal content creation, complete-root lifting, and sign-sensitive point heights."
tags: []
sources: []
created: 2026-10-28T21:52:00Z
updated: 2026-10-28T21:52:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/finite_controls

***

All sources and complete normalized edges are retained in
[the evidence assets](evidence/assets/words.json). The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/evidence/_index|entry point]] replays each shortcut letter from its
single original integer, including all shallow runs and endpoint phases.
Displayed logarithms in this page are approximate; all optimization,
divisibility, floor and identity checks use exact integers or rationals.

## Complete-root and packet first tests

The first eight edges of each history (one for seed seven) are used for
the exhaustive source-subset dynamic program. Every final two-group
partition is tested, with the joining bank paid in the displayed lift.

| Actual word | N | Minimum root price | Best displayed lift | Minimum active tree cost |
| --- | ---: | ---: | ---: | ---: |
| Regular deep ramp | 124 | 1059.427102 | 1070.623053 | 1070.623053 |
| Shallow burst | 119 | 231.869777 | 263.552906 | 263.552906 |
| Phase-four K6 | 477 | 473.509817 | 648.169967 | 648.169967 |
| Phase-four K8 | 932 | 929.060582 | 1275.720732 | 1275.720732 |
| Original integer 2^25-1 | 174 | 169.824658 | 169.824658 | 169.344812 |
| Seed seven | 2 | 0 | 0 | 0 |

Prices are base-two logarithms. The displayed lift is the explicit
construction of L3818, not the optimum over all two-active-node trees.
The finite inequality P_root<=V need not hold; its proved form has o(N)
on a fixed growing-clock history. Every original source and first-toll
cost remains in these numbers. Finite savings do not supply a cofinal
fractional saving on one infinite integer orbit.

The height identity is checked at all 3280 active source-subset
transitions in each eight-edge row, and at the one transition for seed
seven. This covers every possible complete source path through those
rows without enumerating all ordered set partitions. Full-history
chronological trees and geometrically spaced checkpoint trees retain
every joining-bank height as additional controls.

## An inactive addition creates usable internal content

The actual source x_0=27 with depth threshold two has first five edges

    (D,K,C)=(2,6,1),(6,5,7),(2,4,1),(3,5,1),(4,7,5),
    banks 7,1,23,13,11,7,
    2^27*7=903981141+14348907+8817984+4478976+2654208+5242880.

Every edge has D,K>=2 and C^1000<=2^(951K). Write these leaves
t_0,...,t_5. Add I=t_3+t_4=7133184 to t_0. This is inactive and yields
A=911114325. Then add B=t_1+t_2=23166891. Their full gcd is 3^4*11,
their primitive sum is 2^20, and Q=109415525. The new factor 11 divides
none of the original outside coefficients (7,1,7,1,1,5), nor t_0, nor
the final bank seven. The last packet t_5 has its own active cost Q=55;
the complete product is 6017853875. No cost is omitted.

This refutes transferring final-bank content divisibility to an internal
merge, or assuming that every consumed outside factor was already in
an original coefficient. The large controls also have fresh factors
consumed at merges with zero phase backfill; that does not assert zero
backfill for the whole completion. [[theory/g1_tower/L3820_chronological_packet_optimality/_index|The 379 counterexample]] and
[[theory/g1_tower/L3821_prefix_first_packet_optimality/_index|the stronger 4099 counterexample]]
give the exact limits of two proposed ordering simplifications.

For nested source sets I contained in J, any common outside divisor of
A_I,A_J divides their difference. If changed toll indices range from p
to q-1, then

    A_J-A_I=2^N_p 3^(S_j-S_q) H,
    0<H<=B_pq<=3^(N_q-N_p-zeta_q-1).

The last bound is the actual-word bound of L3815. This valid repair
restricts repeated content; it does not produce any favorable divisor.

## Native controls and constant charges

Seed seven gives 28=27+1, H=28, Q=1, kappa=2. Consequently the chosen
normalization forces C_2(.01)>=2-.01 log2(28). The exact repeated positive
one-cycle row 256=81+27+36+48+64 has four active nodes, H=4,Q=1 and
kappa=2 at each: the theorem constant remains linear in the clock.

The negative shortcut cycle 5,7,10,5 gives 64=81-9-8. Its two primitive
point norms have product 81, while the positive sum substitution would
give 64. The positive multiplier-five cycle 1,3,8,4,2,1 gives
1024=625+175+224, with sum-height product 1024 and outside product 49
relative to primes two and five. Its positive height account survives;
its final closing sign does not, as 3^60<2^99<5^60.

The rational source and full-toll cancellation controls are in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/endpoint_elimination|the endpoint account]]. None is treated as an
integer-orbit counterexample or as an asymptotic supplier.
