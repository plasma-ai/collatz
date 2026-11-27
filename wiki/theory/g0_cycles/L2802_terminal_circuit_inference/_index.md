---
name: theory/g0_cycles/L2802_terminal_circuit_inference
desc: "Global quotient terminality does not force one increasing block, even with positive determinant and primitive forcing content."
tags: []
sources: []
id: L2802
statement: |
  For every positive odd d, a positive nonconstant primitive odd cycle
  of 3x+d that is terminal for every centered-residue quotient image,
  excluding all constant targets and requiring smaller original rank
  (primitive period, maximum), has only one exponent at least two,
  provided its minimum exceeds one, D=2^A-3^K is positive, A<2K,
  and gcd(d, all source phases)=1.
status: refuted
tier: 0
depends_on: [L2799]
created: 2026-10-27T19:33:11Z
updated: 2026-10-27T19:33:11Z
---

# theory/g0_cycles/L2802_terminal_circuit_inference

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2802_terminal_circuit_inference/_refutation|_refutation]]: A complete small-period census makes the forcing-five two-block cycle terminal at every scale and radius.

***

The claim is false for forcing d=5: the globally least nonconstant
positive cycle is (23,37,29), with word (1,2,2), two blocks and all stated
guards. The [refutation](_refutation.md) gives a complete period-at-most-three
census and the separate forcing-17 control.

Here a block boundary follows an exponent at least two, and every
constant target is excluded for changed forcing. Unrestricted quotient
terminality agrees with leastness by
[[theory/g0_cycles/L2799_quotient_window_threshold/_index|L2799's complete target representation]].
The [[research/g0_cycles/nonaffine_words/quotient_images/evidence/_index|evidence]]
reconstructs the literal cycles and exact finite census bounds.

**Standing.** Author-recorded refutation, tier 0. No independent or formal
verification. Neither a unit-only claim nor the bound of 91 blocks is refuted.

## Roadmap

The displayed changed-forcing inference is refuted. The
[[research/g0_cycles/nonaffine_words/quotient_images/terminal_anchors|remaining ordinary selector]]
must use structure that does not transfer unchanged to these controls.
