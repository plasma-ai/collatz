---
name: theory/models_computation/ordered_phase_cover/L11013_short_collision_fibers/_proof
desc: "Proof retaining the exact word, hypotheses and remaining consumers."
tags: []
sources: []
created: 2026-10-29T04:22:44Z
updated: 2026-10-29T04:22:44Z
---

# theory/models_computation/ordered_phase_cover/L11013_short_collision_fibers/_proof

***

## Fixed-cardinality count

Let n=floor(log_2 r)>=15. Each sum of 256 distinct columns has integer
coordinates between 256 and 1024, hence at most 1025^L possible window
values. On the other hand,

\[
\binom r{256}\ge(r/256)^{256}\ge2^{256(n-8)},
\qquad 1025^L<2^{110(n+1)}.
\]

The first inequality is termwise: (r-i)/(256-i)>=r/256. At n=15,
256(n-8)=1792>1760=110(n+1), and the gap increases. Two distinct
subsets therefore collide. Their difference is nonzero, balanced,
restricted signed and has norm at most 512. The fixed padded compression
is divisible by the original D. The norm-512 case of
[[theory/models_computation/ordered_phase_cover/L11009_nonzero_filter_consumers/_index|the qualified size consumer]]
makes its absolute value less than D, so it is zero. This reasoning applies
to every such collision, not merely the pair furnished by counting.

For comparison, unrestricted short cancellation also has a direct count.
On m=2L columns use the box {0,...,b}^m with b=4m. There are at most
(4mb+1)^L window images, while (b+1)^m>(4mb+1)^L because
(4m+1)^2>16m^2+1. The difference has norm at most 4m^2=16L^2.
For r>=2^25 this is at most r: check 1600*26^2<2^25 and then use
(n+2)^2/(n+1)^2<2 on successive dyadic ranges. Again, this proves
shortness and cancellation, not nonzero compression.

## Exact fibers and an elementary inverse consequence

Fix the padding once and let G_p=N_W(e_p), so N_W(Q)=sum G_p Q_p
is one linear functional. Two distinct binary subsets with equal window values
have a difference Q of norm at most r. At r>=2^25, original divisibility
and the linear-norm size bound give N_W(Q)=0. Compression subset sums
therefore factor through window subset sums (identical subsets need no
bound), of which there are at most
M=(4r+1)^L.

An elementary consequence is a progression of rank at most log_2 M
containing every G_p, with coefficient bounds one. Choose a maximal
dissociated subset B of the G_p, meaning all its subset sums are distinct.
Since these are also subset sums of all G_p, 2^|B|<=M. If a remaining
G_p were not a {-1,0,1}-combination of B, adjoining it would preserve
dissociation, contrary to maximality. Thus every G_p is such a combination.
The progression need not be proper. This gives O(log^2 r) rank, not
constant rank, and supplies no large dissociated subset of the actual G.

## The unproved consumer

One nonzero compression in the restricted class would contradict the
forced-zero conclusion. Neither the count nor the progression provides it.
The exact 17-phase test examines all 131072 subsets, retaining cardinality
and compression jointly: no distinct pair has equal window, cardinality
and compression. It has a signed norm-eight collision with nonzero
compression. There are 118914 distinct compression sums but 124504
distinct window sums, showing that comparing marginal cardinalities can
miss a nonconstant joint fiber. These rational-profile observations do
not establish the universal ordinary assertion.
