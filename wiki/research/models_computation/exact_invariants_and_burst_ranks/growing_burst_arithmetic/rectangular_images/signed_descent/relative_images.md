---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/relative_images
title: "Native relative images and the first escaping direction"
desc: "Odd saturation, an all-fiber selection obstruction, and fully paid image reduction with an open sourcewise height bound."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T02:57:58Z
---

# Native relative images and the first escaping direction

***

The exact theorem is [[theory/models_computation/growing_burst_arithmetic/L8187_native_relative_image_saturation/_index|L8187]].
Its HNF separates the entire image into a source-zero generator and an
evaluation quotient. Its balanced odd-minor specialization identifies the
odd-saturated native image with the basic source congruence lattice.
This is stronger than a selected-basis calculation and weaker than the
source-conditioned height supplier needed for L529.

## Three different prices

For I=D Phi(K), write its source-relative HNF as (d,r),(0,h). The
source-zero generator is h(1,-V); rows evaluating to j d have slopes
j r+k h. The exact additional 2-adic index is

    chi=v2(h)+v2(d)-beta.

It vanishes on odd-good balanced banks. On the actual27 good-order-six
bank its values are 2,2,2,3,6,10; on 17*2^40-1 they are 0,0,1,0,0,0.
Extra evaluation valuation and extra source-zero index are different costs.
Neither supplies the size of a useful integral polynomial lift.

The least positive evaluation is also not a useful height minimizer in
general. On the native m=12 example of
[[theory/models_computation/growing_burst_arithmetic/L8186_native_cumulative_volume_bound/_index|L8186]],
every row in that whole fiber has primitive full-original gain at most
zero at its first eleven aspects; the terminal aspect has strictly
negative gain. L8187 proves this for all lifts, not just selected rows.
The missing relative minimum must range over all nonzero evaluation
multiples, not just the primitive generator of that quotient.

## A paid selection operation

Obtain integral lifts of both full-image HNF generators. Reduce the
entire two-dimensional image lattice in its full original coefficient
coordinates. Apply the unimodular transformation to those lifts, then
reduce each resulting lift modulo the full affine-zero kernel. All
polynomials remain integral and retain the same native constraints.
Every primitive content and full original coefficient is paid afterwards.

The tested candidates are the two reduced rows and their sum and
difference at every aspect. The following numbers are approximate
logarithmic diagnostics; exact integer checks establish their certificates.

| Original | log2 original | Best tested original gain | log2 lift l1 |
| --- | ---: | ---: | ---: |
| Native m=12 example | 172.35533 | 83.93915 | 13.20961 |
| 27 | 4.75489 | 4.70440 | 12.37205 |
| 17*2^40-1 | 44.08746 | 33.33439 | 12.69805 |
| Full primitive short chain r=4 | 103.39456 | 40.64695 | 38.82182 |
| Full primitive short chain r=8 | 111.56189 | 40.64695 | 38.82182 |

At t=1 of the m=12 example the selected evaluation multiple is
-1077969116396070164319283746. Its small polynomial norm does not delete
the denominator, envelope, primitive content or original price. The
same primitive image is available through t=10 with different integral
lifts. A selected row supplies a finite upper bound on construction cost,
not a global optimum or an estimate along an infinite original.

## The height that cannot be omitted

L8187's bound on every nonzero source-zero lift is

    ||p_z||_1 >= (V+q_(2T))h/(D R),
    R=max_i |lambda^i(q_(2(T-i))-q_(2T))|.

At t=3 of the m=12 example the lower bound has approximately 35.53012
bits; a reduced lift has 39.92697 bits. The native shifts
V->V+2^199 and V->V+2^231 retain all 48 conductors and the entire q-vector.
They yield lower bounds 65.17480 and 97.17480 bits, with found lifts of
69.57165 and 101.57165 bits. A uniform bound depending only on this tape
and dimension cannot hold. This is a changing-source obstruction; it
does not refute an estimate using one fixed source at growing prefixes.

On balanced data the lower-bound scale is V h P^t/Q^T. For a fixed V
it can decrease as T grows. Controlling the opposite direction, with
all evaluation multiples allowed, is precisely the unproved input.

## Why the critical boundary is not enough

For one fixed V>0 and 2^b>=V, set a=floor(2^b/V), c=2^b-aV.
These rows belong to C_b(V), evaluate to 2^b, and obey

    (a+c)V-2^b=c(V-1)>=0.

Their gcd is a power of two, so the primitive gain is b-log2(a+c).
Its gap below log2 V is exactly log2(1+c(V-1)/2^b). This approaches
zero without a forbidden excess. Moreover (1,-V) always belongs to the
same lattice; once 2^b>V^2+1, Cauchy-Schwarz makes every nonzero-evaluation
row longer than this source-zero row in Euclidean norm. Thus even the
entire congruence image and a nearly critical gain do not force escape.
These explicit rows are not asserted to be a native infinite orbit.

The burst consumer's bounded-critical-residual condition is different:
L6000 makes the divergent burst residual tend to infinity. A single row
contradiction instead needs gain strictly above the fixed source price.

## Remaining link and controls

The live question is a source-dependent relative-minimum estimate for
native polynomial lifts, over all nonzero evaluation multiples at common
good prefixes. Odd saturation alone has no further image information to
supply on the odd-good class. A proof needs the lift/height filtration or
compatibility between prefixes; general conductors also change chi and D.
Neither a fixed-dimensional theorem nor the finite candidates provide it.

The same paid operation was tested on the positive 3x-1 cycles through
5,17 and 5x+1 cycles through 13,17. Their t=0 gains are approximately
2.11548,4.01543,3.60347,0.30954, below their original prices; later tested
images have rank one. The global signed cycle lacks a positive real
limit of the normalized source, while the quinary cycle lacks a finite
one. These local operations therefore prove no cycle or divergence exclusion.
