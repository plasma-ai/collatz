---
name: theory/models_computation/pair_trace/L7822_causal_donor_repayment
desc: "Free sibling refunds return as distinct source births, leaving an exact outstanding-source bound along a noncyclic record chain."
tags: []
sources: []
id: L7822
statement: |
  Let R_z=1+sum_(y in D_z) h_z(y)^2, where D_z is any set of actual
  nonself record-free sibling first-hit sources, allowing infinite dyadic
  subfamilies. In the exact paid recurrence W_z=1+max(0,g_z^6 A_z-R_z),
  take a finite noncyclic record chain r_0=n,...,r_J=z>1. Put
  P_j=product_(i=1..j)g_(r_i)^6 kappa_(r_(i-1))^2 and
  E_j=A_(r_j)-kappa_(r_(j-1))^2 W_(r_(j-1)). The donor sets on the
  chain are disjoint. Every donor y<z donated at r_j has a distinct
  self-source birth in a later E_l, with normalized repayment at least
  h_(r_j)(y)^2/P_j. Outstanding donors have y>=z and their charge
  propagated to z, divided by z^2, is at most y^(-2). Consequently
  W_z/z^2 >= P_J W_n/z^2 - sum_(y>=z)y^(-2)
           >= B^(-8)W_n/n^2 - 1/(z-1),
  where B=exp(K/3), K=8/(1-2^(-1/40)), using L6000 on this same prefix.
  This conditional lower bound does not refute L529 or paid coercivity.
status: proved
tier: 0
depends_on: [L7818, L6000]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:34Z
---

# theory/models_computation/pair_trace/L7822_causal_donor_repayment

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7822_causal_donor_repayment/_proof|_proof]]: Proof of L7822 with complete source, interval and standing qualifications.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or formal verification is claimed.



**Dependency roles.** [[theory/models_computation/pair_trace/L7818_paid_record_refunds/_index|L7818 defines the marked paid recurrence and unchanged original weights]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the same-source lower bound on the carry product]].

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
