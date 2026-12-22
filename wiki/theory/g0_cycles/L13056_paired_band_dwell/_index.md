---
name: theory/g0_cycles/L13056_paired_band_dwell
desc: "An exact all-input cover bounds paired dwell in a 5/2 band by forty rows; an 8/3 band admits arbitrarily long finite ordinary windows."
tags: []
sources: []
id: L13056
statement: |
  Let S(x)=(3x+1)/2^v2(3x+1) on positive odd integers. If x_0>1 and
  x_0,...,x_N is a literal S-orbit segment whose exponent word is a
  factor of (22|122|1122)*, and 2 max_i x_i <= 5 min_i x_i, then
  N<=40. The bound is sharp, with arbitrarily large integer inputs
  attaining forty rows. In contrast, for every N>=1 there are
  arbitrarily large positive odd integer inputs x_0 whose first N
  exponents form such a factor and whose actual states satisfy
  x_0<=x_i<=(8/3)x_0 for every 0<=i<=N.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T05:20:00Z
updated: 2026-12-17T06:17:52Z
---

# theory/g0_cycles/L13056_paired_band_dwell

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13056_paired_band_dwell/_proof|_proof]]: A lossless interval/cylinder induction and a balanced homogeneous construction prove the two band statements.

[[theory/g0_cycles/L13056_paired_band_dwell/evidence/_index|evidence/]]: Exact all-input band covers, sharp-cylinder replay, growing critical-band windows, and native controls.

***

**Standing.** Author-recorded proof and exact computational cover, tier 0.
The finite-depth cover represents every positive integer input greater
than one, without a height cutoff. Its mathematical reduction and code
have not received independent review.

The [_proof.md](_proof.md) gives the interval induction, its finite
closure, the sharp forty-row cylinder, and the arbitrary-length
construction in the wider band. The [evidence account](evidence/_index.md)
states the complete computation and native controls.

Every nonbase positive ordinary cycle with the paired grammar therefore
has maximum/minimum ratio greater than $5/2$. The wider-band windows are
finite, with their input allowed to grow with their length; they give no
ordinary cycle or infinite ordinary path.

The [[research/g0_cycles/paired_input_cylinders/_index|input-cylinder argument
uses the narrow cover and the wider construction to locate its remaining
height-dependent gap]]. The [[theory/g0_cycles/_index|cycle chapter frames
the full positive-cycle exclusion problem]], which this result does not
resolve.

## Roadmap

The stated band theorem is complete at author standing.
[[theory/g2_divergence/div/L14033_odd_stays_below_2048_over_729/_index|L14033]]
bounds the number of odd sites in a band of fixed ratio between
two and $2048/729$ by a power of its floor, assuming Wu and
Wang's linear form estimate. This includes the ratio $8/3$.
The linked argument also asks for an estimate at a return
to the minimum that covers paired cycles of arbitrary spread.
