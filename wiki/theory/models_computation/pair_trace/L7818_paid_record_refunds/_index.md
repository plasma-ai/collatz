---
name: theory/models_computation/pair_trace/L7818_paid_record_refunds
desc: "Paid original-source record refunds have a finite Bellman potential and an exact coercivity criterion."
tags: []
sources: []
id: L7818
statement: |
  For the positive shortcut 3x+1 map let S(n), kappa_n be the exact
  first-record forest of L7809. Give each original source discount 1 at
  birth and decrease it only at its own new running records. Write
  A_z=sum_(n<z,S(n)=z) kappa_n^2 W_n and W_z=1+A_z-C'_z, where
  0<=C'_z<=A_z is allocated among the actual incoming source terms.
  Let f(x)=x^(-2)sum_(y first hits x) h_x(y)^2 q_x(y) and Phi=f^(-1/4).
  Then x^(-2)<=f(x)<=zeta(2), Phi(x)<=sqrt(x), and
  sum_y Phi(y)/y^2<=zeta(3/2). At each noncyclic odd x with z=Tx,
  if R_z<=z^2 B(x) and C'_z<=R_z+(1-g_z^6)A_z, where B is the exact
  sibling first-hit contribution and g_z=(2z-1)/(2z), then
  f(Tx)>=g_z^8 f(x). Even inputs have zero record demand and obey the
  same inequality with g=1. Moreover f(x)->0 iff W_z/z^2->0.
  For a construction paid at all noncyclic inputs, this limit is equivalent
  to L529 using L6000. The original trace still starts from mu_0(y)=y^(-2).
status: proved
tier: 0
depends_on: [L7809, L6000]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:34Z
---

# theory/models_computation/pair_trace/L7818_paid_record_refunds

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7818_paid_record_refunds/_proof|_proof]]: Proof of L7818 with complete source, interval and standing qualifications.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or formal verification is claimed.



**Dependency roles.** [[theory/models_computation/pair_trace/L7809_finite_record_forest/_index|L7809 supplies the exact marked finite record forest]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds completion on the same distinct integer prefix]].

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
