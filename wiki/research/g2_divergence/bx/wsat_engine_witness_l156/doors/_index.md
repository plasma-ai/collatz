---
name: research/g2_divergence/bx/wsat_engine_witness_l156/doors
desc: |
  Doors of L156: the walled unfenced form (periodic-root
  counterexamples break properness and injectivity; the walling is
  machine-witnessed), the open counting-compatible surgery toward
  full-class non-entailment, the open threshold-rung successor spec
  (design complete, unbuilt), and the open exponent-mode
  breakage-zone probe (unproved sharp statement: properness forces
  an amortized window).
tags: []
sources: []
created: 2026-07-23T21:23:21Z
updated: 2026-10-07T21:23:57Z
---

# research/g2_divergence/bx/wsat_engine_witness_l156/doors

[[research/g2_divergence/bx/wsat_engine_witness_l156/_index|..]]

[[research/g2_divergence/bx/wsat_engine_witness_l156/doors/counting_compatible_surgery/_index|counting_compatible_surgery/]]: Open door: extend the non-entailment from the engine subset to
full class A by a counting-compatible surgery -- a witness that
violates SL(i)'s upper face while ALSO satisfying Ax1's two-sided
counting (and Ax3), which W-SAT provably does not (sizes inflate
>= 5/4 over distinct labels; sizes non-integral). The full-class
non-entailment is OPEN until such a witness exists or is walled.

[[research/g2_divergence/bx/wsat_engine_witness_l156/doors/exponent_mode_witness/_index|exponent_mode_witness/]]: Open door: the breakage-zone exponent-mode witness -- surger sizes
at the fast per-odd-step rate 2^(-31/32) (ledger gain 63/32 in
(31/16, 2), breaking the 1/16 retardation floor). Lemma-S
compatible (2^63 > 3^32) but properness-obstructed in amortized
form: unbounded fast steps drive size/label -> 0. Sharp statement
= properness forces an amortized alpha-window in-class while the
per-step window stays non-entailed; certificate is successor work.

[[research/g2_divergence/bx/wsat_engine_witness_l156/doors/threshold_rung_spec/_index|threshold_rung_spec/]]: Open door: the threshold-rung successor spec -- an in-class
windowed engine consuming the (2/3)s~ + C1 odd-step bound only
above a size threshold T C1, float-scouted rungs ~0.495 (T = 6) to
~0.598 (T = 96), limit ~0.6055. Design complete, unbuilt: needs
size-threshold boundary machinery and SL2 LOWER faces as explicit
hypotheses, reported NOT entailed in-class -- so any rung is
conditional-in-class or needs the witness-vs-hypothesis split
stated.

[[research/g2_divergence/bx/wsat_engine_witness_l156/doors/unfenced_form/_index|unfenced_form/]]: Walled door: the unfenced statement (W-SAT properness at EVERY
admissible root, periodic allowed). Cannot work: five eps = -1
periodic roots {10, 34, 68, 82, 136} break finite-sublevel
properness -- the backward cycle laps contract (slopes 8/9 and
2048/2187 < 1), piling infinitely many bounded-size nodes on the
cycle labels -- and u0 = 2 at eps = +1 breaks label injectivity.
The non-periodicity fence is the repair and is part of the claim.

***

One walled door (the unfenced form -- the refutation record that
forced the fence) and three open doors: the counting-compatible
surgery (the full-class successor), the threshold-rung spec (the
engine-building side of this page's boundary), and the exponent-mode
witness (the constant-grade-to-exponent-grade escalation, obstructed
by properness in amortized form).
