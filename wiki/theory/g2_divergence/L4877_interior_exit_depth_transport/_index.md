---
name: theory/g2_divergence/L4877_interior_exit_depth_transport
title: "Interior exits suffice for complete depth transport"
desc: "A bound on input zeros and on common odd segments that end inside a companion odd run controls the complete future envelope; benign common segments need no bound."
tags: []
sources: []
id: L4877
statement: |
  For shortcut 3x+1, fix an odd ordinary n>=3, h=(n-1)/2,
  X_t=T^(t+1)(n), Y_t=T^t(h), and
  D_z(t)=sup_(u>=0)[3 v2(T^(t+u)(z)+1)-2u].
  Let J,H be nonnegative integers. Suppose that for every s>=t0,
  the next d=v2(Y_s+1) steps contain at most J input-even states,
  and v2(X_s+1)<=H whenever v2(X_s+1)<v2(Y_s+1).
  Then D_h(t)<=D_n(t+1)+5J(H+1) for every t>=t0.
  In particular a tail odd-count lag in [A,B], for integers A<=B,
  supplies J=B-A.
  No bound is required on a common odd segment reaching the end
  of the companion's odd run.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:27:30Z
---

# Interior exits suffice for complete depth transport

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4877_interior_exit_depth_transport/_proof|_proof]]: Last-interruption charging, exact all-sign entry and exit maps, and the limits of a valuation-only supplier.

[[theory/g2_divergence/L4877_interior_exit_depth_transport/evidence/_index|evidence/]]: Exact all-sign entry and exit checks on nine complete ordinary histories, last-interruption bounds, complete envelopes, and finite valuation controls.

***

**Standing.** Author-recorded, tier 0. The result is conditional on the
two stated bounds. Neither is asserted for every divergent H2 source.

The [proof](_proof.md) gives the complete-future estimate and the exact
entry and exit maps for positive and negative lags. This sharpens the
hypotheses of the
[[theory/g2_divergence/L4873_half_source_valuation_locking/_index|global valuation consumer]],
which is context rather than a premise of this elementary argument.

## Roadmap

The stated implication is proved. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_carry_locking|original-source sketch]]
retains the separate supplier of the bounds. Exact entry valuations do
not bound their odd units or force recurrence on one original.

## How to verify

Read the [proof and controls](_proof.md). From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4877_interior_exit_depth_transport/evidence/main.py
```

The [[theory/g2_divergence/L4877_interior_exit_depth_transport/evidence/_index|evidence scope]]
distinguishes complete checks of selected ordinary histories from a
universal sourcewise assertion.
