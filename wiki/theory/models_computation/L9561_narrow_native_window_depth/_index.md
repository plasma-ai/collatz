---
name: theory/models_computation/L9561_narrow_native_window_depth
desc: "Distinct native plus-one paths in a multiplicative window of ratio a have linear factor complexity and logarithmic length."
tags: []
sources: []
id: L9561
statement: |
  Let a>=3 be an odd integer and T_a(x)=x/2 for even x,
  (a*x+1)/2 for odd x. If x_0,...,x_L are pairwise distinct positive
  integers on a native T_a path contained in [z,a*z), z>=1 real, then
  L<=2*ceil(log2((a-1)*z)). Its length-r parity factors number at most
  r+1 for every r>=1. This asserts no bound for wider windows.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T13:15:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/L9561_narrow_native_window_depth

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9561_narrow_native_window_depth/_proof|_proof]]: Distinct native plus-one paths in a multiplicative window of ratio a have linear factor complexity and logarithmic length.

***

Author-recorded theorem, tier 0. The [[theory/models_computation/L9561_narrow_native_window_depth/_proof|proof]] gives the argument.

The [[research/record_depth_duality/escaping_images/cutoff_windows/_index|cutoff-window sketch]] states the conditional consumer and the exact remaining inputs. Its [[research/record_depth_duality/escaping_images/cutoff_windows/evidence/_index|executable evidence]] checks native witnesses and finite tests; it supplies no asymptotic premise or independent verification.

## Roadmap

The stated linear factor complexity and logarithmic length bound in a narrow multiplicative window are closed at author standing (tier 0; no independent review or Lean formalization). Closing the cofinal escape inputs in [[research/record_depth_duality/escaping_images/cutoff_windows/_index|the cutoff-window sketch]] remains open.
