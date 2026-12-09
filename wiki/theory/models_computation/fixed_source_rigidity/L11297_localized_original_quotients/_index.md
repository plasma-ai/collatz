---
name: theory/models_computation/fixed_source_rigidity/L11297_localized_original_quotients
title: "L11297: localized original-image quotient prices"
desc: "The entire affine gcd pays minimal coefficient clearing, and localized zero-image corrections have the exact real quotient infimum; attainment remains a separate question."
tags: []
sources: []
id: "L11297"
statement: "Let L be the integer window kernel of L11295 and F(lambda)=(a*sum lambda_r*p^r*q^(R-r),odd(h)*sum lambda_r*y_r/q^k) its rank-two integral original-image map for y0=(aN+b)/h, a odd. At coprime odd image (u,v), with K=(R+k)v2(q)+v2(h), clearing any rational lift by its least coefficient denominator D gives entire affine gcd D and primitive form (u,2^K*v-N*u), including when D is even. For any finite prime set S, write Z_(S) for rationals with denominator prime to S and J_S=(F(L) tensor Z_(S)) intersect Z^2. At any z in J_S, localized lifts are dense in the real fiber, so their weighted l1 cost infimum equals the attained real quotient minimum. On the native 243/128 class, a minimally cleared row has coefficient sum a unit modulo 5 exactly when its rational normalized coefficients are 5-integral and v is a unit modulo 5. The guarded infimum need not be attained."
status: "proved"
tier: 0
depends_on: ["L11295"]
created: "2026-10-29T12:30:00Z"
updated: 2026-12-09T08:08:24Z
---

# L11297: localized original-image quotient prices

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11297_localized_original_quotients/_proof|_proof]]: The entire affine gcd pays minimal coefficient clearing, and localized zero-image corrections have the exact real quotient infimum; attainment remains a separate question.

***

**Standing.** Author-recorded proof, tier 0. No independent examination,
eventual height estimate or positive-survivor exclusion is claimed.

[[theory/models_computation/fixed_source_rigidity/L11295_paid_window_contacts/_index|The full window pullback]] supplies the original affine identity and polynomial price comparison. The native stabilization theorem uses this localized image notion; it does not import a height estimate.

The [[research/models_computation/source_arithmetic_tools/rigidity/window_quotients|window quotient sketch]] retains the
exact remaining source-dependent price and consumer gaps.

## How to verify

Read [_proof.md](_proof.md), then run:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --windows-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|finite evidence]] preserves its exact
inputs, full original affine contents and rational optimization bounds.
Finite checks do not establish an infinite or eventual upper estimate.

## Roadmap

The stated affine-gcd clearing and localized real quotient infimum theorem are closed at author standing (tier 0; no independent review or Lean formalization). Resolving attainment and the source-dependent height gaps in [[research/models_computation/source_arithmetic_tools/rigidity/window_quotients|the window-quotients sketch]] remains open.
