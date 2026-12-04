---
name: theory/models_computation/pair_trace/L7825_ancestor_pinning
desc: "Endpoint pinning retains the same positive integer ancestor and does not prohibit a constructive paid potential."
tags: []
sources: []
id: L7825
statement: |
  For x>=1 let psi(x)=min{y>0: some iterate of y is x}, and put
  beta(t)=exp((K/3)t^(-1/40)), K=8/(1-2^(-1/40)). At noncyclic x, any
  positive endpoint potential satisfying g(u)^2 Phi(Tu)<=Phi(u) on
  noncyclic inputs obeys
  Phi(x)<=beta(psi(x))^2 Phi(psi(x)). A birth-one first-hit kernel with
  0<=q<=1 and paid Bellman f(Tu)>=g(u)^8 f(u) obeys
  beta(psi(x))^(-8)/psi(x)^2<=f(x)<=sum_(y in anc(x))y^(-2),
  with the latter sum <1/(psi(x)-1) when psi(x)>=2. The upper bound does
  not require Bellman. If R(z) is the least source in the record basin of z,
  then in L7822's free-sibling class on noncyclic record chains,
  W_z/z^2>=beta(R(z))^(-8)/R(z)^2-1/(z-1).
  Properness of psi, or of R, is equivalent to L529. R is the greatest
  function phi with phi(z)<=z and phi(S(n))<=phi(n). These statements do
  not exclude constructing a coercive coupled potential.
status: proved
tier: 0
depends_on: [L6000, L7800, L7822]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:49:18Z
---

# theory/models_computation/pair_trace/L7825_ancestor_pinning

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7825_ancestor_pinning/_proof|_proof]]: Argument and exact scope for L7825.

***

The proof is author-recorded at tier 0; no independent review or formal verification is claimed. The [argument](_proof.md) retains the full scope and remaining gap.

**Dependency roles.** [[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/assets/carry_width_reading/subject/wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds completion on the same distinct positive prefix]]; [[theory/models_computation/pair_trace/L7800_first_hit_potential/_index|L7800 defines the endpoint first-hit kernel]]; [[theory/models_computation/pair_trace/L7822_causal_donor_repayment/_index|L7822 supplies free-donor repayment]].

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
