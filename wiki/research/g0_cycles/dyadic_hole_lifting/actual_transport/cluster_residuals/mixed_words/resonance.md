---
name: research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/resonance
desc: "An eight-bit complete initial-word obstruction excludes the resonant H/L subcase."
tags: []
sources: []
created: 2026-10-29T03:06:16Z
updated: 2026-12-04T04:12:38Z
---

# research/g0_cycles/dyadic_hole_lifting/actual_transport/cluster_residuals/mixed_words/resonance

***

Standing: author proof with exact finite local certificates. This is a
conditional rational-source subcase, not a proof of L526, an accepted source
proof, or an independently verified result.

## Exact scope

Retain the genuine H/L two-cluster hypotheses in reductions.md: actual primitive
coefficients and signed units, the nonaligned content carrier, LAST, the
eventual label-order statement, nonclosing words, and enough separation to
derive AMP, K1 and the strict close-gap threshold. The case here is exactly
R2: H word 111, height difference 2, lower height difference d=18, primitive
L divisor 511, and primitive H divisor 1 or 3. No mixed extension of L8602
is used.

Write p=2^18, D=p-1, z_i=T_(0->i)(0), and mu_i for the corresponding slope.
The initial word starts at BOD phase zero: every consecutive aligned block
of four has at most one letter 3, and every letter is 1 or 3. Local words
may start in any phase. The common origin and its phase are important.

The inherited K1 and actual close-gap reduction gives

    B0=(p*z_B-z_A)/D=T_g(-1/4),
    b -> C = 1^j 3 g,  j>=3,
    Y+1=(25/6)(x_b+1),
    x_a == Y mod 2^(j+3+G),  G=sum(g).

For the last congruence keep the discarded high term explicitly: a
sufficient separation is W_H>=G+5. Its valuation is W_H+j-2, so it vanishes
at the displayed precision. All upper and lower forced edges, including
their final oddness bits, are actual nonclosing BOD edges. The reduction
does not assert arbitrary congruence agreement for a freely chosen unit.

Stripping j-1 literal ones leaves an upper prefix 13 and a lower prefix 3.
At that stage the relation is still Y+1=(25/6)(X+1). Consuming those two
prefixes respectively leaves Y_*=(25X_*+4)/9. The remaining upper word is
g. This is the local input to the finite certificate below.

Sections 1 to 3 are on [[theory/g0_cycles/L11481_resonant_initial_numerator_exclusion/_proof|the proof page of L11481]], with their numbers. They leave five values of the length offset q, prove by a finite prefix certificate that g begins with seven ones, and show that K1 then forces a forbidden prefix of the whole initial word for every q.

This proves that an R2 match cannot satisfy the stated literal precision
and BOD hypotheses. The residual genuine H/L quiet-close cases in the
mixed-word reduction therefore have H-word length r>=201 (RF).

## Checks, controls and remaining distance

resonant_certificate.py is standalone. It checks the eleven-leaf local
cover and the entire fourteen-letter cylinder cover, all five
residues (and 256 further-bit extensions of each), and 254 exact instances
of the general numerator identity. The identity and recurrence are proved
above; sampled identities are only arithmetic checks.

A real-gap enumeration can stop at its explicit computational cap and
does not certify completion. The retained compact-set small-family
exclusions remain valid; this proof instead uses exact binary information
from K1 that the real-gap estimate discards. No assumption of positive entropy, uniform content closure,
an arbitrary unit, or a finite census replacing a universal bound is made.

The native 3x-1 control cycles through 5 and 17 and the 5x+1 cycles through
13 and 17 remain cycles. Formula (6) is an auxiliary finite decoder of a
different numerator. In particular the actual 5x+1 cycle through 17 has
word 133, illustrating why exclusion of that word relies on the BOD
phase-zero source law, not on a theorem about integer Collatz cycles.
The shifted comparisons x-1 and x+1/3 remain unchanged.

The result does not settle RF, the other six-label patterns, unmatched
aligned forms, the qualified source interfaces, one-law assembly, or the
literal integral supplier equivalent to L526. It has no implication that
rational-source avoidance covers an ordinary positive integer countercycle.
