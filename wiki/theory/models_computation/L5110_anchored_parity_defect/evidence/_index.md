---
name: theory/models_computation/L5110_anchored_parity_defect/evidence
desc: "Exact finite coefficient identities, fitted residuals, boundary closure and 494 parity-lemma instances."
tags: []
sources: []
created: 2026-10-26T06:09:39Z
updated: 2026-10-26T06:09:39Z
---

# theory/models_computation/L5110_anchored_parity_defect/evidence

[[theory/models_computation/L5110_anchored_parity_defect/_index|..]]

[[theory/models_computation/L5110_anchored_parity_defect/evidence/main.py|main.py]]: ...

***

`main.py` contains the exact set {15,23,30,35,46,53,60} on indices through
64, reconstructs its fit, and checks every retained coefficient relation.
It checks the path through the omitted vertex 80, which kills that finite
assignment. These witnesses were obtained by finite coefficient-component
enumeration; their verification does not repeat the search.

The additional finite family takes m=3,5,...,15, chooses all binary values
at odd indices m+2,m+4,...,2m+1, fixes b(m)=1 and all other odd values zero,
and fills even values by doubling invariance through index 3m. Retain precisely
the choices with a subsequent odd one k<2m. These give 494 cases. Integer
back substitution fits the recurrence and checks its stated parity defect.

Run the command on the claim card from the repository root. Runtime is a few
seconds or less, with only the standard library and shared evidence harness.
There are no external inputs or outputs. Checks remain active under Python
optimization. The finite family supplements, and does not replace, the
formal-series proof of the infinite statement.
