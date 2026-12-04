---
name: theory/models_computation/pair_trace/L7828_paid_escape_characterization
desc: "A finite paid escape charge and its untouched original-source tail give a monotone target-equivalent boundary."
tags: []
sources: []
id: L7828
statement: |
  For the full original-source polytope of L7826, let C(Y,N;q) sum
  h_(r_y)(y)^2 q_(y,r_y)/r_y^2 over original y<=Y<=N whose record chain
  first crosses N after its last interior record r_y. Then f_q(x)<=C(Y,N;q)+1/Y
  for every x>N. Put K_N(q)=C(N,N;q), E_N=min_q K_N(q),
  t_N=sum_(y>N)y^(-2), and D_N=E_N+t_N. For M>N,
  E_M<=E_N+sum_(N<y<=M)y^(-2), so D_M<=D_N. The assertions
  (i) for arbitrarily large Y some finite N>=Y and paid q have C(Y,N;q)<=1/Y,
  (ii) D_N tends to zero, and (iii) L529 are equivalent, using L6000.
  The pointwise envelope f_*=inf_q f_q over all finite paid allocations
  retains its birth floor and noncyclic Bellman; Phi_*=f_*^(-1/4)<=sqrt(x)
  has initial charge at most zeta(3/2). Zero limit in (ii) makes Phi_* proper.
  No consistent minimizing discount assignment, excursion rate or time
  truncation is required. The diagonal requirement N=Y fails at Y=4096 for
  any paid kernel; strict loss alone fails on the affine growing control.
status: proved
tier: 0
depends_on: [L6000, L7552, L7826]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:49:18Z
---

# theory/models_computation/pair_trace/L7828_paid_escape_characterization

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7828_paid_escape_characterization/_proof|_proof]]: Argument and exact scope for L7828.

***

The proof is author-recorded at tier 0; no independent review or formal verification is claimed. The [argument](_proof.md) retains the full scope and remaining gap.

**Dependency roles.** [[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/assets/carry_width_reading/subject/wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds completion on the same distinct positive prefix]]; [[theory/models_computation/pair_trace/L7552_normalized_source_trace/_index|L7552 connects fixed-source survival with the original trace]]; [[theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_index|L7826 defines the finite original-source polytope and physical census]].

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
