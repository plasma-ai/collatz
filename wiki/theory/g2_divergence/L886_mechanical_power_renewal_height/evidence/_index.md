---
name: theory/g2_divergence/L886_mechanical_power_renewal_height/evidence
desc: |
  Exact finite controls for the two-sided conductor gap, square and
  rotated-mechanical return heights, the halo estimate, and a complete
  contained-square census on one explicit positive orbit segment.
tags: []
sources: []
created: 2026-10-21T02:20:58Z
updated: 2026-10-21T02:20:58Z
---

# theory/g2_divergence/L886_mechanical_power_renewal_height/evidence

[[theory/g2_divergence/L886_mechanical_power_renewal_height/_index|..]]

[[theory/g2_divergence/L886_mechanical_power_renewal_height/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/g2_divergence/L886_mechanical_power_renewal_height/evidence/main.py`.
Normal and optimized Python execute the same obligations. Default and
`--quick` have the same finite scope. Only the standard library and the
repository's `tools` package are used; no output files are written.
Expected runtime is a few seconds.

The driver checks all 1,022 binary words of lengths one through nine.
For candidate square lifts from -8 through 8, it retains each integral
positive start, giving 191 actual squares, and verifies their branches,
lift identity and height estimate. It separately checks all 11,440
rotations of mechanical words with `1<=N<=B<=32`, including actual
one-copy returns, and both signs of the conductor gap. These finite
gap checks do not verify Rhin's published theorem or the L328 import.

The complete contained-square control uses `A=1054`, `K=665`,
`r=3`, `H=131` and replacement bound `C=1`. With `c` the exact
mechanical carry and `delta=2^1054-3^665`, set

\[
 x=[c\delta^{-1}]_{2^{3162}}+2^{3162},\qquad n=2^{131}x.
\]

This is an exact reproducible positive seed specification, not a stored
success artifact. Literal iteration checks the entire 3,424-step
interval, the old prefix beginning at time 131, its nonzero lift and
the halo lower bound. The old lift is **not** asserted small. Comparing
bits at each separation enumerates every contained square in quadratic
time and linear space. There are 26,627 squares. The smallest absolute
square lift has 2,094 bits and occurs at `(start,period)=(131,1054)`;
the exact value is recomputed. All have absolute lift above one.

This is one positive finite orbit segment. It has no claimed Div, H2,
NT, full-future survivor or cofinality property. The uniform rejection,
including mechanical one-copy events of arbitrary growing length,
rests on the proof's height comparison. The finite census corroborates
only its stated square specialization. The zero-lift cycle control
checks that the repeated-word identity alone has no large-start
consequence. That small control is outside the large near-critical
band; it is not a counterexample to part (b) with one hypothesis removed.
