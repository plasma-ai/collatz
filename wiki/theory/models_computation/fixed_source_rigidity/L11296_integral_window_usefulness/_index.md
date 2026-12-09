---
name: theory/models_computation/fixed_source_rigidity/L11296_integral_window_usefulness
title: "L11296: integral small-mass usefulness and exact tail cancellation"
desc: "Small integral coefficient mass excludes source-zero rows on a positive ordinary infinite path; a genuine infinite control refutes the rational-coefficient extension."
tags: []
sources: []
id: "L11296"
statement: "In L11295 on an infinite positive integer binary path, let nonzero integral lambda have max(sum lambda_r^+,sum lambda_r^-)<=q-1 and k zero window convolutions. Then W=sum |lambda_r| y_r>=q^k. The conclusion extends to a positive rational path of fixed odd denominator D with floor q^k/D, but fails for arbitrary odd-denominator rational coefficients: on the infinite 3/2 path from 1, lambda_1=-4/101,lambda_4=1/101 gives one zero window, zero source value and W=16/101<2. With rho=p/q, beta=q/p, theta=lim y_j beta^j and t_r=theta rho^r-y_r, every finite rational length-k relation satisfies Phi_0=theta*Lambda(rho)-beta^k*sum lambda_r*t_(r+k), Lambda=sum lambda_r X^r; hence theta*rho^k*|Lambda(rho)|>sum |lambda_r| certifies nonzero value."
status: "proved"
tier: 0
depends_on: ["L11295"]
created: "2026-10-29T12:30:00Z"
updated: 2026-12-09T08:08:24Z
---

# L11296: integral small-mass usefulness and exact tail cancellation

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11296_integral_window_usefulness/_proof|_proof]]: Small integral coefficient mass excludes source-zero rows on a positive ordinary infinite path; a genuine infinite control refutes the rational-coefficient extension.

***

**Standing.** Author-recorded proof, tier 0. No independent examination,
eventual height estimate or positive-survivor exclusion is claimed.

[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|Paid window identities]] supply the same-path divisibility. This claim does not apply its integer mass condition to coefficients normalized by an arbitrary odd affine refund.

The [[research/models_computation/source_arithmetic_tools/rigidity/window_quotients|window quotient sketch]] retains the
exact remaining source-dependent price and consumer gaps.

## How to verify

Read [_proof.md](_proof.md), then run:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --windows-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|finite evidence]] preserves its exact
inputs, full original affine contents and rational optimization bounds.
Finite checks do not establish an infinite or eventual upper estimate.

## Roadmap

The stated integral coefficient-mass exclusion of source-zero rows and its rational counterexample are closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-dependent price and consumer gaps in [[research/models_computation/source_arithmetic_tools/rigidity/window_quotients|the window-quotients sketch]] remains open.
