---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/retuning
desc: "A complete peak allowance, its exceptional conductor residue, and exact limits of two affine repairs."
tags: []
sources: []
created: 2026-10-29T03:47:02Z
updated: 2026-10-29T03:47:02Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/retuning

***

The projected interior dictionary 121,131 has a quantitative consumer. [[theory/g0_cycles/nonlinear_supported_generation/L9125_quantitative_atom_retuning/_index|L9125 proves the exact closed retuning and its integrality condition]]. Put U=121, V=131. The map H(x)=(29x-5)/38 replaces them by 112,122, with the same total clock and all endpoints matched. Positive periodic boundaries are at least 31/5; retuned boundaries are at least 23/5. Complete prefix guards give

    M_retuned <= (29*M_source-3)/38.

Thus an ordinary intermediate target Z need only satisfy 29*M_Z-3<38*M for the original least maximum M. Its first-stage maximum may exceed M. The only possible new conductor prime in H is 19. It is paid automatically if 19 does not divide the full conductor, otherwise exactly by boundary residue 10 modulo 19. Counts r,s are resonant precisely when r+2*s=0 modulo 18. The source-ordinary and resonance conditions are separate; coefficient arithmetic alone cannot discard the latter.

## A high rational resonance counterexample

Take the atom word (UV^3)^9 UV^4, of clock (123,195). Its normalized minimum is above 600 and its phase-zero value is

    81769184484203080430607070094309584518551388381748592769853
    /89343988705463338396339999415894487161526400641594538439.

Its reduced denominator d is coprime to 19, but this value is 4 modulo 19, not 10. The retuned class is 19*d/29: a numerator cancellation removes 29 while the new factor 19 remains. Its rational complete maximum still decreases. This refutes the implication from height and local 19-integrality to the required residue. It is a rational/native control, not an ordinary unit-offset countercycle.

## Common maps on two-atom blocks

Require one increasing affine map H(x)=lambda*x+b to retune all UU,UV,VU,VV by length-six literal words of their unchanged clocks. The UU and VV choices have respectively 21 and 126 possibilities. For each of the 2646 pairs, solve C_target=lambda*C_source+b*D_source and decode the mixed blocks. There are exactly 18 accepted maps. Only three have coefficient denominators involving no primes except two and three:

    (2*x-1)/3, x, (3*x+1)/2.

These are source rotations and supply no smaller complete maximum. This is a complete classification of this two-atom common-map model, not of longer groupings or source-specific cancellation of other denominators.

## Two boundary maps with changed clocks

Allow H_U=lambda*x+b_U and H_V=2^h*lambda*x+b_V. An edge a to b has target length three and exponent sum A_a+h_a-h_b, with h_U=0,h_V=h. The positive-exponent requirement forces -2<=h<=1. Thus the charge range is exhaustive for this model.

For each charge enumerate the literal targets on UU,VV,UV,VU. Three exact linear equations solve lambda,b_U,b_V; check the fourth carry by exact decoding. There are 74 accepted positive maps and 12 whose coefficient denominators use only two and three. All 12 are the following four rows and their first two global target rotations. Each base row's four target words begins 11, so moving their common first letter, or both such letters, across every boundary really is one global rotation of a closed concatenation.

| h | H_U | H_V | UU,VV,UV,VU targets |
|---|---|---|---|
| -2 | (49x+61)/24 | (49x+61)/96 | 112,113,114,111 |
| -1 | (9x+5)/8 | (9x+5)/16 | 112,113,113,112 |
| 0 | (2x-1)/3 | (2x-1)/3 | 112,113,112,113 |
| 1 | (7x-13)/16 | (7x-13)/8 | 112,113,111,114 |

The h=0 triple gives source rotations by -1,0,1 odd steps; the h=-1 triple gives rotations by 2,3,4. For the other rows take the largest source atom boundary X in a hypothetical ordinary nontrivial source, so X>=17. A positive closed source has boundaries at least 31/5, U expands, and V contracts above that threshold. The current atom at X must be V and its predecessor U. Every source interior phase is at most the first phase after a largest boundary; the complete source maximum is (3X+1)/2.

For h=1 the target phase after the common first two letters at X exceeds that maximum by (15X-93)/32>0. For h=-2 use the predecessor U boundary, x=(16X-23)/27; its target phase after the common first two letters exceeds the same maximum by (11X+23)/9>0. Rotating the complete target leaves its maximum unchanged. Hence these 12 universally paid maps either rotate the source or increase its maximum. Source-dependent value cancellation in the remaining 62 maps, extra boundary states, nonlinear scalar resets and longer target blocks are outside this classification.

## Closed assembly with the quantitative allowance

Use the held binary source w=F^3 E F^2 E with E=12211121122 and F=1222. Its clock is (42,67) and normalized minimum exceeds 17. A length-three partition has fourteen atoms; the matching U,V words have three U and eleven V, hence 364 possibilities. Exact peak arithmetic accepts 238 at the raw source bound and 350 after the retuning stage. This is the enlarged target domain supplied by the consumer.

A restricted proposal search transports one initial vector of 42 positive phase weights through all fourteen boundaries. It imposes 28 linear equations, uses floating linear programming only to propose a support, and would reconstruct every proposed solution over the rationals. No positive proposal is obtained for the 350 composed-peak candidates. On source (12122)^3 there are five target words and none meets the composed peak. These are numerical non-discoveries in the fixed-weight model, not exact infeasibility certificates and not an exclusion of scalar resets or changing positive weights.

The optional producer preserves this first test. The next open construction is a variable-weight cyclic selection on actual integer source fibers with literal membership, simultaneous conductor payment, periodic nontriviality and complete quantitative peaks. The local lattice lemmas, interior projected targets and retuning allowance each supply a precise ingredient; none proves the required global selection.
