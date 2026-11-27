---
name: theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/evidence
desc: "Exact detector identities, parity-closure failures and 51 infinite-infimum witnesses with certified tails."
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:20:33Z
---

# theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/evidence/main.py|main.py]]: ...

***

The assets retain rational parameters, offsets and source exponents discovered by congruence search. Every target minimum is recomputed; a monotone rational lower bound certifies its entire unevaluated tail. The 51-case domain includes negative chosen source offsets and sets without +1. The detector checks cover four rational parameters, odd n<2000, even comparisons for m<=127, both elementary closure failures, and both native bounded control cycles. No truncated minimum or cached success is used.

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5349_dyadic_ternary_envelope_obstruction/evidence/main.py`.
The full deterministic check takes about a few seconds; there is no reduced
quick mode. It uses the repository environment, exact integers and rational
arithmetic except where explicitly stated. Inputs resolve relative to the
checker, and failed obligations exit nonzero even under `python -O`.
No success logs are inputs. These finite checks do not prove the universal
asymptotic argument and confer no independent verification tier.
