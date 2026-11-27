---
name: theory/g2_divergence/L4565_full_price_depth_obstruction
title: "Affordable full inverse words with unbounded depth-potential gain"
desc: "Convergent inverse words defeat complete-price contraction without any price peak above the initial price."
tags: []
sources: []
id: L4565
statement: |
  For T(x)=(3x+1)/2 on odd x and x/2 on even x, put
  d(x)=v2(x+1), D(x)=max_(s>=0)(3*d(T^s(x))-2*s), and
  K_m(t)=(T^t(m)+1)/(3^O_m(t)/2^t), where O_m(t) counts odd steps.
  Let Phi(D,d)=(6/5)^D*(1+(3/2)^d)/2 and g(x)=3^v3(x+1).
  For integer r>=10 choose e maximally with
  lambda=2^(e+1)*(2/3)^(r+4)<=9/10. There are arbitrarily large
  positive odd K with v3(2^(K+11)-(3^10-2^11))=r+10.
  Set u=64*(2^K+1)/729-1. Then u is an ordinary convergent integer,
  with (D(u),d(u),g(u))=(18,6,81). The inverse word O^4 E O^r E^e
  is literal and positive, where E(x)=2x and O(x)=(2x-1)/3.
  Every vertex has full D>15 and every prefix inverse price is at most
  one. Its final price is in (9/20,9/10], its final source m has
  d(m)=0 and D(m)=3r-2e>(9r-14)/5, and its complete source cost is
  K_m(r+e+5)=lambda*(u+1). The gain of lambda^3*Phi*g tends to infinity.
  Choosing K sufficiently large at each r also defeats contraction
  after multiplying Phi*g by any fixed real powers of complete price
  and shifted ordinary height, or by a uniformly bounded positive
  correction. The cap varies with u; this is not a fixed-budget
  cofinal family or a divergent counterexample.
status: proved
tier: 0
depends_on: ["L4506", "L4564"]
created: 2026-10-27T01:30:50Z
updated: 2026-10-27T01:47:58Z
---

# Affordable full inverse words with unbounded depth-potential gain

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4565_full_price_depth_obstruction/_proof|_proof]]: Complete author-recorded argument with exact hypotheses and remaining scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination, grade or Lean warrant is asserted. The [complete proof](_proof.md)
establishes the displayed statement at this standing.

**Dependency roles.** [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 supplies the full-envelope convention]]. [[theory/g2_divergence/L4564_inverse_depth_density/_index|L4564 supplies the potential and inverse recurrence]]; its averaging conclusion is not a premise.

**Role and limits.** The failed object is the specified potential contraction. Every integer in the construction converges.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/_index|The staggered-exit sketch]] places the result at its
exact link in the whole-target argument. It does not claim a solution of L528.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/evidence/_index|the exact evidence scope]].
The evidence entry point checks finite instances and explicit inequalities;
the infinite conclusions use the written reductions.

## Roadmap

The displayed statement is complete at author standing. Cofinal ordinary
source availability and actual future shallow-depth exits remain open.
