---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/two_fibres
desc: "A guarded pair-of-pairs certificate gives two strict band events after exact zero-fibre subtraction."
tags: []
sources: []
created: 2026-10-28T20:20:00Z
updated: 2026-10-28T20:20:00Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/two_fibres

***

Use the full original source of
[[theory/models_computation/L9660_pair_triple_supplier_counterexample/_index|the bounded-supplier counterexample]].
Its successful vector is

    F=x_161+q_181-x_159-x_167=P+Q,
    P=x_161-x_159, Q=q_181-x_167,
    v_2(P)=1, v_2(Q)=2, v_3(F)=7, 0<F<4374.

The unequal two-adic levels guard against exact zero. This is a
balanced mass-four certificate; no collision count is being substituted
for its strict signed value.

## Exact two-fibre count

Take the 400 lowest full-list coordinates and all their unordered
pair vectors, allowing repeated indices. There are 80200 coefficient
vectors, 80167 distinct original numerator images and 2166 nonempty
residue buckets modulo M=4374. If an image n occurs c_n times, the
ordered zero fibre has mass sum c_n^2=80266. Counting ordered pairs
of images in the same residue bucket with

    0<|n-m|<MD

gives exactly two events, one gap and its reverse. The counts use
original integers and include all equal-image multiplicities. The
nonzero pair difference is divisible by M and lies in the required
norm band, so it is a literal candidate for the balanced compiler.

Let H be the sum of the spans of the nonempty buckets and let d be
the number of distinct images minus the number of buckets. The
sufficient average-gap condition H<MD*d would force a nonzero
adjacent band gap. Here H/(MD*d) is approximately
1.8963442407367015*10^15. Thus the condition fails even though the
actual strict-band count is positive. A useful uniform repair needs
actual signed source correlations, not this coarse span bound.

## Coherent source cylinder

The eight edges preceding x_159 are

    (2,3,3,2,3,2,3,2),

and the following 25 edges are

    (3), (1,1,1,2)^4, (1,2), (1,1,2)^2.

The block at 181 has length three and last exponent two. Compose this
single forward segment to get

    F=(104134681*x_159+39688927691)/8589934592.

The last seven backward edges give x_159=2029 modulo 3^7, while all
eight give x_159=6403 modulo 3^8. In the displayed affine expression
these imply F=0 modulo 3^7 and F=2187 modulo 3^8. The two-adic guard
comes from the outgoing exponents and the block relation; direct
original-numerator evaluation checks v_2(P)=1 and v_2(Q)=2.

The affine coefficients are positive, so F>0 on any positive source
having this cylinder. Moreover F<4374 holds exactly when

    x_159<37532684977717/104134681.

The threshold is approximately 360424.44858; the actual anchor is
approximately 242187.86117. This proves a conditional cylinder
exclusion for ordinary sources below that threshold. Occurrence of
such a cylinder at an eligible height in every ordinary cycle remains
unproved. All congruences in this argument arise from the same
forward and backward source segments.

## Balanced literal costs on this fixture

An explicit balanced unit of image two is

    Z=2q_0-x_0-3x_160+2x_161,

with mass eight, height three and support four. Write the original
numerator of F as M s, with M=4374 and 0<s<D odd and prime to three.
Choose the centered inverse m of M modulo D and set k=(mM-1)/D.
Then k is odd and

    V=((1+k*s)/2)Z-mF

is a balanced integer vector of literal image 1-s/D in (0,1).
Its support is at most seven; the retained vector has support seven,
mass of 24719 bits, mass less than 8750D+4 and height at most 3281D+1.
The bounds follow from |m|<D/2, |k|<=2187 and s<D, together with
mass(F)=4 and height(F)=1. This large-cost inverse compiler is valid
but does not supply the selected F.

The existing dual construction on this source has mass 16100, height
34 and support 11170, coefficient sum -52, and literal image about
0.48325698. Balancing it with the zero relation Z-2u gives mass 16192,
height 52 and support 11171, with the same image. These are comparisons
of different explicitly constructed vectors, not optimality claims.
They use a known rational nonintegral source; none establishes the
missing ordinary-source noncollision.
