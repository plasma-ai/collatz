---
name: theory/g2_divergence/L4692_relative_carry_growth_consumer/_proof
title: Proof of the relative-carry growth consumer
desc: A complete gap-envelope argument bounding every future odd run without a bounded carry magnitude.
tags: []
sources: []
created: 2026-10-28T04:50:46Z
updated: 2026-10-28T04:50:46Z
---

# Proof of the relative-carry growth consumer

***

Let one actual positive pair have increasing selected clocks t_i, and put
u_i=-b_(t_i)>0. Suppose there are K>=1 and 1<=R<3/2 such that for EVERY i<j,

    u_j <= K R^(t_j-t_i) u_i.                         (RG)

Choose an integer h>=1 with (3/(2R))^h>K, and define the same whole-future
gap envelope as L4670:

    ell_j=t_(j+1)-t_j,
    E_i=sup_(j>=i) [8 ell_j-2(t_j-t_i)].

Then

    D(y_(t_i)) <= 15h/4 + 27 E_i/32.                 (RD)

If the input diverges and liminf E_i is finite, the fixed output is DIV and
H2. An originally paid source would contradict the proper minimum.

Proof: define d(z)=v2(z+1) and D(z)=sup_(s>=0)(3d(T^s z)-2s).
An uninterrupted output odd run between two selected cuts multiplies
u by at least (3/2) per clock, from the exact carry recurrence and a>0.
Such a run cannot contain two selected cuts separated by at least h,
because this contradicts (RG). For any u>=t_i, let t_a be the next selected
cut and t_b the first selected cut at or beyond t_a+h. The odd run from u
ends by t_b. From E_i and q=5/4,

    t_a-t_i <= q(u-t_i)+E_i/8,
    t_b-t_i <= q^2(u-t_i)+q h+(q+1)E_i/8.

Hence 3d(y_u)-2(u-t_i)<=-(5/16)(u-t_i)+15h/4+27E_i/32.
Take the complete future supremum. Negative selected carry gives DIV by
L4670, independently of a count-defect bound. This proves the consumer.

## Dependency, controls and standing

[[theory/g2_divergence/L4670_negative_carry_renewal/_index|L4670 supplies the divergence conclusion at cofinal negative cuts]].
The depth estimate is proved directly above. If an output step is odd,
b'=(3b-a'(1-epsilon))/2; thus negative carry grows in magnitude by
at least 3/2 through an odd output run. The signed native coordinate
reverses the input-even term, and the quinary multiplier changes. The
unchanged inequality does not exclude the native control cycles.
The proof is author-recorded; no supplier is asserted.
