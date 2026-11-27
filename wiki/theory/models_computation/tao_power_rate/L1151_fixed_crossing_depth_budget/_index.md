---
name: theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget
title: "L1151: a depth budget for every fixed number of crossings"
desc: "The Subspace Theorem bounds the total remaining depth of a fixed number of bounded-height black-triangle crossings by n log 3 plus o(n)."
tags: []
sources: []
id: "L1151"
statement: "For every fixed epsilon in (0,1/100), positive integer R, and B,eta > 0, all sufficiently large n have the following property uniformly in primitive xi modulo 3^n: every sequence of at most R maximal black triangles with top-height span at most Bn and entry heights e_i > l_(i-1) has sum_i (l_i-e_i) log 2 <= n log 3 + eta n, where entries lie in their triangles."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-24T10:51:25Z
updated: 2026-10-24T10:51:25Z
---

# L1151: a depth budget for every fixed number of crossings

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_proof|_proof]]: Finite-place linear forms control separated heights; maximality treats three corners, and retaining deep entries proves the fixed-R budget.

[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/budget_limits|budget_limits]]: Periodic-height and constant-error counterexamples delimit the arithmetic crossing-budget statements without refuting exponential mixing.

[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/evidence/_index|evidence/]]: Exact integer checks of the periodic-height and constant-excess triangle families; no finite check certifies the asymptotic budget.

***

## Statement

Fix $0<\epsilon<1/100$, a positive integer $R$, and $B,\eta>0$.
For all sufficiently large $n$, uniformly in $3\nmid\xi$, every stopped
chain of at most $R$ black triangles with top-height span at most $Bn$
satisfies

$$\sum_i (l_i-e_i)\log2\leq n\log3+\eta n.$$

The same assertion holds for any ordered triangle entries with
$e_i>l_{i-1}$, even without imposing the marked-walk law.
[[theory/models_computation/tao_power_rate/notation|The notation page]] defines the triangles and depths.
The threshold may depend on $R,B,\eta,\epsilon$ and is ineffective.
This order of quantifiers does not permit $R$ to grow with $n$.

## Standing and verification

**Proved, author-recorded (tier 0).** The
[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/_proof|proof]] applies the classical Subspace Theorem with rational
forms at the places infinity, two, and three. It first controls separated
top heights, then discards small crossing depths. A supporting lemma also
controls three complete triangle sizes without a height-separation condition.
The deep imported theorem is
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|the finite-place Subspace Theorem]],
whose application, rather than its proof, is checked here.

There is no independent review or Lean proof. Mathematical verification must
check the local form products and the exceptional hyperplanes. The
[[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/budget_limits|two exact counterexample families]] delimit stronger
variants; their [[theory/models_computation/tao_power_rate/L1151_fixed_crossing_depth_budget/evidence/_index|integer evidence]] is independently
rerunnable and does not prove the asymptotic theorem by finite testing.

## Roadmap

- [x] Prove the separated-height estimate and its fixed-number crossing-depth corollary.
- [x] Classify the three-coordinate exceptional relations using left maximality.
- [ ] Independently examine these arithmetic arguments before substantial downstream use.
- [ ] Address [[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|the open sparse-chain statement]], whose number of crossings can grow.

The [[theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_index|probabilistic bridge]] uses this fixed-number bound to
exclude bounded chains as the source of a failure of exponential mixing.
