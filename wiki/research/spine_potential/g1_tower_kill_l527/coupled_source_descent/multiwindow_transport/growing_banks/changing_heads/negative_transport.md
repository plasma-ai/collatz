---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/negative_transport
desc: A negative two-run bank becomes positive across earlier deep windows, requiring replacement or mixed excess.
tags: []
sources: []
created: 2026-10-27T23:03:38Z
updated: 2026-10-27T23:03:38Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/negative_transport

***

The bank below is supplied by [[theory/g1_tower/L3910_negative_pair_bank_contraction/_index|L3910]]. Its survival and payment are separate obligations.



Try to carry the same local bank (j,b)=(3,-2) through an earlier
1^D0. The very first PE gives

    (3,-2) -> (2,2).

Every legal PO from b>=2 remains an integer >=2. Equivalently c=b-1
is now a positive integer and obeys

    c'=(2^(a+1)*c-1)/3.

Let P be the total padding over D such odd steps. Since the starting c=1
and the final c is a positive integer, the exact affine composition gives

    2^(D+P)/3^D>1,   j=2+P,
    2^j>4*(3/2)^D.

If pure odd excess k pays the original price, positivity of b requires
2^j*(2/3)^k<1. Hence (3/2)^(k-D)>4 and k>=D+4. Full integrality
then makes U a positive multiple of 2^k, so U>=2^k>7*2^D. Therefore
every branch of this transported bank, not just the cheapest padding path,
fails pure-excess descent at Y=7*2^D. The literal padding-one survivor is
(D+2,2). Mixed excess and replacement banks are not ruled out.

A useful stronger sign observation applies to the cone in
[[theory/g1_tower/L3909_deep_block_odd_budget_barrier/_index|the deep-block cone proof]]. Start a negative integer offset b with j>=0 and
b>=1-2^j. If two consecutive legal PO steps exist, their final normalized
offset is strictly between -1/2 and 0. Here is an unrestricted-padding
proof. The first output is an even negative integer and its normalized
offset exceeds -2/3. Its j cannot be 0 or 1. At j=2 it must be b=-2,
which admits no next PO. At j=3 it is at least b=-4, so the next normalized
offset exceeds -1/3-1/12=-5/12. At j>=4 the next offset exceeds
-4/9-1/24=-35/72. Both bounds exceed -1/2. Subsequent negative PO states
keep this bound, since j does not decrease and is at least 3.

The next PE therefore makes b positive. On successive complete deep-ramp
blocks the cone forces j>=1 for a positive offset, so later PE and PO
preserve positivity. A negative offset that is carried unchanged as a
family cannot stay negative through arbitrarily many such windows.
New negative offsets may be born from b=0 states or new heads; those are
the replacement cases, and this observation does not exclude them.
