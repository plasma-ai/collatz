---
name: theory/models_computation/L9573_finite_lookahead_native_compilers
desc: "Uniform native affine compilers with one or two future symbols have exact minimax source slope 153/16."
tags: []
sources: []
id: L9573
statement: |
  For the normalized binary recurrence 128g'=243g+106+epsilon,
  a t-symbol compiler has a rational affine map y=u_s g+c_s, u_s>0,
  at every binary length-t state s, integral on the state's entire
  source cylinder modulo 128^t. Each de Bruijn edge emits a nonempty
  literal shortcut parity word preserving its affine endpoint and guards.
  The minimum of max_s u_s equals 153/16 for t=1 and for t=2.
  For t=1 the unique compiler at or below this bound is
  y_0=(17g+12)/2, y_1=(153g+113)/16, with words
  0->0:1111100, 0->1:1111101100, 1->0:1110, 1->1:1111100.
  For t=2 the unique compiler at or below the bound is this compiler
  with its second symbol ignored. No bound for arbitrary t is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:18:16Z
updated: 2026-10-28T20:30:15Z
---

# theory/models_computation/L9573_finite_lookahead_native_compilers

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9573_finite_lookahead_native_compilers/_proof|_proof]]: Uniform native affine compilers with one or two future symbols have exact minimax source slope 153/16.

***

**Standing.** Author-recorded, tier 0; no independent verification or Lean proof.

Read the [complete argument](_proof.md).

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/_index|native-compiler sketch]] states the complete consumer and its unpaid inputs. Its [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/evidence/_index|executable evidence]] reconstructs the finite certificates; it does not establish an infinite positive integer orbit or exclude one.

## Roadmap

The stated result is closed at author standing. The uniform original-source exclusion and the complete boundedness problem remain open.
