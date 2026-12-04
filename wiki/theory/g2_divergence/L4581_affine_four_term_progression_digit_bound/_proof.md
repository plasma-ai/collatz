---
name: theory/g2_divergence/L4581_affine_four_term_progression_digit_bound/_proof
title: "Proof: A digit bound for four affine progression forms"
desc: "A nine-preimage carry calculation bounds every parity-code atom of four affine progression forms on the full two-torus."
tags: []
sources: []
created: 2026-10-28T14:45:00Z
updated: 2026-10-28T14:45:00Z
---

# Proof: A digit bound for four affine progression forms

***

There is an explicit model with two independent relations where this
resummation can be done without separating Fourier representations.
On the two-torus consider the four affine forms

    x+delta0, x+t+delta1, x+2t+delta2, x+3t+delta3.

Their six-digit code sum, with arbitrary offsets, has every specified
value with probability at most

    (7/9)^6=117649/531441 <1/3.                    (AP4)

The bound remains valid after adding finitely many affine forms
3a_i x+3b_i t+eta_i with integer a_i,b_i. Their current bits depend
only on the future point and therefore change the current target below.
Their specified affine structure is needed to iterate the bound.

Fix the future point (3x,3t) mod1. Its nine equally weighted preimages
are indexed by a,b in F_3. The current digit parities are those of

    a+j b+c_j mod3, j=0,1,2,3,

for some c_j in F_3. The first and fourth forms have the same linear
part. If their exceptional affine lines coincide, those two bits cancel,
and the other two line indicators are independent: their parity counts
are 5 and 4. If they differ, their sign product is the negative of the
sign for the third parallel line. The result involves three distinct
directions. Their three affine lines either are concurrent or have three
different pairwise intersection points. The odd-incidence counts are
respectively 7 and 3 among the nine points. In all cases either parity
can occur at most seven times. The finite check covers all 3^4 shifts.

Thus any prescribed current bit succeeds with conditional probability
at most 7/9, even when its target depends on the future point. After
deleting that digit, put x'=3x and t'=3t modulo one. The four forms
become x'+j t'+3delta_j, and the higher forms become
3a_i x'+3b_i t'+3eta_i. Integer carries do not affect fractional parts.
The remaining d-1 constraints therefore have exactly the same form,
with Haar future point and new offsets. Conditional expectation and
induction give (7/9)^d. This uses the specified higher forms, not an
arbitrary function chosen to cancel all the remaining digit constraints.
The starting distribution is Haar measure on the full two-torus; no
distribution claim about a short actual-clock segment is made.

The exact zero-offset first tests at d=1,2,6 give masses 5/9,1/3,43/729.
They partition each small square into the rational polygons where
floor(u+jv), j=1,2,3, are constant, and count every ternary grid pair.
The six-digit full-model mass is therefore known exactly, not sampled.
With base five the corresponding one-layer causal maximum is 17/25;
the ternary counts are not reused as quinary constants.

The same conditioning iterated d times gives (7/9)^d for every
d>=1. Ternary-expansion endpoint choices affect only null sets.
