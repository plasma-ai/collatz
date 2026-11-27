---
name: theory/models_computation/sparse_transport/L5186_full_real_tail_interval
title: "L5186: The full real tail interval of expanding mixed groups"
desc: "The exact scalar tail set is an interval whose fractional projection is the whole circle."
tags: []
sources: []
id: L5186
statement: "Let c=152597/6561 and a_p=3^(7p+8)/2^(11p+14). Over all infinite symbolic sequences p_i>=14, the convergent tails e_i=c sum_(j>=i) product_(i<=k<j) a_(p_k)^(-1) have exact value set (c,B], B=c*a_14/(a_14-1). Its image modulo one is the whole circle. For any actual finite integer recurrence u_(i+1)=a_(p_i)(u_i+c) and a chosen symbolic continuation, (u_0+e_0) product_(k<i)a_(p_k)=u_i+e_i. This identity gives no proper scalar forbidden arc and does not assert an integer realization of the infinite continuation."
status: proved
tier: 0
depends_on: ["L5184"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T07:59:04Z
---

# L5186: The full real tail interval of expanding mixed groups

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5186_full_real_tail_interval/_proof|_proof]]: The exact scalar tail set is an interval whose fractional projection is the whole circle.

***

Let c=152597/6561 and a_p=3^(7p+8)/2^(11p+14). Over all infinite symbolic sequences p_i>=14, the convergent tails e_i=c sum_(j>=i) product_(i<=k<j) a_(p_k)^(-1) have exact value set (c,B], B=c*a_14/(a_14-1). Its image modulo one is the whole circle. For any actual finite integer recurrence u_(i+1)=a_(p_i)(u_i+c) and a chosen symbolic continuation, (u_0+e_0) product_(k<i)a_(p_k)=u_i+e_i. This identity gives no proper scalar forbidden arc and does not assert an integer realization of the infinite continuation.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5184_mixed_translation_returns/_index|L5184 supplies the mixed-group recurrence being compared with the real series]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent
review or formal verification is claimed. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/_index|exact exit and boundary evidence]] reconstructs the stated finite certificates;
the universal conclusions use the written reductions, not sampling.

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its application
to every original remains open in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/sparse_boundaries|the positive boundary transport sketch]].
