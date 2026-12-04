---
name: theory/models_computation/sparse_transport/L8092_simple_stopped_occupation
title: "L8092: Sublinear occupation of finite simple stopped paths"
desc: "Sublinear occupation of finite simple stopped paths."
tags: []
sources: []
id: "L8092"
statement: "For a deterministic killed map Q on a countable set and a nonnegative summable source a, assign each source a stopping time tau in the nonnegative integers or infinity, no later than killing and with no repeated state before stopping. Let U_N be the positive occupation up to min(N,tau), keeping every original atom unchanged. Then ||U_N||_2^2=o(N) if and only if every positive-weight stopped path is finite. No finite first moment of tau is required. If b is the positive measure of actual finite exits, including untouched sources at tau=0, then w_N(a)<=U_N+w_N(b); consequently finite stopped paths and ||w_N(b)||_2^2=o(N) imply the same estimate for a."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T03:17:53Z
---

# L8092: Sublinear occupation of finite simple stopped paths

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8092_simple_stopped_occupation/_proof|_proof]]: Complete author argument and exact limitations.

***

For a deterministic killed map Q on a countable set and a nonnegative summable source a, assign each source a stopping time tau in the nonnegative integers or infinity, no later than killing and with no repeated state before stopping. Let U_N be the positive occupation up to min(N,tau), keeping every original atom unchanged. Then ||U_N||_2^2=o(N) if and only if every positive-weight stopped path is finite. No finite first moment of tau is required. If b is the positive measure of actual finite exits, including untouched sources at tau=0, then w_N(a)<=U_N+w_N(b); consequently finite stopped paths and ||w_N(b)||_2^2=o(N) imply the same estimate for a.

## Scope and significance

This weakens a sufficient assembly hypothesis from finite total stopped
mass to finite stopping of each atom. It leaves the pointwise extinction
and full positive residual estimates as separate obligations.

## Standing and verification

Complete author-recorded argument, tier 0. No independent review or formal
verification is asserted. The [proof](_proof.md) states every consumed
algebraic and arithmetic input. No external source theorem is imported.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/kernel_lifts/_index|The exact finite evidence checks the constructions, complete original-source inputs and controls]].
Run its documented entry point from the repository root. The finite checks
do not prove an all-width coefficient estimate.

## Roadmap

No obligation remains for the stated proposition.
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/kernel_lifts|The contact-kernel sketch retains the native supply, coefficient-price and full positive residual gaps]].
