---
name: theory/models_computation/L7711_run_and_budget_feature_balances/evidence
desc: "Three complete positive rational witnesses and solver-free reconstruction of all their literal edge features."
tags: []
sources: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-27T15:49:09Z
---

# theory/models_computation/L7711_run_and_budget_feature_balances/evidence

[[theory/models_computation/L7711_run_and_budget_feature_balances/_index|..]]

[[theory/models_computation/L7711_run_and_budget_feature_balances/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L7711_run_and_budget_feature_balances/evidence/main.py`.
Full and quick modes replay all three identities, normally in a few seconds,
using Python integers and fractions. The program writes nothing and rejects
a damaged witness. Its ordinary-clone inputs are the three local witness
files and the word tables at the paths in the claim statement.

The witnesses were discovered by finite linear programming and exact
nullspace reconstruction. Discovery output is not used as evidence:
the retained replay recomputes every nonzero coordinate from the actual
integers. The [proof](../_proof.md) supplies the bridge from these finite
identities to exclusion of every finite linear lexicographic tuple on the
specified maps. There is no independent verification or general rank
impossibility claim.
