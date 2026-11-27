---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/transport
title: Signed transport with retained word precision
desc: |
  A negative complete-block credit and unique optima refute two local repairs; keeping actual image precision gives an exact nonnegative law.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Signed transport with retained word precision

***

This construction uses the
[[theory/g1_tower/L3483_evaluation_fiber_quotient/_index|full simultaneous coefficient fiber]],
the [[theory/g1_tower/L3487_integer_root_free_envelope/_index|global signed optimizer]],
and one fixed word residue alpha. It concerns actual integer images,
not just rational slopes or independently corrected scalar equations.
The unbounded H1 gain sought in the
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/signed_values/_index|whole-target sketch]]
remains open.

## Exact step and a failed universal block assertion

Let Gamma_j be the evaluated image of the complete integer coefficient
kernel at (L_j,M_j), with lower order T_j. Optimize the root-free ratio
2^T_j*gcd(a,b)_odd/(|a|+|b|) over that image. Odd saturation is used only
to find its exact optimum: multiply its selected vector by the odd
image index to give an actual integer coefficient preimage before use.
Ties use the least positive first coordinate, with (0,2^nu) when the
minimum canonical radius is 2^nu.

When the degree increases by one, first scale the old pair by 3. For
u equal to that scaled pair, let k be the least positive integer with
k u in the new actual image. If its HNF has rows (a,b) and (0,d), then

    k=ad/gcd(ad,u_1 d,a u_2-b u_1).

The exact paid credit is T_(j+1)-T_j-v2(k), and the transported
primitive ratio is the old ratio times 2 to that credit. Reoptimization
cannot reduce it. This charges the actual shared fiber through the full
integer kernel; an image update is never inferred from two scalar gcds.

The tested words concatenate

    1^(4s) 0 followed by a filler of length ell_s=2(3s-ceil(sqrt(s))).

For the basic word the filler is (10)^(ell_s/2). More generally partition
it into six-bit cells whose last bit is zero, with each other bit free,
and finish any remainder with 10 pairs. These substitutions preserve
block length and bound filler depths by five. The next main anchor
satisfies

    3d_(s+1)-2ell_s=12+4ceil(sqrt(s))>15.

Thus no filler location can be pd. A pd location in the main run at
remaining depth a must satisfy 5a>=10+4ceil(sqrt(s)). Main depths grow
linearly and anchor times quadratically, so every discounted future
maximum is finite and attained; the displayed lower bound tends to
infinity. These are formal H1 words, with no integer realizer asserted.

At a block's first odd index M use L=floor((M+9)/3). As M increases by
one, first raise L to floor((M+10)/3) if needed, then add the next
residual equation. Every release rebuilds the full kernel and every
window step retains its shared zero-evaluation fiber.

For the original blocks 5,6,7, all 156 operations are reconstructed.
The signed paid credits are 8,9,4 and their total gains, including
reoptimization, are respectively about 16.89816,23.00004,28.40362 bits.
All 48 independent two-symbol fillings using cells 101010 and 110110
in blocks 5 and 6 have positive signed block credit (2501 updates).
All 32 repeated six-bit cells in block 5 also have positive credit,
ranging from 6 to 12.

**Counterexample.** In basic block 8, with the repeated cell 101010,
(L,M) goes from (63,180) to (80,233) in 70 operations. Its signed paid
credit is -3, while direction renewal contributes about 31.001589767
bits, leaving total gain about 28.001589767. Therefore positive paid
credit in every full block is false. The exact allowed diamond count
is one at all 71 image minima, up to simultaneous sign. Choosing another
tied minimizing ray cannot repair this block.

## Retaining verified precision

Assume each actual full image has odd saturation
Gamma_j^odd=Lambda_(v_j)(alpha), with common coordinate factor one.
This is checked in the stated tests; it is not claimed at every
arbitrary-H1 exact cutoff. Put r_j=max_(i<=j)v_i and retain the congruence

    E(k)_1 alpha+E(k)_2=0 mod 2^r_j

in the actual coefficient kernel. Its augmented image is exactly
Gamma_j intersect Lambda_(r_j)(alpha). Since the latter congruence is
dyadic and r_j>=v_j, its odd saturation is Lambda_(r_j)(alpha).
Multiplying a canonical vector by the original image's odd index places
it in the actual image and preserves the retained congruence.

For an old actual vector u, scaled by 3 on degree increase, let
k_image be its exact membership multiplier into the new full Gamma.
The additional congruence has multiplier

    k_order=2^max(0,r_new-v2(u_1 alpha+u_2)),
    k=lcm(k_image,k_order).

For an exact zero residual take k_order=1. Finite evidence uses enough
prefix precision to determine every nonzero valuation and fails if it
cannot. The set of membership multipliers and the set of congruence
multipliers are the ideals generated by k_image and k_order, so their
intersection has generator k. This is the least shared multiplier.

After localization at two, new-image membership is precisely the
congruence at v_new. The old vector already has order at least r_old,
and r_new>=max(r_old,v_new). Hence

    v2(k)<=r_new-r_old.

Every retained-precision credit r_new-r_old-v2(k) is nonnegative.
Its optimized primitive ratio is C_(r_j)(alpha), so exact direction
renewal also has factor at least one. This is a nonnegative law under
the canonical-image hypothesis, not strict or cofinal growth.

In block 8, the coefficient lower order is 221 initially and 287 finally;
the actual common image order is 239 initially and 314 finally. Charging
only the latter raises the total credit from -3 to 6. Retaining its
largest verified value through every release and reoptimizing raises
credit to 18, with total gain about 37.001589767 bits. This uses the
same word, kernels and hypothetical original integer bank.

All 32 repeated-cell block-5 cases and basic block 8 pass the retained
operation: 1339 exact full-image/congruence checks. Block-5 retained
credits range from 11 to 19, and total gains from about 15.018271 to
28.346801 bits. The checker computes exact rational ratios; these
rounded logarithms are only displays.

## Controls and the unresolved estimate

The actual cyclic banks N=2,4,16,4,2 for (p,e,x0) respectively
(3,1,1),(3,-1,5),(3,-1,17),(5,1,1),(5,-1,1), and the positive seed
x0=6 with N=7, have zero total paid credit on the tested precision
schedule and retain C_nu<=N. The seed-seven affine root is not removed.

The two live missing inputs are a general canonical-image selection
with a paid coefficient lift, and an estimate forcing unbounded total
retained credit plus renewal on arbitrary H1. Weighted images provide
a canonical alternative without the exact-cutoff hypothesis, but their
increasing precision alone also stays bounded at an integer alpha.
The [[theory/g1_tower/L3489_quadratic_linear_image_map/_index|linear image map]]
gives a separate coefficient-norm formulation; the minimum lift cost
of these signed vectors in that norm is not bounded here.
