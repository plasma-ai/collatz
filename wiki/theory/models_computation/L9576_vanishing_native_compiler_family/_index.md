---
name: theory/models_computation/L9576_vanishing_native_compiler_family
desc: "Open construction of uniform native compilers with maximal original-source slope tending to zero."
tags: []
sources: []
id: L9576
statement: |
  For the normalized recurrence 128g'=243g+106+epsilon, epsilon
  in {0,1}, there exists a sequence of finite-lookahead uniform native
  affine compilers, in the precise class of L9573, whose maximal state
  slopes tend to zero. Each map must be integral on its entire native
  source cylinder and every edge must preserve the same original
  source and emit a nonempty literal shortcut word with all guards.
status: open
depends_on: []
created: 2026-10-28T20:18:16Z
updated: 2026-10-28T23:07:01Z
---

# theory/models_computation/L9576_vanishing_native_compiler_family

[[theory/models_computation/_index|..]]

***

**Standing.** Open. No construction, counterexample or independent verification is supplied.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/_index|native-compiler sketch]] states the complete consumer and its unpaid inputs. Its [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/evidence/_index|executable evidence]] reconstructs the finite certificates; it does not establish an infinite positive integer orbit or exclude one.

## Roadmap

Open. [[theory/models_computation/L9574_vanishing_compiler_source_floor/_index|The source-floor consumer]] would
make this construction imply the binary macro exclusion, and supplies
no existence premise. [[theory/models_computation/L9573_finite_lookahead_native_compilers/_index|The exact first two minima]]
are both 153/16, refuting strict improvement at every lookahead extension
but not the asserted limiting family. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/compiler_extensions|complete finite extension sieve]]
retains that value through lookahead four and gives exact failures
of two proposed collapse shortcuts. A symbolic extension or collapse
theorem for the whole native state graph remains open; a larger
minimum census over source integers would not decide this construction.
No reverse implication from binary macro exclusion or from boundedness
to existence of this particular compiler family is established.

The periodic and bounded-clock barriers for
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/endpoint_ancestry|histories ending at a prescribed comparison endpoint]]
do not refute this full compiler family. An initial-state palette of
complete compilers is also a separate possible supplier; the first
two pointwise minima give no improvement, with no all-scale conclusion.
