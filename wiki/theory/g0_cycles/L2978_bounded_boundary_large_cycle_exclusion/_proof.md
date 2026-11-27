---
name: theory/g0_cycles/L2978_bounded_boundary_large_cycle_exclusion/_proof
desc: "Under the explicit minimum-height premise, at most fourteen parity-rotation boundaries exclude all coprime periods K>=2^24 without a gap-free assumption."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# theory/g0_cycles/L2978_bounded_boundary_large_cycle_exclusion/_proof

***

The bound on m is a hypothesis of this theorem. It matches the
minimum consequence stated by
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's author-recorded, source-qualified logarithm argument]].
No independent verification of that argument or of its external
inputs is asserted here. The proof below is conditional only on the
displayed bound; it uses no further finite-range height estimate.

The K odd labels of a primitive cycle are distinct positive integers.
Their j-th smallest value is at least j. Therefore

    exp(Lambda)=product_j(1+1/(3x_j))
      < product_(j=1)^K(1+1/j)=K+1.

Since the ordinary cycle is nontrivial, m>1. Multiplication of the
odd rows gives 3K/2<A<2K. Put q=1054 and u=665, which are coprime.
Exact integer arithmetic verifies

    2^q<3^u,  20q(3^u-2^q)<2^q.

With alpha*=log 2/log 3, log(1+x)<x and log 3>1 imply
q^2(u/q-alpha*)<1/20. Set alpha=K/A. For 2^r<=K<2^(r+1), r>=24,

    q^2(alpha*-alpha)=q^2 Lambda/(A log 3)
      < 7q^2(r+1)/(15*2^r).

Here log 2<7/10 and A>3K/2 suffice. The sum of the right side and
1/20 is less than one at r=24 and decreases. Thus
q^2|alpha-u/q|<1 throughout the range.

The interval block argument in
[[theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_index|L2977's discrepancy proof]]
uses only this rational-approximation inequality and (u,q)=1.
It applies whether or not u/q is a convergent of the moving alpha.
Break any prefix into full q-row blocks and fewer than q remaining
rows. Its discrepancy is less than (3d/(2q))*A+q. Since A/K<2, an
integer exponent E can be chosen with

    log_2(3^k_i/2^i)<E<3dA/q+2q+1.

Choose L=E+18435+7 ceil(log_2(K+1)). The assumed bound on m and
exp(Lambda)<K+1 give every actual label x_i<2^L. Also

    dL < (3d^2/q)A+d*(2q+18437+7(r+1)) < A.

For the last strict inequality, d<=14 and A>3*2^(r-1) reduce it to
an exact rational comparison at d=14,r=24. Its left margin doubles
when r rises by one, whereas the additive right term rises by 98.
The evidence checks the base comparison and the integer power bounds.
The repeated-parity contradiction of L2977 finishes the proof.

This leaves the finite range K<2^24 and all larger boundary counts
open in this frame. It excludes a declared class under an explicit
minimum-height premise; it is not a proof of L526.
