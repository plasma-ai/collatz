---
name: theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/evidence
desc: "Exact finite one-digit games, positive cycle potentials, all-ones integer segments and bounded-cycle controls."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:20:33Z
---

# theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/evidence

[[theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/evidence/main.py|main.py]]: ...

***

The deterministic sample has 75 games in dimensions 2,3,4 and enumerates 9,183 stationary policy pairs. It compares max-min and min-max cycle values, checks 250 iterates per game against the cycle bound, and checks 38 positive potential regions. Thirty all-ones segments are verified edge by edge. A proper plateau value is constant on both native control cycles and is rejected at 15->23 for 3x+1. These are finite interfaces, not a mixed-word rate theorem.

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5980_necessary_counter_cycle_growth/evidence/main.py`.
The full deterministic check takes about ten seconds; there is no reduced
quick mode. It uses the repository environment, exact integers and rational
arithmetic except where explicitly stated. Inputs resolve relative to the
checker, and failed obligations exit nonzero even under `python -O`.
No success logs are inputs. These finite checks do not prove the universal
asymptotic argument and confer no independent verification tier.
