---
name: theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/evidence
desc: "Exact complete-image decoupling and domain-envelope inequalities on a fixed finite sample."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:20:33Z
---

# theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/evidence/main.py|main.py]]: ...

***

The deterministic integer sample covers 7,574 applicable large-spread images and 13,500 domain-envelope comparisons, including both floored and unfloored updates. It checks the 4B interface without substituting finite observations for the asymptotic rate proof.

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5347_complete_floored_counter_obstruction/evidence/main.py`.
The full deterministic check takes about a few seconds; there is no reduced
quick mode. It uses the repository environment, exact integers and rational
arithmetic except where explicitly stated. Inputs resolve relative to the
checker, and failed obligations exit nonzero even under `python -O`.
No success logs are inputs. These finite checks do not prove the universal
asymptotic argument and confer no independent verification tier.
