---
name: theory/g0_cycles/L11802_literal_defect_reset
desc: "L11802: Exact literal repair of two chart defects and a complete delayed-return counterexample."
id: "L11802"
statement: "Put P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8), G(X)=(3230X+419)/2187, A(X)=(6460X-377)/2187, B(X)=(6460X+109)/2187 and J(X)=(G(X)+5)/9. With T_w the unit positive-exponent word in temporal order, J P_4=T_(2,2,3,1,4,1) A and J P_4=T_(1,3,3,1,4,1) B. For the complete padding word (4,3^51,2^8,0), k=417,E=661, its positive distinct physical rational source has minimum floor232 and is in the missing-43 class. From its minimum canonical phase the G-target has no recurrence or absorbed subunit endpoint through661 shortcut steps, and its first absorbed subunit occurs at685 with426 odd steps. Cutting the source just after4 and using the usual G/A/B joins followed by the displayed repair gives a literal word f with415 odd steps and661 shortcut steps satisfying T_f G=J P_total. Its own fixed point is nonintegral, lies strictly between3 and4, and has reduced denominator greater than one coprime to the source's reduced denominator. This is a counterexample to the unconditional one-circuit rational-word certificate supplier, not to an integer-conditioned supplier."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:56:08Z
---

# theory/g0_cycles/L11802_literal_defect_reset

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11802_literal_defect_reset/_proof|_proof]]: Exact literal repair of two chart defects and a complete delayed-return counterexample.

***

The [proof](_proof.md) gives the exact argument and its limits.
The [[theory/g0_cycles/_index|cycle chapter]] places this conditional method
within the positive-cycle problem. The
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/_index|cyclic shared-value transport sketch]]
explains the remaining global supplier and the roles of the controls.

**Standing.** Author-recorded, tier0. No independent review is claimed.

## How to verify

Read the argument and run the
[[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/evidence/_index|complete exact replay]]
from the repository root. The computation checks its stated finite domains;
it does not prove an infinite supplier or L526.

## Roadmap

The stated result is complete at author standing. Admission and compatible
closure for every remaining actual integer source remain open.
