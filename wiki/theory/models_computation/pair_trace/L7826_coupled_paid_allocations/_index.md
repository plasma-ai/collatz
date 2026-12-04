---
name: theory/models_computation/pair_trace/L7826_coupled_paid_allocations
desc: "Actual nonfree donors yield finite rational paid-source polytopes, exact noncyclic stock aggregation and source-prefix duals."
tags: []
sources: []
id: L7826
statement: |
  For each N>=3, use cumulative original-source discounts at actual own
  records z<=N with z>=3 and z=2 mod 3, birth discount one, and no further
  removal outside this active set. Let R_z be the complete sibling first-hit
  census inside [1,64z], including the self-source and exact omitted pure-dyadic
  birth tail. Let H_z be the transported nonrecord odd-input census in the
  same interval, with its exact omitted pure-dyadic birth tail. Both are affine
  functions of those same cumulative discounts. The rows
  g_z^6 A_z-(W_z-1)<=R_z+(1-g_z^6)H_z, g_z=(2z-1)/(2z), together with
  source-order inequalities define a nonempty compact rational polytope.
  H_z may instead be zero. Every feasible allocation has paid first-hit
  Bellman on noncyclic inputs and initial potential charge at most zeta(3/2).
  On noncyclic active components with the complete census, every source
  column at last active own record r factors by its actual squared clock
  h_r(y)^2. The exact stock projection is 0<=U_z<=A_z, W_z=1+U_z, with
  the factored payment rows. It has a sourcewise proportional expansion.
  For fixed W and original cutoff Y, retaining outside-cohort mass first
  minimizes the y<=Y mass simultaneously at every record and has the exact
  record-forest antichain formula in the proof. For any linear objective and
  nonnegative payment prices, minimizing each source's adjusted coefficients
  over prefixes gives the exact weak dual bound in the proof. No decay
  claim or factorization of an unknown cyclic component is asserted.
status: proved
tier: 0
depends_on: [L7809, L7818]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:49:18Z
---

# theory/models_computation/pair_trace/L7826_coupled_paid_allocations

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_proof|_proof]]: Argument and exact scope for L7826.

***

The proof is author-recorded at tier 0; no independent review or formal verification is claimed. The [argument](_proof.md) retains the full scope and remaining gap.

**Dependency roles.** [[theory/models_computation/pair_trace/L7809_finite_record_forest/_index|L7809 constructs the exact finite record forest]]; [[theory/models_computation/pair_trace/L7818_paid_record_refunds/_index|L7818 supplies the paid first-hit transfer]].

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
