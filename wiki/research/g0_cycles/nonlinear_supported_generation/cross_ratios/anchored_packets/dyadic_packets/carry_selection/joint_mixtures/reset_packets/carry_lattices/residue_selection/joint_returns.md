---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/joint_returns
desc: "Source minima repair one residue; joint count forcing leaves a concrete modulo 175 selector test."
tags: []
sources: []
created: 2026-10-29T06:54:05Z
updated: 2026-10-29T06:54:05Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/reset_packets/carry_lattices/residue_selection/joint_returns

***

Put U=22221111,V=222211,W=2222111111 and B_t=2222 1^t. The two run substitutions and their joint count forcing are proved in [[theory/g0_cycles/nonlinear_supported_generation/L9128_two_prime_run_descent/_index|L9128]].

## Source minima repair a lost hypothesis

Every actual source state is at least 17. Since the fourth phase is(81x+175)/256, each block boundary satisfies x>=4177/81. The map

    H0(x)=(30749x+24035)/46080

gives literal replacements U->13112211,V->311122,W->1221221111, pays boundary0 modulo 5, and has complete strict prefix guards at that source floor. It satisfies P4<H0<x and H0>1. The ordinary closure and positive full-period occupation argument of L9127 therefore applies. The exact three-type cover input retains additional maps for residues1,3,4. Together these give four actual boundary residues on arbitrary U,V,W parses.

For an ordinary literal prefix w with sum A, the initial integer satisfies

    x=(2^A-C_w)*(3^length(w))^(-1) modulo2^(A+1).

Indeed the ending state is odd, so3^n*x+C_w=2^A modulo2^(A+1); the congruence conversely gives the exact prefix valuations. The least positive residues for U,V,W are7681 modulo8192,1537 modulo2048,7681 modulo32768. All three realize their exact prefixes with every phase at least 17. This is an ordinary integer constraint, not a property supplied by normalized native examples.

The complete eventual panel in [[theory/g0_cycles/nonlinear_supported_generation/L9129_common_map_joint_residue_barrier/_index|L9129]] shows why indefinitely raising these floors cannot repair the remaining joint residue within one fixed common map. It does not rule out source-dependent finite windows.

## A changed internal clock can help

The common map H=(8791x+20905)/23040 accepts U,V and the whole macro W^2, paying residue0 modulo 5. Its W^2 target is11111111251111111411. At the internal W cut the target exponent sum is15 and the source sum14; the intermediate map is(8791x-2135)/46080. The full macro has complete source-prefix guards even though the first W alone does not. The retained evidence checks the entire macro. This explains why local-cut failures cannot classify whole-packet selection. The source-floor repair above already covers residue0 without pairing W's; changing internal clocks remains an available mechanism for the unresolved residue.

## Joint native inputs and a successful prime switch

The exact asset native_sources.json contains three complete source words, their U,V,W parses and reduced rational anchors. Their counts are

| U,V,W counts | N,K | Normalized minimum | Boundary residues modulo 5,7 |
|---|---|---|---|
| 57,187,28 | 272,385 | >207 | 2,6 |
| 58,192,29 | 279,395 | >249 | 2,6 |
| 61,196,29 | 286,405 | >244 | 2,3 |

Each class k is greater than 1 and prime to 35. Multiplying normalized states by k gives one exact native3x+k integer cycle. These are diagnostic controls, never ordinary countercycles. On the first two, H7=(17x-4)/21 gives closed positive native targets with complete peak ratios approximately0.910886 and0.910882. Thus prime choice can remove an obstruction encountered with prime5 alone.

The third source has boundary52 modulo 175 and pays none of the 707 eventual common maps. It satisfies K=0 modulo15 and K=5N modulo 25. Those count conditions are necessary for a surviving least-maximum ordinary U,V,W source: L9128 forces3|K, while its modulo 125 identity at r=2 gives K/5=N modulo 5. Such a surviving source must use all three types. The U,V and W,V sublanguages have complete residue suppliers, while any source using only U,W strictly expands at its positive boundaries. No theorem forces the native joint input to have ordinary class1.

## Two exact first tests of coarsening

The source count forcing motivates groups that act identically modulo 25 or175. The following are finite affine models, not classifications of all return groups.

For modulus25 use expanding group WU and contracting groups V^5,UV^3,VUV^2,V^2UV,V^3U. For each q=25*2^s*3^j,0<=s<=12,j=0,1, test H=(a*x+b)/q with0<a<q, -2<=b/q<=4, primitive coefficients, a a5-unit, and paid residue2 modulo 5. All five lifts modulo 25 are included. Dyadic and ternary carry congruences are solved before literal decoding. Positivity H(x)>1 is required at the smallest of the exact ordinary-prefix source floors. Those floors are

    129703425,496159280981505,5415166983681,
    8052930635265,6762789987841,1379048482305.

There are7372800 candidates,2079 literal first targets and12 literal pairs. None has a complete affine source-prefix guard on both groups. The exact 12 pairs are retained and rechecked without rerunning discovery. Here a complete guard means one fixed affine source prefix per target phase, with nonnegative slope difference and strict margin at the corresponding floor. Failure of this sufficient guard does not classify arbitrary nonlocal source comparisons.

For modulus175 use expanding group(WU)^3 and contracting groups(UV^3)^3,V^15. They each have15 pairs of ones and act identically modulo 175. Test q=175*2^s*3^j with the same bounds, primitive coefficients and paid residue52 modulo 175, again with the exact ordinary-prefix floors. All8847360 candidates fail even the first literal target. This is an exact failure of that coefficient box and those groups; it does not rule out source-forced joint return selection in general.

The optional evidence producer reconstructs both complete finite searches. The ordinary-prefix floors and the12 accepted literal pairs are also checked by the fast entry point. These experiments are not premises of the unbounded supplier theorems.

## Next link

Construct a cyclic literal selector on the actual source's joint175-return groups, allowing the boundary map or internal clock to change and guarding peaks by the actual neighboring source blocks. The whole source has such a modular return, but a proper bounded parse is unproved. An ordinary class1 obstruction to the bad residue would also resolve this restricted language; none follows from the native inputs or a density statement. Source coverage outside this run language remains a further gap. The two-prime substitutions and changed-clock macro are first-tested ingredients, not a universal selection theorem.
