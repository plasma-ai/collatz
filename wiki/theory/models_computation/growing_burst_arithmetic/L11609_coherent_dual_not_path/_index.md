---
name: theory/models_computation/growing_burst_arithmetic/L11609_coherent_dual_not_path
title: "Local coherent source duals need not come from a path"
desc: "Local coherent source duals need not come from a path."
tags: []
sources: []
id: L11609
statement: "In the proper GE chart q=128,p=243,c=115 with y0=42320696565383753730142410189463477631 and its 20 legal digits 10110001001001011101, set u5=y5-128^8 and uj=yj otherwise. At N=8 and N=10, b=N+1,L=floor(3N/4), let K_N annihilate the L digit windows e_(b+t-i). The functionals g_N(a)=sum a_i u_(b-i)/128^L are integral, have the source-envelope dual bound, use the same positive overlapping coordinates u<=y, and satisfy 243^(L+1)g_N(a)+115R_N(a)=0 mod128 with the actual next residual. Nevertheless at either scale no rational path of that word with carry 115 represents g_N on K_N. Thus those finite local conditions do not imply rational-path origin. An all-scale theorem with additional absolute smallness is not refuted."
status: proved
tier: 0
depends_on: ["L11608"]
created: 2026-10-29T12:10:00Z
updated: 2026-12-09T08:08:24Z
---

# Local coherent source duals need not come from a path

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11609_coherent_dual_not_path/_proof|_proof]]: Complete author argument at the stated scope.

***

In the proper GE chart q=128,p=243,c=115 with y0=42320696565383753730142410189463477631 and its 20 legal digits 10110001001001011101, set u5=y5-128^8 and uj=yj otherwise. At N=8 and N=10, b=N+1,L=floor(3N/4), let K_N annihilate the L digit windows e_(b+t-i). The functionals g_N(a)=sum a_i u_(b-i)/128^L are integral, have the source-envelope dual bound, use the same positive overlapping coordinates u<=y, and satisfy 243^(L+1)g_N(a)+115R_N(a)=0 mod128 with the actual next residual. Nevertheless at either scale no rational path of that word with carry 115 represents g_N on K_N. Thus those finite local conditions do not imply rational-path origin. An all-scale theorem with additional absolute smallness is not refuted.

## Standing and verification

Author-recorded, tier 0. Read [[theory/models_computation/growing_burst_arithmetic/L11609_coherent_dual_not_path/_proof|the complete argument]] and run [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/evidence/_index|the exact certificate checker]]. The finite checks are not independent review or a proof of an infinite Collatz exclusion.

## Scope and remaining question

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|directional construction and its cumulative gap]] places this result in the one-source proof sketch. No cofinal bounded-price estimate is asserted.

## Roadmap

The stated finite counterexample showing local coherent duals need not originate from a rational path is closed at author standing (tier 0; no independent review or Lean formalization). Testing all-scale smallness hypotheses and proving a cofinal bounded-price estimate in [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/terminal_lifts/directional_charge|the directional-charge sketch]] remain open.
