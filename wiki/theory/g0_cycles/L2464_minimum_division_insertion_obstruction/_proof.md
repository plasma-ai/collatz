---
name: theory/g0_cycles/L2464_minimum_division_insertion_obstruction/_proof
desc: "Complete author argument with its exact hypotheses, dependencies and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2464_minimum_division_insertion_obstruction/_proof

***

The argument is author-recorded. Let w be one source period rooted at
its actual positive integer minimum m. Its literal affine composition
is F_w(x)=(3^K x+N)/2^A, so N=m Delta and
Delta=2^A-3^K>0. The minimum is odd; otherwise its next halving
step would be smaller.

A direct count-changing operation is to append d>=1 zero bits to one
source turn anchored at its minimum m. It preserves the numerator N,
changes the conductor to Delta_d=2^(A+d)-3^K, and has positive
rational target

    y=m Delta/Delta_d.

Let g=gcd(Delta,Delta_d). Since g divides 2^d-1,

    denominator(Delta/Delta_d)=Delta_d/g > 2^A.

Every positive ordinary source cycle has m<2^A. Here is the complete
argument used for that auxiliary bound. The trivial cycle is immediate.
For a nontrivial source and K>=16384, L2921 gives

    log2 m < 18433+6log2 K < (3/2)K < A.

The middle inequality holds at K=16384 and its difference increases
thereafter. For 1<=K<16384, the exact adjacent positive count cell
A_K=bit_length(3^K) satisfies 3(2^A_K-3^K)>K; this entire range is
recomputed. Larger A only increases the conductor. The product defect
then gives

    Delta/2^A < Lambda < K/(3m),
    m < K 2^A/(3 Delta) < 2^A.

Thus the reduced denominator of Delta/Delta_d cannot divide m:
the proposed target is never integral. This handles every d, without
a bound on the number of added divisions. The target's affine closure
and positivity are not the problem; its integer landing is.

The [local evidence](evidence/_index.md) checks all 16383 finite count cells and 128
exact rational examples of the insertion identity and denominator
inequality. This is a source-minimum operation. It does not prohibit
inserting at an arbitrarily high phase, redistributing several
exponents, changing the odd count, or a pointwise coordinated offset operation.
Those versions would need their own simultaneous closure and rank
proof; no such proof is supplied by this test.

## Controls and scope

The argument uses one positive ordinary source minimum, not a rational
fixed point or a minimum of unrelated words. Its large-count input is
L2921's positive 3x+1 sector; its finite comparison uses powers of two
and three. These are not supplied for positive 3x-1 or 5x+1 controls.
The exact controls are replayed without asserting that the native
comparison maps satisfy the plus-map hypotheses.
