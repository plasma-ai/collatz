---
name: theory/models_computation/pair_trace/L7830_paid_escape_decay
desc: "The tail-completed paid escape optimum has an open zero-limit obligation equivalent to no divergence."
tags: []
sources: []
id: L7830
statement: |
  For the FULL original-source polytope of L7826 with physical census cap
  64z and separate exact dyadic birth tails, let E_N and t_N be as in L7828.
  Then lim_(N->infinity)(E_N+t_N)=0.
status: open
depends_on: [L7826, L7828, L7829]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:49:18Z
---

# theory/models_computation/pair_trace/L7830_paid_escape_decay

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7830_paid_escape_decay/_proof|_proof]]: Argument and exact scope for L7830.

***

This assertion remains open and has no verification tier. The [argument](_proof.md) retains the full scope and remaining gap.

**Dependency roles.** [[theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_index|L7826 defines the finite original-source polytope and physical census]]; [[theory/models_computation/pair_trace/L7828_paid_escape_characterization/_index|L7828 defines the complete escape objective and its zero-limit consumer]]; [[theory/models_computation/pair_trace/L7829_causal_escape_optimality/_index|L7829 constructs the optimum on noncyclic components without estimating its limit]].

## Verification

Read the statement, its argument and the
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence coverage]]. From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The finite witnesses use exact rational arithmetic; they do not prove the
zero-limit assertion or no divergence.

## Roadmap

[[research/spine_potential/reachable_pair_potential/paid_escape|The paid escape construction]] and the
[[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch]] state the remaining uniform
arithmetic obligation. The target is still L529.
