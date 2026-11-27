---
name: theory/g0_cycles/L2612_cyclic_interval_noncentral_exclusion/_proof
desc: An ordinary positive-unit cycle cannot have a noncentral dependence of its full cyclic interval residuals.
tags: []
sources: []
created: 2026-10-28T02:23:43Z
updated: 2026-10-28T02:23:43Z
---

# theory/g0_cycles/L2612_cyclic_interval_noncentral_exclusion/_proof

***

## Inputs and the missing arithmetic restriction

[[theory/g0_cycles/L2606_joint_rank_residuals/_index|L2606 supplies the noncentral normal forms]];
[[theory/g0_cycles/L2607_cyclic_interval_loss_scale/_index|L2607 supplies their cyclic-interval restrictions and the unit cut and height bounds]].
Keep their entire connected-cycle hypotheses. Write increasing vertices
x_j=3+2j+2*sum_(l<=j)a_l, N=x_0, M=x_(K-1), and W=M-N. In particular,

    2a_j <= j-1+sum_(l<j)a_l  (j>0),       16M >= 27N+23.       (CUT, HEIGHT)

No vertex is divisible by three. Consequently a_j+a_(j+1)>=1 for
1<=j<K-1: otherwise three consecutive odd integers would all be vertices.
Every run of m adjacent-gap indices therefore has sum at least floor(m/2).
Index zero is the minimum excess and is not an adjacent-gap index.

The normal forms have nonnegative integral backgrounds. N1 is one active
d*beta at index j, beta>=4, background sum<=2d-1. N- is one active d*n,
n>=3, background sum<=d-1. N2 has total active multiplicity two, each
unit d*beta with beta>=4, background sum<=d-1. In N0, S=3d+t,
0<=t<d, there are exactly two entries exceeding d+t, and each cyclic run
between them has sum<=t. These are restrictions on complete residual
dependence, not assumed descriptions of arbitrary profiles.

## All active positions except the minimum

Removing one adjacent active index leaves two runs with total length K-2,
whose floor-half bounds sum to at least (K-4)/2. Removing two leaves
three runs and gives at least (K-6)/2. Apply these bounds to the background,
then apply CUT at the first or second active position as appropriate:

| Form and active positions | Run consequence | CUT or HEIGHT consequence |
| --- | --- | --- |
| N1, j>0 | K<=4d+2 | 6d<=j-2<=K-3 |
| N-, j>0 | K<=2d+2 | 5d<=j-2<=K-3 |
| N2, one at 0 and one at j>0 | K<=2d+2 | 3d<=j-2<=K-3 |
| N2, first position j>0 | K<=2d+4 | 7d<=j-2<=K-3; double mass gives 15d |
| N2, double mass at 0 | K<=2d | 18d<=4K-15 |

Each row is inconsistent for d>=1. For example, N1 at j>0 has
2a_j>=8d, while its preceding background is at most 2d-1, giving
8d<=j+2d-2. For N2 split between 0 and j, the earlier active mass
cancels one of the two masses on the left of CUT, leaving
d*beta<=j+d-2. The other entries follow by the same substitution;
the double mass at zero has N>=16d+3, M<=2K+1+4d*beta+2(d-1),
and HEIGHT yields 11d*beta<=8K+8d-30, hence the displayed inequality.

For N0 with both large positions after zero, the background is at most
d-t-2. The three-run bound yields d>=(K-2)/2+t. The background before
the first large position i lies within one intervening cyclic run and is
at most t. CUT gives 2d+2t+2<=i-1+t, hence 2d+t<=i-3<=K-5.
Together these are inconsistent. If the first large
position is zero and the second is j, the intervening run bound gives
j<=2t+2. CUT at j, using the two large entries and the total S,
gives 2t<=j-4, again inconsistent. Thus N0 is excluded.

## The two remaining minimum jumps

For N1 active at zero the adjacent gaps have total<=2d-1. Therefore

    K<=4d,  N>=8d+3,  W<=2K+4d-4.

These imply 3M+1<8N, so every actual exponent is at most two.
HEIGHT gives 16W>=11N+23>=88d+56. Combining with the width bound gives

    3W+72 <= 22K.

For N- active at zero it suffices to use the weaker n>=2. Then
K<=2d, N>=4d+3, W<=2K+2d-4. Again 3M+1<8N, and
16W>=44d+56 gives the identical density bound 3W+72<=22K.

[[theory/g0_cycles/L2613_exponent_pattern_packing/_index|L2613 now packs exact six-letter words]]:

    (3W+72)/22 <= K <= (W/2)*(3/4)^6+64.

Exact rational arithmetic gives W<=1281. HEIGHT gives
N<=floor((16*1281-23)/11)=1861, and hence M<=3142.

The executable evidence completes the remaining finite obligation:
every y=3 mod4 in [3,3142] reaches an odd iterate below itself; the
longest checked descent is 51 steps. Every y=1 mod4 above 1 descends
in one step. The check has a fail-closed step guard, accepts only actual
descent, and does not reuse a cached success report. Thus no nontrivial
cycle minimum is possible in the remaining cases.

## Scope and controls

This is a closure of the noncentral branch, not of central or zero loss.
Ordinary integrality is used in the backgrounds, run counts, residue packing
and finite minimum check. The literal +1 is used in CUT, HEIGHT and the
last descent verification. For 3x-1 HEIGHT has -23 in place of +23;
the positive cycles through 5 and 17 do not pass the +1 descent premise.
For 5x+1 the row and mod-three premise change. Offsets five and 59 change
the constant terms and cannot use this unit-specific conclusion.
