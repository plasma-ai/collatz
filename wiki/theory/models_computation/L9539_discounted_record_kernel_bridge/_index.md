---
name: theory/models_computation/L9539_discounted_record_kernel_bridge
desc: "Polynomial decay of a discounted strict-record inverse kernel conditionally excludes sufficiently fast records of one fixed start."
tags: []
sources: []
id: L9539
statement: |
  For 0<beta<1 and s>1 let K_beta,s(y) sum beta^m/x^s over all literal
  paths x=x0,...,xm=y with 0<xj<y for j<m, including m=0. If there are
  C>0,t>0 and Y with K_beta,s(y)<=C*y^(-t) for all integers y>=Y,
  then every unbounded positive shortcut 3x+1 orbit satisfies
  limsup_i log2(R_i)/tau_i <= log2(1/beta)/t at its strict records.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9539_discounted_record_kernel_bridge

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9539_discounted_record_kernel_bridge/_proof|_proof]]: Author-recorded proof of L9539, including its hypotheses, exact scope and limitations.

[[theory/models_computation/L9539_discounted_record_kernel_bridge/evidence/_index|evidence/]]: Exact rational record kernels through endpoint 2048, native valuation-reset paths and preserved multiplier-three-minus and multiplier-five-plus cycles.

***

Author-recorded proof, tier 0; no independent examination or formal verification.

The [[theory/models_computation/L9539_discounted_record_kernel_bridge/_proof|proof]] gives the
complete argument and its scope. The [local executable evidence](evidence/_index.md) reruns its finite checks. Finite checks support their stated
finite clauses; they are not an independent proof review or an asymptotic
survivor-floor certificate.

## Roadmap

Construct a nonlocal supersolution on the tree of the original endpoint, or another uniform kernel-decay argument. A positive-record-rate exclusion alone would not match a polylogarithmic depth cutoff of exponent 133/10.

The complete conditional consumer is the
[[research/record_depth_duality/characteristic_hard_factors/_index|characteristic hard-factor sketch]]. Its arithmetic floor,
arbitrary-path charge and matching FAST estimate remain separate obligations.
