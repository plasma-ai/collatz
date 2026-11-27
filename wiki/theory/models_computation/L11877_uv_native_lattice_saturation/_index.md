---
name: theory/models_computation/L11877_uv_native_lattice_saturation
desc: "The two avoiding native blocks have a common interior residue and reduce to a fixed-selector two-deposit recurrence."
tags: []
sources: []
id: L11877
statement: |
  Let U=(0011)^3 and V=(001011)^2 be binary native blocks. Put
  p=9^12=282429536481, q=8^12=68719476736,
  A=94327198784, B=92284412480, D=A-B=2042786304,
  M=373248. On a U/V path every continuing interior block boundary is
  175040 modulo M and has one invariant residue rho modulo D.
  For such boundaries h_j=(g_(12j)-rho)/D is integral and
  q*h_(j+1)=p*h_j+c+b_j, where c=((p-q)*rho+B)/D is an integer and b_j
  is 1 for U and 0 for V. On an infinite positive path h_j is eventually
  positive. The residue and selector are determined by the original source.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:59:40Z
updated: 2026-10-29T17:07:27Z
---

# theory/models_computation/L11877_uv_native_lattice_saturation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11877_uv_native_lattice_saturation/_proof|_proof]]: The two avoiding native blocks have a common interior residue and reduce to a fixed-selector two-deposit recurrence. Argument.

***

**Standing.** Author-recorded proof, tier 0. No independent review, E_9 exclusion or proof of L529 is asserted.

The two avoiding native blocks have a common interior residue and reduce to a fixed-selector two-deposit recurrence.

The complete argument is in [_proof.md](_proof.md). The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/_index|overlap-filter research owner]] explains its role and the
remaining original-integer coverage obligation.

## How to verify

Read the precise statement and argument. The
[[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/evidence/_index|exact evidence owner]] replays the retained finite
inputs with integer and rational arithmetic. It does not prove a universal
coverage theorem.

## Roadmap

The stated finite result is complete at author standing. The related
all-integer supplier remains open as explained by the research owner.
