---
name: theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/evidence
desc: "Literal finite checks of the shadow compiler, its two parameterized families, original weights and native controls."
tags: []
sources: []
created: 2026-10-26T20:30:00Z
updated: 2026-10-26T22:31:20Z
---

# theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/evidence

[[theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/_index|..]]

[[theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/evidence/main.py

The entry point checks 544 fixed-point family members (l=1..32,64,128;
sixteen C values per guard) and 735 three-parameter members
(l=1,3,4,20,50; j=1,2,3,4,10,20,40; h=1,2,3,4,10,32,64;
three C values per guard), and 39 applications of the general cycle rule
covering all three roots, expanding as well as contracting endpoints, and
every admissible repetition count at l=2,3,8. It also checks a retained long-packet witness,
every actual inverse guard, the symbolic shadow endpoints, signed finite
occupation boundaries weighted by the original mass, and four complete
native control cycles. Arithmetic uses Python integers and fractions.

The three-parameter grid includes l=j=h=1,C=535, where n=8555 and
p=6415 have canonical ranks 5704 and 6416. The entry point checks this
increase explicitly; the uniform canonical-rank contraction is checked
only when 3 divides the original n.

The witness in [assets/witness.json](assets/witness.json) specifies exact
inputs and outputs; it is independently recomputed by the entry point.
The witness has neither forward value descent nor forward canonical-rank
descent before its merger. The universal quantifiers are supported by the
written induction, not by extrapolating the finite parameter grid.

The evidence is author-recorded, with no independent review or tier
promotion. It does not check a global guard cover or residual extinction.
