---
name: theory/models_computation/growing_burst_arithmetic/L11610_source_dual_minimum_control
title: "The intrinsic source dual and exact ceiling minima"
desc: "The intrinsic source dual and exact ceiling minima."
tags: []
sources: []
id: L11610
statement: "For a positive integer binary-chart path qy'=py+(p-q)e, let K_N be its L=floor(3N/4) digit-window kernel on b=N+1 coordinates and H(a)=sum |a_i|(q/p)^i. The integral functional f_N(a)=sum a_i y_(b-i)/q^L has intrinsic dual norm at most U_N=(y0+1)(p/q)^b/q^L. If f_N!=0 and d=gcd f_N(K_N), the last successive minimum obeys lambda_last(K_N,H)>=d/||f_N||_*>=1/U_N. On the fixed positive ceiling path p=3,q=2,y0=2, at every N=24,32,40,48,56,64,72 the primitive source functional is exactly a shortest nonzero integral dual vector. At N24 its norm and the first dual minimum are 20617356163113/89957879273290. This finite shortest-direction assertion does not hold for every finite native GE source: the proper GE witness of L11608 at N4,8,10 has a shorter independent coordinate functional."
status: proved
tier: 0
depends_on: ["L11608"]
created: 2026-10-29T12:10:00Z
updated: 2026-12-09T08:08:24Z
---

# The intrinsic source dual and exact ceiling minima

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11610_source_dual_minimum_control/_proof|_proof]]: Complete author argument at the stated scope.

***

For a positive integer binary-chart path qy'=py+(p-q)e, let K_N be its L=floor(3N/4) digit-window kernel on b=N+1 coordinates and H(a)=sum |a_i|(q/p)^i. The integral functional f_N(a)=sum a_i y_(b-i)/q^L has intrinsic dual norm at most U_N=(y0+1)(p/q)^b/q^L. If f_N!=0 and d=gcd f_N(K_N), the last successive minimum obeys lambda_last(K_N,H)>=d/||f_N||_*>=1/U_N. On the fixed positive ceiling path p=3,q=2,y0=2, at every N=24,32,40,48,56,64,72 the primitive source functional is exactly a shortest nonzero integral dual vector. At N24 its norm and the first dual minimum are 20617356163113/89957879273290. This finite shortest-direction assertion does not hold for every finite native GE source: the proper GE witness of L11608 at N4,8,10 has a shorter independent coordinate functional.

## Standing and verification

Author-recorded, tier 0. Read [[theory/models_computation/growing_burst_arithmetic/L11610_source_dual_minimum_control/_proof|the complete argument]] and run [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|the exact certificate checker]]. The finite checks are not independent review or a proof of an infinite Collatz exclusion.

## Scope and remaining question

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|directional construction and its cumulative gap]] places this result in the one-source proof sketch. No cofinal bounded-price estimate is asserted.

## Roadmap

The stated intrinsic source-dual bound and finite ceiling-path minima are closed at author standing (tier 0; no independent review or Lean formalization). Proving a cofinal bounded-price estimate on native sources in [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|the directional-charge sketch]] remains open.
