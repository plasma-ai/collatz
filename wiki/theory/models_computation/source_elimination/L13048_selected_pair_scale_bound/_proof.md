---
name: theory/models_computation/source_elimination/L13048_selected_pair_scale_bound/_proof
title: "A scale bound for numerical mergers of the selected pair: proof"
desc: "Below half the original exponential parameter, a merger of the selected giant pair must match affine coefficients and constants, even when independent clocks are allowed."
tags: []
sources: []
created: "2026-10-30T01:15:49Z"
updated: 2026-10-30T01:27:00Z
---

# A scale bound for numerical mergers of the selected pair: proof

***

For an arbitrary E/O word of length r and odd count a, write its affine
map as (3^a*x+B)/2^r. The recurrence B->B at E and B->3B+2^j at
an O in position j proves by induction that

    0<=B<=3^r-2^r,   3^a+B<2*3^r.

These bounds do not assume nativity or a typical parity distribution.
For words F,G of lengths r,s and odd counts a,b, let their constants be
B,C. Equality on the stated selected pair implies

    D*v = 2^r*(3^b+C)-2^s*(3^a+B),
    D=2^s*3^a-2^r*3^(b+8).

Set L=max(r,s). If D is nonzero, it is a nonzero integer, so |D|>=1.
Both positive terms on the right are strictly below 2*6^L, hence their
difference has absolute value below 2*6^L. A non-affine merger therefore
requires v<2*6^L.

Every permitted Delta is divisible by 4 and at least 8192. Since
3^Delta-1>3^(Delta-1) and 3^2478>2^2478,

    v>3^Delta/2^1464.

Moreover (3/2)^2>2 gives

    (3/2)^(Delta/2)>2^(Delta/4)>2^1465.

Consequently v>2*6^(Delta/2). This contradicts v<2*6^L when
L<=Delta/2. Hence D=0. Unique factorization of powers of 2 and 3 now
gives r=s and a=b+8. The right side must vanish too, which is exactly
equality of the two affine constants after inserting 1+z and 1+6561z.
This proves the identity and the claimed lower bound.

The result includes independent clocks and exact ordinary numerical
cancellations; it excludes only the latter with unequal affine
coefficients below the stated scale. It does not exclude a later affine
merger, a long numerical merger, source descent, or a different originally
paid donor. [[theory/models_computation/source_elimination/L13047_guarded_original_merger/_index|The guarded 3417-letter merger illustrates the allowed affine alternative]].
The finite word-bound checks are diagnostics for this elementary
unbounded proof, not its justification.
