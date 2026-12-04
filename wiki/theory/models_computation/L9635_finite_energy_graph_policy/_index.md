---
name: theory/models_computation/L9635_finite_energy_graph_policy
desc: "Finite odd-weight graph policies supply residuals on their closed walks, but strict contraction prevents universal coverage of thin words."
tags: []
sources: []
id: L9635
statement: |
  Let a finite directed graph with at least one edge have positive odd integer vertex weights h_v
  and nonempty positive-exponent 3x+1 words on its edges. An edge u->v has
  affine parameters lambda,beta, scaled multiplier mu=lambda*h_v/h_u<1,
  p=beta*h_v/(1-mu), and alpha=(1+mu)/(1-mu). Suppose all edge intervals
  (p-alpha,p+alpha) have a common point. Every nonempty closed walk with
  at least two edges and nonconstant edge fixed points gives, on its complete
  cyclic source, a nonzero even-sum literal residual below two, with support
  two, mass at most 2H and coefficient height at most H, where H=max h_v.
  For any such finite graph with all scaled multipliers below one, even
  without the interval hypothesis, put mu_star=max mu and let k_star be
  the maximum edge-word length. Every represented closed word of total
  length K and exponent weight A satisfies
  A-K log_2(3)>=(K/k_star) log_2(1/mu_star).
  Consequently no fixed such graph represents thin words A=ceil(K log_2(3))
  at unbounded lengths.
status: proved
tier: 0
depends_on: ["L9633"]
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# theory/models_computation/L9635_finite_energy_graph_policy

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9635_finite_energy_graph_policy/_proof|_proof]]: Exact derivation and scope of the claim.

***

A graph fixes a weight-selection rule before receiving a word. [[theory/models_computation/L9633_complete_source_energy_residual/_index|L9633 supplies the closed-walk energy implication]]; multiplying the scaled coefficients supplies the separate coverage bound. The [proof](_proof.md) includes an explicit graph on weights 11, 9 and 7 that accepts infinitely many words containing expanding blocks. A universal proposal must allow its graph or block data to grow.

## Standing and verification

Author-recorded proof, tier 0. No independent review or Lean proof is claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/_index|shared exact evidence]] checks the stated finite witnesses and controls; the infinite conclusion rests on the written proof. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/evidence/main.py
```

## Roadmap

The stated result is proved at author-recorded standing. [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/_index|The residual sketch]] keeps the universal ordinary-source selection problem open. This claim does not prove cycle exclusion.
