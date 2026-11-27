---
name: theory/models_computation/L5623_native_one_seam_cycle_decoder/_proof
desc: "Exact signed closure condition and actual valuations."
tags: []
sources: []
created: 2026-10-27T09:20:01Z
updated: 2026-10-27T09:20:01Z
---

# theory/models_computation/L5623_native_one_seam_cycle_decoder/_proof

***

Use outgoing notation m x_j+c=2^(a_(j+1)) x_(j+1), with x_n=x_0.
Set P_j=2^(a_1+...+a_j), Q=P_(n-1), and D=2^E-m^n.
For j<=n-2 the integer Q/P_j is even. Thus
z_j=x_j+t m^j Q/P_j is a positive odd integer. Applying a literal
edge to it adds t m^(j+1)Q/P_j to its numerator, which gives exactly
the displayed next phase after division by the old power of two.

For the last phase use c(2^b-1)=tD and the original closing edge:

    m(x_(n-1)+t m^(n-1))
      =2^b[(2^(a_n-b))z_0-c].

The bracket is odd because b<a_n and c is odd. As m is odd, the
valuation of x_(n-1)+t m^(n-1) is exactly b. Therefore its quotient
z_(n-1) is a positive odd integer. The preceding edge has valuation
a_(n-1)+b; the final edge has valuation a_n-b and closes at z_0.
Every earlier edge has its old exact valuation, since its next label
is odd. This proves the full claim, including n=2.

No rational rescaling is used: integrality of all early phases is
ordinary divisibility by the powers P_j, and integrality of the last
phase follows from the displayed exact valuation identity. The period
may be smaller than the displayed length. Nonterminality and maximum
decrease must be checked separately.

For m=5,c=1 and (13,33,83), exponents (1,1,5), one has D=3,t=1,b=2.
The result is (17,43,27), exponents (1,3,3), with odd maximum reduced
from 83 to 43 and shortcut-map maximum from 208 to 108. On the latter
cycle the same rule gives (33,83,13), so it can increase both maxima.
For m=3,c=-1 and (5,7), D=-1 and b=1 give only its rotation (7,5).
The other signed control requires 2^b=140 and is ineligible.

The rational 19/5 cycle requires 2^b=6; the rational 5/7 cycle gives
2^b=8 but b=a_n, an illegal zero final exponent. Neither rational
calibration supplies a positive integer transfer. These comparisons
are exact tests of the formula, not extensions of its integer premise.

**Verification record.** Author-recorded elementary proof; the evidence
reconstructs each complete native control and all proposed valuations.
There is no source theorem or independent verification premise.
