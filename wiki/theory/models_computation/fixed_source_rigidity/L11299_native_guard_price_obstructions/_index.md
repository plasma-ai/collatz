---
name: theory/models_computation/fixed_source_rigidity/L11299_native_guard_price_obstructions
title: "L11299: native guarded price and attainment obstructions"
desc: "Exact fixed native sources refute factor-25 guard pricing even after one extra degree, exhibit a cheaper same-source lift, and show that a guarded infimum need not be attained."
tags: []
sources: []
id: "L11299"
statement: "For the complete original-image contact/window norms of L11288 and L11297 at the native 243/128 chart, a modulo-5 unit coefficient-sum guard does not cost at most25 times the unrestricted optimum. At N=1511403748048010407 and word 00010110 the balanced d=4 ratio is 1477348257176344760435/10870757838117174429>135.90; adding window 0 at the same R=5,k=3,K=58 reduces the guarded/unrestricted window ratio to about 11.0058. Nevertheless N=99802932692171431,word 01100010,windows 0,...,5,k=3 has exact ratio771654245124851819705/11727132583814596683>65.80; the full polynomial ratio is also>25. At N=23363736312348891708583,word 0001011011,R=6,k=4 the guarded window infimum is 2118964858121238715536410297456580886528/2645 and is not attained. All optimizations keep both primitive original coordinates free and refund the entire affine gcd."
status: "proved"
tier: 0
depends_on: ["L11288", "L11295", "L11297", "L11298"]
created: "2026-10-29T12:30:00Z"
updated: 2026-12-09T08:08:24Z
---

# L11299: native guarded price and attainment obstructions

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11299_native_guard_price_obstructions/_proof|_proof]]: Exact fixed native sources refute factor-25 guard pricing even after one extra degree, exhibit a cheaper same-source lift, and show that a guarded infimum need not be attained.

***

**Standing.** Author-recorded proof, tier 0. No independent examination,
eventual height estimate or positive-survivor exclusion is claimed.

[[theory/models_computation/fixed_source_rigidity/L11297_localized_original_quotients/_index|The full quotient and density theorem]] supplies the exact price domain and possible nonattainment. [[theory/models_computation/fixed_source_rigidity/L11298_native_local_image_stabilization/_index|The local index theorem]] is compatible with all of these price obstructions.

The [[research/models_computation/source_arithmetic_tools/rigidity/window_quotients|window quotient sketch]] retains the
exact remaining source-dependent price and consumer gaps.

## How to verify

Read [_proof.md](_proof.md), then run:

    uv run --no-sync python -O wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --windows-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|finite evidence]] preserves its exact
inputs, full original affine contents and rational optimization bounds.
Finite checks do not establish an infinite or eventual upper estimate.

## Roadmap

The stated factor-25 guard-price refutation, cheaper same-source lift, and nonattainment witnesses are closed at author standing (tier 0; no independent review or Lean formalization). Closing the source-dependent price and consumer gaps in [[research/models_computation/source_arithmetic_tools/rigidity/window_quotients|the window-quotients sketch]] remains open.
