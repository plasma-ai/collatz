---
name: research/spine_potential/g1_tower_kill_l527/positive_source/quadratic_image
desc: The positive Gram output interval reduces primitive optimization to an exact source-congruence minimum, with the H1 estimate open.
tags: []
sources: []
created: 2026-10-27T08:16:24Z
updated: 2026-12-09T06:46:49Z
---

# research/spine_potential/g1_tower_kill_l527/positive_source/quadratic_image

All deductions here are author-recorded. The rational representation step
uses the published Meyer premise recorded by L3596; it is not an independent
verification or a solution of L527. The target retains tending depth at
every sufficiently late pd time on one ordinary positive integer orbit.

## Source coordinates and the weighted repair

Keep every complete even run, including shallow stretches. With the
notation of [[research/spine_potential/g1_tower_kill_l527/positive_source/moments|the moments argument]], fix a finite cut of L distinct
nodes t_i=(2/3)^s_i, weights w_i=c_i t_i>0, and F=sum w_i. At L=n+1,
the Vandermonde matrix V=(t_i^j) has rational inverse and

    A=V^t diag(w_i) V.

Writing beta=V^t diag(w_i) z, with z any nonzero rational vector, gives

    beta_0=S=sum w_i z_i,
    D=beta^t A^(-1) beta=sum w_i z_i^2,
    r=F-S^2/D,
    F D-S^2=sum_(i<j) w_i w_j (z_i-z_j)^2.

This is an exact coordinate change, not a norm equivalence with an
unpaid constant. For general L>=n+1 the full moment matrix remains
positive definite, and the beta formulation remains valid. At S=0 the
extended family gives r=F, the ordinary partial sum; excluding S=0
removes only that endpoint.

The weighted test imposes the actual linear congruence S=0 modulo
2^h in these source coordinates, reduces its integer lattice in a
diagonal norm within a fixed factor of sum w_i z_i^2, and evaluates
the complete pair (D,F D-S^2). Every rational denominator and the full
image gcd are removed before assigning height or value order. LLL is
only a candidate generator, never an optimality assertion.

One useful exact finite instance is the ramp s_i=i(i+3)/2, c_i=2^i.
At L=3, z=(8,7,1) gives

    F=587/243, S=3584/243, D=26264/243,
    r=27/67, F-r=32768/16281.

The first omitted source term has order T_3=12 whereas F-r has
order 15. Thus the primitive certificate is 67Y+27 with order 12,
height 94, and gain 2048/47. These are finite facts about the specified
source, not a positive integer realizing its infinite continuation.

The weighted generator and the native-coordinate boxes have also been
tested at L=3,5,7,10,14 on the ramp, the curved full source, and the
original seeds for the plus, minus and multiplier-five controls. The
larger tested ramp reductions favor partial sums and fail to produce
growing gain. That is a failure of the selected reduced vectors, not
of the full quadratic image. Its exact image is determined next.

## Entire rational image in five coordinates

[[theory/g1_tower/L3596_positive_gram_interval_image/_index|L3596 identifies the unrestricted rational Gram image]]
as [0,F), with endpoint F admitted when beta_0=0. It uses the explicitly
stated, claims-checked published Meyer premise; its proof supplies no bound
for the rational functional. The image identity holds already for n=4
and every complete cut L>=5. A fixed early matrix does not supply later
source congruences or a cheap coefficient lift.

## Exact optimization of the remaining image

Let x be the residue of the same complete source f(2/3) modulo
m=2^H. For rational F>0 define

    eta_H(F)=min {a+b: b>=1, 0<=a<=F b,
                         a,b integers, a=x b modulo m},
    G_H(F)=m/eta_H(F).

The vector (a,b)=(0,m/gcd(x,m)) makes the set nonempty. For the
endpoint-extended Gram family of dimension at least five, this gives its
exact best certified gain at the externally specified raw order H,
allowing dyadic scaling and then paying for its removal. It is not a
minimum restricted to primitive pairs that retain all H bits.
An optimal pair has no odd common factor: dividing one out preserves
the congruence and strictly reduces cost. If its full content is 2^k,
normalization gives primitive order at least H-k and the unchanged
certified gain m/(a+b). Additional order must be checked against a longer
prefix of the same source, or against the same actual integer.

Here is an exact finite algorithm; it does not search a bounded set of
parameter vectors. Write F=p/q with p,q positive integers. At a proposed
radius C<=m/gcd(x,m), write a=x b-mj. For each b=1,...,C the number of
admissible integers j is

    floor(xb/m)-ceil((xb-min(Fb,C-b))/m)+1.

