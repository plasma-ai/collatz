---
name: theory/models_computation/L10956_zero_exponent_natural_payers
title: "Natural payers have polynomial binary-length growth"
desc: "Support collisions and literal inverse lifts force zero exponential rate and a regular marked-path normal form."
tags: []
sources: []
id: "L10956"
statement: "Let f be represented by finite nonnegative integer binary matrices, with f(1)=0 and f(n)>=f(oddpart(3n+1))+1 on every odd positive n>1 not divisible by 3. After canonical unit gating and trimming, the exponent gamma of L10954 is zero. Consequently f(n)<=C(1+log_2 n)^D on odd units for some C,D; the remaining odd and shortcut stopping counts have a polylogarithmic upper bound. Each recurrent component is unambiguous with edge weights one, and the series is a finite nonnegative weighted sum of counts of marked factorizations through fixed regular languages. This is a necessary condition on a payer, not existence or nonexistence of all such payers."
status: "proved"
tier: 0
depends_on: ["L10954"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Natural payers have polynomial binary-length growth

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10956_zero_exponent_natural_payers/_proof|_proof]]: Argument, imported premises, and exact scope.

[[theory/models_computation/L10956_zero_exponent_natural_payers/evidence/_index|evidence/]]: Finite domains, exact arithmetic and replay limits.

***

**Dependency role.** [[theory/models_computation/L10954_payer_periodic_growth/_index|L10954 supplies the uniform growth bound, constant-radius component and literal inverse lift]].

The support-collision argument covers sparse and reducible representations. Its polynomial conclusion does not supply a paying function. No converse from the Collatz conjecture to this representation or to a polylogarithmic stopping bound is asserted. Complete native cycles remain the controls.

**Standing.** Author-recorded, tier 0. No independent adversarial examination
or formal verification has been completed. Finite checks certify only their
stated finite subjects; the infinite conclusions rest on the proof and its
explicit premises.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/correlated_arithmetic_readouts|whole-integer construction sketch]]
keeps the all-source payer and complete paying-cone obligations open.
The [proof](_proof.md) gives the argument; the
[evidence page](evidence/_index.md) gives the exact replay and its limits.
