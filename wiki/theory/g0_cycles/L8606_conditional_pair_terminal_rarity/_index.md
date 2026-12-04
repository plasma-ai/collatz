---
name: theory/g0_cycles/L8606_conditional_pair_terminal_rarity
desc: "A finite-core transport argument pays all crossing-pair/terminal close gaps, conditional on explicit local tails."
tags: []
sources: []
id: L8606
statement: "Assume TAIL, the uniform separate single-prime single-state bounds stated in actual_transport/local_tail_interface. For every fixed C>0 on BOD, the probability of any distinct close gap between an actually normalized crossing ordinary pair and an actually normalized terminal-only ordinary pair or canonical triangle, with all labels in the first/last ceil(C log(K+2)) rows and complete positive-degree closing-coefficient cancellation, tends to zero. Reduced pairs, all-equal-height fallbacks, actual signed units and primitive divisors are included."
status: proved
tier: 0
depends_on: ["L8605"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T19:32:59Z
---

# theory/g0_cycles/L8606_conditional_pair_terminal_rarity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8606_conditional_pair_terminal_rarity/_proof|_proof]]: Finite local roots pay long transports by prescribed words and short shifts by unconditioned local tails.

***

Assume TAIL, the uniform separate single-prime single-state bounds stated in actual_transport/local_tail_interface. For every fixed C>0 on BOD, the probability of any distinct close gap between an actually normalized crossing ordinary pair and an actually normalized terminal-only ordinary pair or canonical triangle, with all labels in the first/last ceil(C log(K+2)) rows and complete positive-degree closing-coefficient cancellation, tends to zero. Reduced pairs, all-equal-height fallbacks, actual signed units and primitive divisors are included.

Standing: author-recorded, tier 0. No independent verification or integer-cycle conclusion is asserted.

[[theory/g0_cycles/L8606_conditional_pair_terminal_rarity/_proof|The full argument]] gives the deductions and exact scope. [[research/g0_cycles/dyadic_hole_lifting/actual_transport/evidence/_index|The executable evidence]] records the finite checks and their limitations.

## Roadmap

The implication is complete at author scope.
[[theory/g0_cycles/L8608_uniform_single_state_tails/_index|L8608 supplies its separate TAIL premise]],
so the stated PT conclusion follows at author scope without an additional
unproved tail assumption. The conditional statement above remains unchanged.
[[research/g0_cycles/dyadic_hole_lifting/actual_transport/_index|The full supplier sketch]]
retains the other rational and integral gaps. Dependency role:
[[theory/g0_cycles/L8605_unit_slope_canonical_support/_index|L8605 supplies the fixed finite set of local roots]].
