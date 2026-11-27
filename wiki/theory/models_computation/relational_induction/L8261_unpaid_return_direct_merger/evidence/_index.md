---
name: theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/evidence
desc: "Exact local word identities, complete guards, original-source replays, prefix margins and native cycle controls."
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:14:04Z
---

# theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/evidence

[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/_index|..]]

[[theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
It uses exact integers and rational arithmetic, the shared Checker,
and the retained paired-refill word certificate by its repository path.
Runtime is below a minute on one CPU; no generated output is consumed.

The checks recompute local coefficients and full binary guards for
s=2,...,32 and s=100; verify all source prefix margins in the finite
template used by the proof; replay forty full native mergers with
r=37,38,80,150, t=1,2 and s=2,3,5,10,100; and replay complementary
mixed-state returns and the disjoint-cycle controls. The infinite
quantifiers and density calculation are proved in the parent proof.
Passing this checker is author evidence, not independent verification
or a proof of complete Collatz coverage.
