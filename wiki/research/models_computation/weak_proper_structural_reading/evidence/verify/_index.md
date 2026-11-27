---
name: research/models_computation/weak_proper_structural_reading/evidence/verify
desc: "Focused adversarial reading of the conditional L5302 and L5303 structural implications, without a tier ruling."
tags: []
sources: []
created: 2026-10-26T17:58:15Z
updated: 2026-10-26T17:58:15Z
---

# research/models_computation/weak_proper_structural_reading/evidence/verify

[[research/models_computation/weak_proper_structural_reading/evidence/_index|..]]

[[research/models_computation/weak_proper_structural_reading/evidence/verify/checks.py|checks.py]]: ...

[[research/models_computation/weak_proper_structural_reading/evidence/verify/report|report]]: Conditional support for the new structural steps of L5302 and L5303, with explicit dependency interfaces and independent sparse tests.

***

The examination date is 2026-10-26 UTC. The report is a focused assessment of
specified structural inferences. No whole-target examination, grading,
strict-strength ruling, or tier assertion accompanies it.

From the repository root, run the independent finite leg with:

```sh
uv run --no-sync python wiki/research/models_computation/weak_proper_structural_reading/evidence/verify/checks.py
```

The same command with `python -O` retains every check. It uses exact integers,
fractions, and standard-library Python, and normally takes a few seconds.
Failures raise an exception and exit nonzero. It checks the stated finite
instances, not the arbitrary-dimensional theorem or L1201's arithmetic
premises. The written reconstruction provides the conditional general argument.
