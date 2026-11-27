---
name: theory/g2_divergence/pole_excursions/L8400_sharp_rational_reference_cost
title: "A sharp rational-reference cost at source 27"
desc: "A sharp rational-reference cost at source 27."
tags: []
sources: []
id: "L8400"
statement: "For shortcut 3x+1, let P={-1,-5,-7,-10,-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34}. If actual finite histories W,V merge 27 and an integer 1<=m<27, their multiplier ratio alpha=P_W/P_V is less than one, and F_W(c)=F_V(p) for a rational c and p in P, then the reduced denominator of c is divisible by 3^27. The bound is attained by the 70-step history W of 27 to 1, V=(10)^12 from m=1, p=-17 and c=65153643739321/3^27, with alpha=3^29/2^46. Every source 2<=n<27 admits a strict smaller-source merge with an integer reference and a phase in P. The source 27 has no smaller equal-price merging source at any time."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T03:20:00Z
updated: 2026-10-28T03:24:49Z
---

# A sharp rational-reference cost at source 27

[[theory/g2_divergence/pole_excursions/_index|..]]

***

**Statement.** For shortcut 3x+1, let P={-1,-5,-7,-10,-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34}. If actual finite histories W,V merge 27 and an integer 1<=m<27, their multiplier ratio alpha=P_W/P_V is less than one, and F_W(c)=F_V(p) for a rational c and p in P, then the reduced denominator of c is divisible by 3^27. The bound is attained by the 70-step history W of 27 to 1, V=(10)^12 from m=1, p=-17 and c=65153643739321/3^27, with alpha=3^29/2^46. Every source 2<=n<27 admits a strict smaller-source merge with an integer reference and a phase in P. The source 27 has no smaller equal-price merging source at any time.

**Standing.** Author-recorded proof, tier 0. No independent review,
Lean warrant, or proof of L528 is claimed.

**Argument.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/rational_references/precision|The complete argument is in the section “The source 27 needs ternary denominator exponent 27”]].

## How to verify

Read the indicated proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/rational_references/evidence/_index|the exact executable-evidence contract]].
The written reductions carry the infinite quantifiers. Finite replay alone
does not prove a universal occurrence statement.

## Roadmap

The stated claim is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/rational_references/_index|The source-descent argument retains the fixed-source rational-contact selection gap]].