The first choice of the minimum applies when
b<=floor(Cq/(p+q)); the second applies afterwards. Thus the total count
is a sum of two differences of floor sums with integer coefficients:

    floor(xb/m)-floor(((qx-p)b+qm-1)/(qm))+1,
    floor(xb/m)-floor(((x+1)b+m-1-C)/m)+1.

Euclidean recursion evaluates each sum exactly. Binary search finds
the first radius with positive count. The same count restricted to a
range of b recovers a witness. The zero count at radius C-1 certifies
the global minimum in this interval. Signed numerators in the recursion
are handled by Euclidean quotient and remainder, not truncation toward
zero.

This interval calculation specializes the source-congruence viewpoint
of the existing L3486 positive-cone theorem. L3487 already has the
stronger integer-root-free signed comparator and its floor-sum algorithm.
Neither result is being claimed as new here. The new bridge is the exact
identification of the unrestricted Gram image with this interval.

The finite comparison distinguishes output cost from the weighted
generator's performance. On the ramp at L=14, H=133, an optimal raw
interval pair has content 128 and reduces to

    a=358153908769284269,
    b=248431630724743749.

Its actual certified primitive order is 126, not 133. Its height is
about 59.0735 bits and its gain about 66.9265 bits. The best tested
weighted generator at the same cut has gain about -21.9255 bits.
The diagnostics show a large gap between the searched vectors and
the full image; they do not prove any asymptotic assertion.

## Sharp ceiling on the actual integer slice

If the source belongs to one fixed positive integer bank Y, then
x=-Y modulo m. Every interval pair obeys

    0<a+bY,   m divides a+bY,
    m<=a+bY<=Y(a+b),

so G_H(F)<=Y. This uses both the actual integer and positivity. For
any fixed F>0 this ceiling is asymptotically attained. At sufficiently
large H take

    b=floor(m/Y), a=m-Yb, 0<=a<Y.

Then b>=1, a/b<=F, a+bY=m, and
(a+b)/(m/Y) tends to 1. Thus G_H(F) tends to Y. For increasing source
cuts F_L bounded below by any fixed positive early sum, the same limit
holds along every unbounded sequence of certified source precisions.
No H1 premise was used.

For example, the seed-27 chart is Y=28. At H=57 the interval optimum
has a factor two, and its primitive output is

    2573485501354569 Y+4,

whose value at Y=28 is exactly 2^56. Its gain approaches 28 and never
exceeds it. Finite source realizers and compatible two-adic tapes cannot
replace this fixed integer in a cofinal argument.

The rational blindness of an all-positive family also remains. If
Y=u/v>0 with u,v coprime and v odd, then v a+u b is a positive integer
divisible by m, giving a finite ceiling at most max(u,v). Thus positivity
and rank alone cannot distinguish a positive rational from the required
ordinary integer. The signed root-free pair at Y=4/3, (3,-4), is the
existing L3487 control that escapes this restriction.

## Failure point, repair and controls

The weighted-source search is completed at its stated finite scope, and
the unrestricted representation question is answered. The remaining
whole-target link is to prove that actual H1 reset coefficients force
eta_H(F_L)=o(2^H) along cofinal original-source precisions, or to obtain
the corresponding integer-sensitive signed bound. Under the hypothetical
positive integer realizer this would contradict the sharp ceiling above.
It is target-equivalent on that H1 slice, not an independently confirmed weaker K.

Increasing the moment rank, finding a local isotropic vector, or changing
the weighted basis supplies no additional image restriction once d>=5.
The surviving repair must use actual reset arithmetic to control the
two-dimensional image minimum. The first exact interval test finds large
gains on the displayed formal H1 tapes and the fixed ceiling on actual
seeds; no general cofinal estimate follows. The existing signed-image
and actual-source block constructions remain the concrete tools at that
gap. This result is a decision about that representation step, not an
impossibility theorem for every Gram-based proof.

For 3x-1 the compatible affine form is bY-a. Its possible nonnegative
root invalidates the plus-map positivity conclusion, and an exact zero
in the cyclic control is retained as zero. For multiplier five use
theta=2/5 and Y=3x+1 throughout, with every source coefficient and
primitive denominator recomputed. The same finite Gram identity does
not supply the missing H1 arithmetic for either multiplier. The original
seed-seven determinant still equals 9(u-7)/4096 and vanishes at u=7.

The [[research/spine_potential/g1_tower_kill_l527/positive_source/_index|positive-source supplier sketch]]
retains its open arithmetic estimate. The separate actual-chain, signed-capacity,
canonical-record and analytic routes are collected in
[[research/spine_potential/g1_tower_kill_l527/_index|the L527 research index]].
The reciprocal first-face obstruction is independent of this image
identification; see [[research/spine_potential/g1_tower_kill_l527/positive_source/reciprocal_budget|the reciprocal budget argument]].
