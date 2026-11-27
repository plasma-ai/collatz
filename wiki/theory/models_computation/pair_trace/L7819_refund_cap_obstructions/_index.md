---
name: theory/models_computation/pair_trace/L7819_refund_cap_obstructions
desc: "Constant refund caps and two own-slack repairs retain an unaged boundary, while critical deletion fails at 27."
tags: []
sources: []
id: L7819
statement: |
  Let U_z=1+sum_(S(n)=z) kappa_n^2 U_n and
  U_g,z=1+g_z^6 sum_(S(n)=z) kappa_n^2 U_g,n. For any constant 0<=C<9/4,
  the recurrence W_z=1+max(0,sum kappa_n^2 W_n-C) satisfies
  (1-4C/9)U_z+4C/9<=W_z<=U_z for every z. Every C>=9/4 fails
  the complete Bellman inequality at the actual noncyclic input 27,
  independently of the allocation of other discounts. With U^(>8) born
  only at labels above 8, the paid cap C_z=4/3+3(1-g_z^6) satisfies
  W_z>=alpha_* U_z^(>8)+1-alpha_*, alpha_*=63270689/765314352.
  The paid recurrence W_z=1+max(0,g_z^6 A_z-4/3) satisfies
  W_z>=alpha U_g,z^(>8)+1-alpha, alpha=501606803/2315685267,
  where U_g has record-edge coefficient g_z^6 kappa_n^2.
  Using L6000, U_g^(>8)>=exp(-2K)U^(>8), K=8/(1-2^(-1/40)).
  These are declared-class comparisons, not refutations of coercivity.
status: proved
tier: 0
depends_on: [L7818, L6000]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:34Z
---

# theory/models_computation/pair_trace/L7819_refund_cap_obstructions

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7819_refund_cap_obstructions/_proof|_proof]]: Proof of L7819 with complete source, interval and standing qualifications.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or formal verification is claimed.



**Dependency roles.** [[theory/models_computation/pair_trace/L7818_paid_record_refunds/_index|L7818 supplies exact refund payment and marked source realization]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the complete sourcewise carry product]].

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
