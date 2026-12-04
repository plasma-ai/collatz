---
name: theory/g0_cycles/L8600_endpoint_closing_polynomial
desc: "Complete quadratic closing-polynomial representation for actual canonical norm gaps."
tags: []
sources: []
id: "L8600"
statement: "Fix a constant C>0 and endpoint radius L<=C log(K+2) in the mixed one-drop source. For any two nonzero actual canonical forms or ordinary pairs supported in the first and last L rows, their normalized gap has an exact formal representation Z=A(Q)x0+B(Q), Q=2^k, with deg A<=2 and deg B<=1 after pair reduction and removal of formal common Q factors. For fixed local words, height offsets, actual-unit exponents and primitive-divisor branches, the rational coefficient heights are O(L+s1+s2+t1+t2+1), and the odd primitive-divisor exponent has O(L+1) choices. This is a representation theorem, not full gap avoidance."
status: "proved"
tier: 0
depends_on: ["L8581"]
created: 2026-10-28T11:08:15Z
updated: 2026-10-28T11:08:15Z
---

# theory/g0_cycles/L8600_endpoint_closing_polynomial

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8600_endpoint_closing_polynomial/_proof|_proof]]: Complete quadratic closing-polynomial representation for actual canonical norm gaps. Author argument.

***

Fix a constant C>0 and endpoint radius L<=C log(K+2) in the mixed one-drop source. For any two nonzero actual canonical forms or ordinary pairs supported in the first and last L rows, their normalized gap has an exact formal representation Z=A(Q)x0+B(Q), Q=2^k, with deg A<=2 and deg B<=1 after pair reduction and removal of formal common Q factors. For fixed local words, height offsets, actual-unit exponents and primitive-divisor branches, the rational coefficient heights are O(L+s1+s2+t1+t2+1), and the odd primitive-divisor exponent has O(L+1) choices. This is a representation theorem, not full gap avoidance.

[[theory/g0_cycles/L8600_endpoint_closing_polynomial/_proof|The author argument]] gives the details.

Standing: author-recorded, tier 0. No independent examination or whole-target conclusion is asserted.

## Dependency roles

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the literal source law and uniform growth]].

## How to verify

The deterministic exact replay is owned by [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/evidence/_index|the normalized-gap evidence page]]. It checks finite identities and witnesses, not asymptotic onset or the whole conjecture.

## Roadmap

The stated implication is complete at author standing. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/normalized_gaps/_index|The full supplier sketch]] retains the unpaid endpoint classes, long terminal arcs, unmatched aligned forms and the integral target.
