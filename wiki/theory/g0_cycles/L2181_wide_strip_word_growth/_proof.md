---
name: theory/g0_cycles/L2181_wide_strip_word_growth/_proof
desc: >-
  Complete author-recorded proof, with exact hypotheses, controls and limitations.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2181_wide_strip_word_growth/_proof

***

Put the cumulative exponent at block boundaries equal to
floor(13j theta). The exact comparison 2^20<3^13<2^21 makes
every block total either twenty or twenty-one. Using only exponents
one and two gives respectively binom(13,7)=1716 or
binom(13,8)=1287 choices, independent across blocks.

At every boundary the height lies in [0,1). Inside a block, every
step lies between theta-2 and theta-1. All heights therefore stay
between 13(theta-2) and 1+13(theta-1), an interval of width fourteen.
Every concatenation is counted by N_14, yielding the stated bound.
Finally 1287^2=1656369>1594323=3^13, which proves the strict growth
comparison without an estimated entropy.

## Consequence and scope

Distinct ordinary odd integers sharing a length-L exponent context
within a cycle of diameter Delta satisfy 2*3^L<=Delta. Therefore
a safe distinguishing length is floor(log_3(Delta/2))+1, with a
strict endpoint. A bound K<=N_w(L) cannot force a contradiction
by proving N_w(L)<K uniformly from a diameter allowance of order
K^2 and this width: the unrestricted strip count already exceeds
the needed square-root-three growth threshold along these lengths.

The claim does not forbid counting only integer-compatible contexts,
proving a better diameter bound, introducing another statistic, or
using literal +1. It does not classify every adaptive domain
argument. No sign- or multiplier-blind cycle exclusion is asserted.
