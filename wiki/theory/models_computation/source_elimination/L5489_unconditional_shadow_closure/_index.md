---
name: theory/models_computation/source_elimination/L5489_unconditional_shadow_closure
desc: "A fixed positive source refutes unconditional dominance by the critical compiler's one smaller-rank companion."
tags: []
sources: []
id: L5489
statement: "Let T be the shortcut 3x+1 map and rho(x)=(2/3)^v3(x_odd+1)(x_odd+1). For every positive n divisible by three whose literal prefix is (OOE)^7 OOEOE O, let m=(3n+11)/4. Number the odd checkpoints of each actual orbit from zero. At every pair consisting of source checkpoint j+1 and companion checkpoint j, j>=16, for which the source has not had a canonical rank below rho(n) up to and including that source checkpoint, the companion value is at least the source value."
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T02:20:00Z
updated: 2026-10-27T02:29:44Z
---

# theory/models_computation/source_elimination/L5489_unconditional_shadow_closure

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5489_unconditional_shadow_closure/_refutation|_refutation]]: An actual equality-valuation exit makes the fixed companion smaller than the source before the original rank falls.

***

The [fixed-original refutation](_refutation.md) has author standing at
tier 0. The statement is the dominance premise one would need to extend
the protected integer-affine walk to every guard of a single companion.
It is false even with the actual original ternary guard and a strictly
smaller canonical rank for that companion.

This does not refute termination, other companions, other odd-count
offsets, or the
[[research/models_computation/recursive_source_guards/_guard_closure|conditional induction argument for walks that do retain dominance]].
It locates the missing fractional exit in
[[theory/models_computation/source_elimination/L5488_critical_guard_returns/_index|the same-companion recursive construction]].

[[research/models_computation/recursive_source_guards/evidence/_index|Executable evidence]]
replays both full odd-checkpoint panels and the ordinary-clock rank test.

## Roadmap

The stated universal dominance claim is refuted. Its replacement must
handle the exact fractional transition (Z'+9)/2^b with the original
threshold and both clocks retained; that input remains open.
