---
name: theory/models_computation/pair_trace/L7824_record_height_reductions
desc: "The prescribed record boundary has conditional height consequences without an established strictness separation."
tags: []
sources: []
id: L7824
statement: |
  Let K=8/(1-2^(-1/40)), B=exp(K/3), and J be L7809's prescribed
  exponentially born record mass. If J_z<=4/3 whenever z>=3 has a
  noncyclic odd predecessor, every distinct prefix from y whose last
  input is noncyclic has maximum at most max(y,sqrt(4/3)B*y*2^(y/2)).
  Conversely, if each such prefix from every y>=64 has maximum at most
  2^(y/2), then this noncyclic-predecessor J bound holds.
  Full J_z<=4/3 for z>=3 also bounds a positive cycle's minimum m and
  maximum Z>=3 by Z<=sqrt(4/3)B*m*2^(m/2).
  If epsilon(N)->0 uniformly bounds the original trace above N, then
  every source maximum is bounded by F_epsilon(y)=min{N>=1:
  epsilon(N)<B^(-2)y^(-2)}. Conversely any finite-valued height bound
  F(y) gives the vanishing modulus sum_(y:F(y)>X)y^(-2).
  No strict logical separation between these prescribed bounds and L529
  is established by these implications.
status: proved
tier: 0
depends_on: [L7809, L6000]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:34Z
---

# theory/models_computation/pair_trace/L7824_record_height_reductions

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7824_record_height_reductions/_proof|_proof]]: Proof of L7824 with complete source, interval and standing qualifications.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or formal verification is claimed.



**Dependency roles.** [[theory/models_computation/pair_trace/L7809_finite_record_forest/_index|L7809 supplies the marked scalar boundary and original-source trace]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the completion of each distinct first-hit prefix]].

## Verification

Read the statement and its hypotheses. The
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared evidence reconstructs the exact finite witnesses and omitted-source enclosures]].
From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

Finite checks support the stated arguments; they do not prove the global
coercivity assertion or no divergence.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch identifies the remaining fixed-source obligation]].
