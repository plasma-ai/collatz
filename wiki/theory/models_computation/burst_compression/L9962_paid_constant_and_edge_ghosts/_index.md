---
name: theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts
title: "Paid constant-window and edge-defect polynomial families"
desc: "Explicit Gaussian rows and an edge-response correction give independent integral polynomial families with positive complete original surplus."
tags: []
sources: []
id: L9962
statement: |
  For n>=2 and T defined in the proof, every constant binary local window has n+1 integral polynomial kernel rows with independent values at 8/9, degree at most n^2 and coordinate coefficient-sum norm at most 2^n. The local window 1 followed by 3n-2 zeros has such a family of degree at most (3n^2-n-2)/2 and coefficient-sum norm at most 2^(2n-1). With E=68n^2+46n and V=120n^2+75n+7, direct homogenization gives complete positive quadratic surplus V-log2(5||r||3^E). These are restricted families, not an arbitrary-word supplier.
status: proved
tier: 0
lean: Collatz.L9962.claim
depends_on: []
created: 2026-10-28T22:00:00Z
updated: 2026-12-09T08:08:24Z
---

# Paid constant-window and edge-defect polynomial families

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts/_proof|_proof]]: Complete author argument with the arithmetic scope and missing quantitative inputs stated.

***

The [proof](_proof.md) constructs the rows, proves evaluation independence and charges the complete original denominator. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/ghost_recovery/evidence/_index|Exact evidence]] reconstructs the families and their full prices. [[theory/models_computation/burst_compression/L9965_cofinal_paid_ghost_supplier/_index|The cofinal arbitrary-word supplier]] remains open.

**Standing.** Proved by the author argument in [_proof.md](_proof.md). The
declaration named in the `lean:` field, `Collatz.L9962.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays as recorded (tier 0).

## Roadmap

The stated constant and edge-response ghost families with positive original surplus are closed at author standing (tier 0), with `Collatz.L9962.claim` landed in the Lean corpus.

- [ ] Independent adversarial verification (tier 1) or whole-statement fidelity audit with a non-author clean Lean gate (tier 2).
- [ ] Resolve [[theory/models_computation/burst_compression/L9965_cofinal_paid_ghost_supplier/_index|the open cofinal arbitrary-word paid ghost supplier L9965]].
