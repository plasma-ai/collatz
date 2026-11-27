---
name: theory/models_computation/pair_trace/L7823_interval_refund_coercivity
desc: "Open coercivity of the complete physical-interval refund recurrence, equivalently an exact fixed-source product test."
tags: []
sources: []
id: L7823
statement: |
  For the specific finite-interval supplier Rhat_z and proportional record
  discounts of L7821, W_z/z^2 tends to zero as z tends to infinity.
  Equivalently f(x)->0 for the marked first-hit kernel of L7818.
  Equivalently, on every original positive source with infinitely many
  records, either some rho_j=1 or sum_j rho_j diverges, where
  rho_j=min(1,Rhat_(r_j)/(g_(r_j)^6 A_(r_j))) at its successive records.
  These assertions are open and, by the proved payment and L6000,
  equivalent to L529. Deep resets with changing sources do not establish them.
status: open
depends_on: [L7821, L7818, L6000]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:25:34Z
---

# theory/models_computation/pair_trace/L7823_interval_refund_coercivity

[[theory/models_computation/pair_trace/_index|..]]

***

This assertion is open. No verification tier is claimed.


For proportional allocation,

\[
q_J=\prod_{j=1}^Jg_{r_j}^6\prod_{j=1}^J(1-\rho_j).
\]

L6000 bounds the first product away from zero on an infinite distinct
source path. The second tends to zero precisely if a factor is zero or
\(\sum_j\rho_j=\infty\). For a fixed source with infinitely many records,
its normalized clock is bounded below by \(B^{-2}y^{-2}\); thus
coercivity forces its discounts to vanish. Conversely, discount decay
for all such sources, finite maxima for the others, and domination by
\(y^{-2}\) imply coercivity by splitting off a finite original-source set.
These are characterizations, not a proof of the asserted decay.

[[theory/models_computation/pair_trace/L7822_causal_donor_repayment/_index|The causal repayment theorem keeps every free donor's later side arrival]].
The missing estimate must act on that same fixed-source budget. The
[[research/spine_potential/reachable_pair_potential/refund_boundary|refund boundary describes the first-tested nonfree interval extension]].


**Dependency roles.** [[theory/models_computation/pair_trace/L7821_deep_interval_refunds/_index|L7821 defines the specific interval supplier and proves its payment]]; [[theory/models_computation/pair_trace/L7818_paid_record_refunds/_index|L7818 proves the coercivity reduction and conditional whole-win consumer]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the product of carry factors on each fixed source]].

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

The missing implication remains open. The
[[research/spine_potential/reachable_pair_potential/proof_sketch|complete sketch identifies the remaining fixed-source obligation]].
