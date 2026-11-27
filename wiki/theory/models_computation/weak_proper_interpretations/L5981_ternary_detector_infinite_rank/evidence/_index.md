---
name: theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank/evidence
desc: "Exact finite-difference isolators for ternary detector kernel functions in dimensions 2,4,8 and 12."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:20:33Z
---

# theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank/evidence

[[theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank/evidence/main.py|main.py]]: ...

***

At lambda=2, each selected zero-suffix function is isolated by subtracting two rational finite differences at consecutive ternary valuation shells. Every off-diagonal coefficient must vanish and every diagonal coefficient must equal the proved nonzero expression. The all-dimension conclusion comes from the prose proof, not these four finite ranks.

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5981_ternary_detector_infinite_rank/evidence/main.py`.
The full deterministic check takes about a few seconds; there is no reduced
quick mode. It uses the repository environment, exact integers and rational
arithmetic except where explicitly stated. Inputs resolve relative to the
checker, and failed obligations exit nonzero even under `python -O`.
No success logs are inputs. These finite checks do not prove the universal
asymptotic argument and confer no independent verification tier.
