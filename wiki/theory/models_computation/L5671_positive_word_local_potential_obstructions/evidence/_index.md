---
name: theory/models_computation/L5671_positive_word_local_potential_obstructions/evidence
desc: "Exact reproducible checks for L5671."
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:49:43Z
---

# theory/models_computation/L5671_positive_word_local_potential_obstructions/evidence

[[theory/models_computation/L5671_positive_word_local_potential_obstructions/_index|..]]

[[theory/models_computation/L5671_positive_word_local_potential_obstructions/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L5671_positive_word_local_potential_obstructions/evidence/main.py
```

The checker uses integer and rational arithmetic, the standard library, and
`tools.Checker`; it has no solver or pickle dependency. It verifies all four
certificate identities and every named row membership. It also reconstructs
the first-test census of primitive positive-conductor words over `{1,2,3}`
through length eight, retaining all rows through depth 32 and exact coordinate
extrema in disposable `output/`. The comparison projection reads the five
retained L5531 certificates by their corpus path. Those projections calibrate
language overlap and are not inputs to the four infeasibility proofs.
Expected runtime is under ten seconds. Default and optimized Python perform
the same checks. Required witnesses are the JSON files in `assets/`; a saved
success report or discovery solver output is not an input.
