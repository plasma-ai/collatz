---
name: theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/evidence
desc: "Exact finite endpoint-support, prefix, suffix, period and orbit checks for three nonsynchronizing automata."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:20:33Z
---

# theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/evidence

[[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/evidence/main.py|main.py]]: ...

***

For each of three explicitly encoded automata, 250 deterministic sampled pairs are followed edge by edge. The common prefix and 16-bit suffix, equal period phase, lengths 4789 and 5869, two-block fairness with rational tolerance 7/20, and closed observed support are checked. Minimum transformation ranks are 3, 6 and 2. This finite two-block test does not establish arbitrary macroscopic-window fairness.

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/evidence/main.py`.
The full deterministic check takes about ten seconds; there is no reduced
quick mode. It uses the repository environment, exact integers and rational
arithmetic except where explicitly stated. Inputs resolve relative to the
checker, and failed obligations exit nonzero even under `python -O`.
No success logs are inputs. These finite checks do not prove the universal
asymptotic argument and confer no independent verification tier.
