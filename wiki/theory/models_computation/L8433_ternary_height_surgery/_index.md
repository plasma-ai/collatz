---
name: theory/models_computation/L8433_ternary_height_surgery
desc: "Three explicit changed-word rules on three actual source phases pay all cyclic heights and native integrality under unit-source hypotheses."
tags: []
sources: []
id: L8433
statement: "Let X be a positive ordinary integer T_q cycle with q positive and odd, maximum M, and three source shifts distinct modulo its primitive period. Suppose r>=1 complete source windings admit a schedule of common letters and triples of inputs, in any permutation, of these forms: (1100,1001,0101)->0110; (11011010,01111010,01011110)->10110101; (1101010101,1010101101,0110101011)->0110101110. Use equal source weights. If M>22q/5 whenever the first rule occurs and M>986q/13 whenever the third occurs, the output is a positive ordinary integer cycle of the same original T_q, of strictly smaller whole maximum. Both guards hold automatically at a nonterminal ordinary unit source, and its output is nonterminal. A schedule is a hypothesis, not a conclusion."
status: proved
tier: 0
depends_on: [L8432]
created: 2026-10-28T08:23:24Z
updated: 2026-10-28T08:23:24Z
---

# theory/models_computation/L8433_ternary_height_surgery

[[theory/models_computation/_index|..]]

[[theory/models_computation/L8433_ternary_height_surgery/_proof|_proof]]: Three carry identities, exact peak decompositions, and a forced unit residue establish the conditional strict caps.

[[theory/models_computation/L8433_ternary_height_surgery/evidence/_index|evidence/]]: Public exact checks of actual-source carry means, all stated peak coefficients, complete cyclic witnesses, and finite counterexamples.

***

## Roadmap

The [proof](_proof.md) uses explicit actual-source peak bounds. The
[[theory/models_computation/L8432_cyclic_mean_integrality/_index|denominator-three closure law]]
supplies original integrality and every physical output parity.
The theorem is conditional on a complete schedule. Its local rules
and their boundary obstructions are distinguished in the
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/overlapping_means/supply_obstructions|source-supply analysis]].

## Evidence and standing

Author-recorded, tier 0. The [evidence](evidence/_index.md) checks every
peak identity by its coefficients, the unit residue guard, full source
and output cycles, and the named controls. There is no independent
review and no universal supplier or proof of L526.
