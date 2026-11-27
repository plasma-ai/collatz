---
name: theory/g0_cycles/L2369_unrestricted_two_copy_replacement/_refutation
desc: "Exact argument and scope for L2369."
tags: []
sources: []
created: 2026-10-27T20:45:00Z
updated: 2026-10-27T20:45:00Z
---

# theory/g0_cycles/L2369_unrestricted_two_copy_replacement/_refutation

***

Take H=3, f=254414039647, gamma=(1,2,5,8), and flags {2,3,6} in
gamma^2. The source is positive ordinary at this least odd forcing.
Its normalized sum word is primitive, the original literal period is
16, and its maximum is 183727936651. Positions 2 and 6 form a common
reversal, and every flagged exponent exceeds H.

The exact evidence enumerates every positive composition of 16 into
four parts. For each doubled word it enumerates every odd subset of
positions whose exponents exceed 3. There are 4936 such word/flag
choices. Their complete affine fixed points are reconstructed; exactly
eight are ordinary at the prescribed f. None has original rank below
(16,183727936651). The test constructs every inverse phase, verifies
each literal valuation and the closing seam, and computes the primitive
literal period and full maximum. No cutoff or floating comparison is used.
This exhaustive finite calculation proves the counterexample.

There is still a different descent: the normalized sum folds to the
ordinary four-cycle with exponent word (1,2,5,8) and phases

    1263227605, 129101861231, 160429905835, 22990742411.

Direct substitution in 3x+f verifies its closure and exact valuations.
The height sum guard is absent, since B+1=9 is prime to the dyadic
minus ternary denominator. The counterexample therefore neither
belongs to E_min nor decides the nonfolding full-source branch.
