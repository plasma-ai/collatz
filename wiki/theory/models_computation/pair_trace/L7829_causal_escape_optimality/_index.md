---
name: theory/models_computation/pair_trace/L7829_causal_escape_optimality
desc: "Causal maximal refunds minimize complete outgoing stock under explicit noncyclic physical-census hypotheses."
tags: []
sources: []
id: L7829
statement: |
  Fix a finite complete active interval as in L7826 whose active endpoints
  are noncyclic. Keep the LP or FULL complete physical census with cap 64z
  and its separate birth-only dyadic tails. Write its exact aggregate rows
  G_z(U)=k_z-U_z+sum_(r!=z)b_(z,r)U_r<=0 in actual forward causal order.
  Then U_z=max(0,k_z+sum_(r!=z)b_(z,r)U_r) is feasible and minimizes the
  complete outgoing stock K_N=sum_(r<=N,S(r)>N)W_r/r^2 over every feasible
  source allocation. For every selector 0<=alpha_r<=1 the reverse adjoint
  e_r=c_r+sum_(z!=r)b_(z,r)p_z, p_r=alpha_r e_r,
  where c_r=1/r^2 for S(r)>N and zero otherwise, has e_r>=0.
  The complementary selector alpha_r=1 when U_r>0 and zero otherwise gives
  an exact dual optimum. This uses physical prefix-monotone census membership,
  actual first-record segments, positive carry and the noncyclic hypothesis.
  It is not claimed for arbitrary signed acyclic matrices, cyclic source
  columns, fixed smaller cohorts, endpoint-band objectives, or the zero limit
  of the tail-completed optimum.
status: proved
tier: 0
depends_on: [L7826, L7828]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:49:18Z
---

# theory/models_computation/pair_trace/L7829_causal_escape_optimality

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7829_causal_escape_optimality/_proof|_proof]]: Argument and exact scope for L7829.

***

The proof is author-recorded at tier 0; no independent review or formal verification is claimed. The [argument](_proof.md) retains the full scope and remaining gap.

**Dependency roles.** [[theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_index|L7826 defines the finite original-source polytope and physical census]]; [[theory/models_computation/pair_trace/L7828_paid_escape_characterization/_index|L7828 defines the complete escape objective and its zero-limit consumer]].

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
