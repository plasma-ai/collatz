---
name: theory/models_computation/source_elimination/L5482_integral_cut_relay
desc: "A changing forward meeting relays the integral shadow -3 to -5 and gives a guarded local contraction."
tags: []
sources: []
id: L5482
statement: "Let T be the shortcut 3x+1 map. Let s>=2, h>=1 and C,A be positive odd integers satisfying 3^s C=1+2^(h+1)A and A=3^(-h) mod4. Put X=3^s C-3. For every integer 1<=b<=floor(s/2), put m=3^(s-2b)8^b C-5. Then X has literal forward word E O^h EE, the inverse word OE O^(h-1) EE (EOO)^b is literal from its endpoint to m, T^(h+3)(X)=T^(h+3+3b)(m), and 0<m<(8/9)X. The transition before the repeated cycles sends X to X-2 and leaves the exponent s unchanged."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5482_integral_cut_relay

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5482_integral_cut_relay/_proof|_proof]]: Literal words at an integral cut and a repeated -5 cycle prove the local relay without consuming an original ternary guard.

[[theory/models_computation/source_elimination/L5482_integral_cut_relay/evidence/_index|evidence/]]: Exact guards, local companions, signed boundaries and native control cycles for the integral-cut relay.

***

The [proof](_proof.md) is author-recorded, tier 0. The source X is
divisible by three, so it has no odd inverse. A different forward meeting
nevertheless gives a smaller positive companion. This is a local statement
about X, not a comparison with the original source of an arbitrary earlier
merger. Such a comparison must retain the original rank threshold.

The example s=2,C=5,h=1 has X=42, m=35 and
T^4(42)=T^7(35)=8. The [evidence](evidence/_index.md) checks 126 guarded
parameter choices, their one-cycle and maximal-cycle companions, signed
occupation boundaries, and the four complete native control cycles.

The [[research/models_computation/recursive_source_guards/_index|recursive guard sketch]]
uses this as a transition through a nonperiodic integral shadow, alongside
[[theory/models_computation/source_elimination/L5481_shadow_cycle_compilation/_index|L5481's periodic-root compiler]].
Neither result supplies a complete selector on the complementary guards.

## Roadmap

The stated integral-cut shadow relay from $-3$ to $-5$ is closed at author standing (tier 0; no independent review or Lean formalization). Supplying a complete selector on complementary guards that preserves the original rank threshold in [[research/models_computation/recursive_source_guards/_index|the recursive source-guard sketch]] remains open.
