---
name: theory/models_computation/L5111_no_separated_burst_rank/evidence
desc: "Solver-free replay of two additive-rank cancellation witnesses and the control quotient cycles."
tags: []
sources: []
created: 2026-10-26T06:09:39Z
updated: 2026-10-26T06:09:39Z
---

# theory/models_computation/L5111_no_separated_burst_rank/evidence

[[theory/models_computation/L5111_no_separated_burst_rank/_index|..]]

[[theory/models_computation/L5111_no_separated_burst_rank/evidence/main.py|main.py]]: ...

***

The twelve weighted edges and the two crossing paths are exact witnesses
embedded in `main.py`. Positive rational flow feasibility discovered the
marginal balances; checking them needs only integer iteration and integer
sums. The entry point verifies the displayed marginals, total multiplicity
26, odd-step charge 65, and the two quotient endpoint exchanges. It also
replays every member of the quotient source fibers on those paths and all
four control cycles with their integral representatives.

Run the command on the claim card from the repository root. Expected runtime
is a few seconds or less. The standard library and shared evidence harness
are the only dependencies; there are no inputs outside the tree or generated
outputs. No assertions are stripped under Python optimization. The written
proof, rather than the discovery search, gives the universal conclusion
about all separated functions.
