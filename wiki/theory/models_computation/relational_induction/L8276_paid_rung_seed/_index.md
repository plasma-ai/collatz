---
name: theory/models_computation/relational_induction/L8276_paid_rung_seed
desc: "A fixed two-block merger seed gives an original-paid rung clause for arbitrarily long terminal odd runs."
id: L8276
statement: "Let S=OOE V^53 B^7 P OOEO (OEO)^20, where V=OOOOEOOOEEE, B=EO V^5 and P=OOEOOEEEOOEOEEEO. Let F,G be the length-582 words in the specified rung25.json asset, with 279 and 304 odd letters. If a positive multiple of 9 is native on S with x=T_S(n), x+6=2^e*w, e>=28 and w positive odd, and F is native on X=3^(e-3)*w-1, then m=2^(e-28)*w-1 is a positive integer smaller than n, and the native paths S EOEE O^(e-4) F from n and O^(e-28) G from m meet. Their clocks are e+1647 and e+554. For each e>=28 the hypotheses have infinitely many ordinary originals. For e>=238 the source stays strictly above n at every positive clock through that merger. The source word F begins EO (OEO)^2 EEEE OOEO, so this is a guarded two-block escape clause. It does not cover every two-block guard."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T10:51:37Z
---

# theory/models_computation/relational_induction/L8276_paid_rung_seed

[[theory/models_computation/relational_induction/_index|..]]

[[theory/models_computation/relational_induction/L8276_paid_rung_seed/_proof|_proof]]: Exact finite word identity, original-price inequality and CRT propagation for the rung-25 merger.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or solution of the global coverage problem is asserted.

The exact input is
`wiki/research/models_computation/relational_induction/original_price_clauses/phase_completion/evidence/assets/rung25.json`.
Its fields `source_word` and `head_word` define F and G. These
literal finite words carry the complete native guard; a prefix alone
does not define the claim.

[[research/models_computation/relational_induction/original_price_clauses/phase_completion/evidence/_index|The shared evidence]]
checks the words independently, their full native calibration, and the
uniform price. The proof supplies the unbounded exponent and CRT
quantifiers.

## Roadmap

The displayed native guard is closed. Complete original-conditioned
coverage and a global decreasing trace remain open in
[[research/models_computation/relational_induction/original_price_clauses/phase_completion/_index|the consuming construction]].
