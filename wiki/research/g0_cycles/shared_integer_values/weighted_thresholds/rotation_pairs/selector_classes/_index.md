---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes
desc: Two unbounded pair-selector classes and the remaining small-gcd integer closure problem.
tags: []
sources: []
created: '2026-10-29T23:48:52Z'
updated: 2026-10-29T23:55:35Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes/evidence/_index|evidence/]]: Exact finite reductions and scoped diagnostic checks.

***

[[theory/g0_cycles/L10346_sparse_pair_selector_classes/_index|The class theorem]] supplies a subunit pair on every positive primitive unit rational word above one with at most three descent letters, or with an at-most-three-cut comparison whose displacement gcd exceeds three. Its proof uses the actual same vertices at adjacent block boundaries. An integer cycle cannot have such a pair.

[[theory/g0_cycles/L10345_three_disagreement_pair_selector/_index|The unrestricted pair choice on mu<=3]] remains open. Any counterexample must have at least four descent letters, and every comparison with at most three differing cuts must have displacement gcd at most three. The word (3,1,1,1,3,1,1,2,2,1) has four descents and mu=3, with all fourteen minimum pairs having gcd one or two; its pair (5,2) has core ratio 467/6487. It illustrates the residual domain, not a counterexample.

The deterministic small-gcd first test has 741 qualified d=2 words and 1209 qualified d=3 words, all passing. The coprime-shift sample has 1122 qualified words, all passing. These samples prove no uniform theorem. The [[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/selector_classes/evidence/_index|evidence]] distinguishes them from the complete finite remainder used in the class proof.

## Flatness and actual integer intervals

For A=(1,1,2,2,2) and B=(1,2,1,2,2), the block string 1110101011010011, with 0=A and 1=B, gives a primitive K=80,E=128 unit rational cycle above one, all sixteen records flat at depth seven, and mu=6. A retained 32-block example has mu=14. Thus rational flatness alone does not supply mu<=3.

Nevertheless every cyclic concatenation of A and B is excluded as an ordinary integer cycle: its common boundary rows are 256z'=243z+C with C in {283,319}. Cyclic minima and maxima put every boundary in [283/13,319/13]. Its only odd integer is 23, but 13*23=299 is neither allowed translation. No bounded-mu premise is needed. A covering construction for all flat integer words is still missing.

## Anchored integrality is not a method classification

The primitive word 11111221121212122122222221221212222122211 has K=41,E=65, D=420491770248316829 and numerator gcd one. Its vertices are greater than 278 and less than 8603, with sorted gaps greater than 19. Each individual value lies in Z_2 and Z_3. Yet phase zero has residue 12991 modulo 16384; neither it nor its previous representative -3393 lies in the actual whole-cycle interval. A finite power-of-two condition coupled to the real interval rejects integer occupancy without factoring D.

The exact identity gcd_i(N_i)=D characterizes integer closure, since the shared rows imply gcd_i(N_i)|D and D|N_0 propagates. It does not classify every way to prove nonintegrality. Independent residue realizability and joint anchored occupancy are different premises. The full ordinary inputs F and S_min remain open.
