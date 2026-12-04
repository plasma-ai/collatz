---
name: theory/models_computation/L8430_paired_word_winding_obstruction/evidence
desc: "Complete short binary-word winding checks and literal native, rational and scaled-offset controls for the serial grammar."
tags: []
sources: []
created: 2026-10-28T06:12:00Z
updated: 2026-10-28T06:22:03Z
---

# theory/models_computation/L8430_paired_word_winding_obstruction/evidence

[[theory/models_computation/L8430_paired_word_winding_obstruction/_index|..]]

[[theory/models_computation/L8430_paired_word_winding_obstruction/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root as shown on the claim card.
It loads the public shared driver at
`wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/evidence/main.py`
and selects the relevant tests. The
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/source_selection/evidence/_index|shared evidence index]]
states all domains, retained input witnesses and limitations.

The code uses only exact integers, rational arithmetic and the shared
`tools` checker. Checks remain active under `python -O`. No external
service or private input is required. Default and `--quick` use the
same stated finite domain. Outputs go only to the shared ignored
`evidence/output/` directory. Expected runtime is under a minute.
This is author evidence, not independent verification.
