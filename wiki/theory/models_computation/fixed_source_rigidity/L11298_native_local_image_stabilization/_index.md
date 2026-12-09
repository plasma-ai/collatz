---
name: theory/models_computation/fixed_source_rigidity/L11298_native_local_image_stabilization
title: "L11298: eventual native image congruence of index 25"
desc: "A prefix-count rank condition identifies the exact GE native 5-primary image lattice; infinite positive ordinary survival supplies eventual rank but no affordable horizon."
tags: []
sources: []
id: "L11298"
statement: "For a positive integer binary path q*y_(j+1)=p*y_j+(p-q)*e_j with p=243,q=128 and y0=(115N+251)/36=106 mod115, let H_(r,i)=e_(r+i), 0<=r<=R,0<=i<k, T_r=sum_(j<r)e_j, L=ker_Z H^t, and J its original-image lattice from L11297. If rank_F5[H,1,T]=k+2, then (J tensor Z_(5)) intersect Z^2 is exactly {(u,v):u=10*3^(R+k)*v mod25}, of index 25. Under hypothetical infinite positive ordinary survival this rank condition holds for all sufficiently large R at each fixed k. The image index is also eventually odd, so the same integral image set holds for localization at {2,5}. No effective R(k), coefficient price or survivor exclusion is asserted."
status: "proved"
tier: 0
depends_on: ["L11295", "L11296", "L11297"]
created: "2026-10-29T12:30:00Z"
updated: 2026-12-09T08:08:24Z
---

# L11298: eventual native image congruence of index 25

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11298_native_local_image_stabilization/_proof|_proof]]: A prefix-count rank condition identifies the exact GE native 5-primary image lattice; infinite positive ordinary survival supplies eventual rank but no affordable horizon.

***

**Standing.** Author-recorded proof, tier 0. No independent examination,
eventual height estimate or positive-survivor exclusion is claimed.

[[theory/models_computation/fixed_source_rigidity/L11297_localized_original_quotients/_index|Localized quotient pricing]] makes the identified image lattice usable without an extra coefficient-clearing charge. [[theory/models_computation/fixed_source_rigidity/L11296_integral_window_usefulness/_index|Ordinary nonperiodicity]] supplies eventual rank; the horizon and real quotient price remain open.

The [[research/models_computation/source_arithmetic_tools/rigidity/window_quotients|window quotient sketch]] retains the
exact remaining source-dependent price and consumer gaps.

## How to verify

Read [_proof.md](_proof.md), then run:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --windows-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|finite evidence]] preserves its exact
inputs, full original affine contents and rational optimization bounds.
Finite checks do not establish an infinite or eventual upper estimate.

## Roadmap

The stated GE native 5-primary image-lattice stabilization theorem is closed at author standing (tier 0; no independent review or Lean formalization). Bounding the stabilization horizon and real quotient price in [[research/models_computation/source_arithmetic_tools/rigidity/window_quotients|the window-quotients sketch]] remains open.
