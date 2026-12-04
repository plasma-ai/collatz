---
name: theory/g1_tower/L822_cascade_tower_seed_irrationality
desc: |
  The literal cascade tower with L_i=2^(i+4) and cutoff 25(i+1)
  has an irrational 2-adic seed. Three consecutive run-end units
  cross the height of a moving rational tail. No finite Mahler
  representation or unreviewed membership assertion is a premise.
tags: []
sources: []
id: L822
statement: |
  For each integer i>=1 put L_i=2^(i+4), kappa_i=25(i+1),
  u_{i,0}=3L_i, and, while u_{i,k-1}>kappa_i, define
  D_{i,k}=floor((u_{i,k-1}-3)/5) and
  u_{i,k}=u_{i,k-1}-2D_{i,k}-2.
  Let R_i be the first k with u_{i,k}<=kappa_i.
  Concatenate, for i=1,2,..., the blocks
  0 1^{D_{i,R_i}} 0 1^{D_{i,R_i-1}} 0 ... 1^{D_{i,1}} 0 1^{L_i},
  with exactly one zero preceding each displayed one-run, to form w*.
  For O_t=sum_{s<t}w*_s, the seed
  nu(w*)=-sum_{t>=0} w*_t 2^t/3^{O_{t+1}} in Z_2 is irrational.
  Consequently it is not a nonnegative integer, and no nonnegative
  integer shortcut Collatz orbit has parity word w*.
status: proved
tier: 1
depends_on: []
created: 2026-10-20T00:00:00Z
updated: 2026-12-04T02:58:42Z
---

# theory/g1_tower/L822_cascade_tower_seed_irrationality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L822_cascade_tower_seed_irrationality/_proof|_proof]]: A run-end telescope, exact cascade geometry and a rational
common-denominator estimate verify Corvaja–Zannier's fixed
three-unit approximation theorem for the literal tower.

[[theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/_index|evidence/]]: Exact finite controls for the cascade word, run-end seed telescope,
three-run offsets and rational height-margin arithmetic. These
checks do not prove the infinite approximation or irrationality.

***

**Area frame.** [[theory/g1_tower/_index|The tower chapter studies
which divergent symbolic schedules can have integer seeds]]. This
claim excludes one explicit word by an arithmetic value argument.

## Significance

This is the word in
[[research/spine_potential/g1_tower_kill_l527/leads/reanchor_realizer_pinch/_index|THEOREM
T's cascade construction]], not another word denoted w* elsewhere.
The proof uses its literal recurrence and rederives all required
estimates. It assumes none of THEOREM T's candidate DIV*, H1,
record-depth, or measured seed-digit assertions.

The three selected one-runs are the last two cascade runs and the
anchor in a block. Their joint approximation beats the rational
height of the tail starting before them. This lies outside
[[theory/g1_tower/L781_tower_mahler_linear_obstruction/_index|L781's
excluded finite linear Mahler representations]] and does not consume
that claim or L699.

Only irrationality is asserted. The proof establishes neither
transcendence of this seed, a quantitative digit-growth rate, nor
exclusion of all DIV*/TENDING words. L527 remains open.

## How to verify

Read [_proof.md](_proof.md), especially the constant 2 in the
run-end telescope, the D_2 start position, and the rational
common-denominator height bound. The published input is
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]], at claims-checked standing with its proof read.

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/main.py
```

The finite checks verify construction and normalization conventions,
not irrationality. Their exact coverage is stated in the
[[theory/g1_tower/L822_cascade_tower_seed_irrationality/evidence/_index|evidence
description]].

## Current standing

Proved, tier 1. The [whole-conclusion independent review](evidence/verify/report.md)
examined the literal cascade word and complete irrationality argument on
2026-10-20, with verdict **refutation-failed**; a separate
[independent grade](evidence/verify/grade.md) passed that exact scope.
The reviewer and grader were distinct, each using gpt-6-astra in a fresh
context, separate from authorship. Project mathematics is credited to
Plasma AI.

The grade examined the entire nine-image exposure and all five isolated
out-of-scope diagnostic tokens, including the lower page-320 occurrence,
and ruled the exposure immaterial under the content test. The
[filing account](evidence/verify/_index.md) preserves that reasoning and
the custody limitation. The accepted proof uses the published
Corvaja–Zannier theorem and consumes no project theorem. L823 is contextual,
not a premise.

The accepted consequences are irrationality, nonintegrality and exclusion
of a nonnegative integer shortcut orbit with exactly this parity word.
No transcendence, quantitative digit growth, DIV*/H1/TENDING membership,
Lean proof or resolution of L527 is asserted.

## Roadmap

- [x] Independently examine the whole irrationality argument and the
  exact word it defines; the [review and grade](evidence/verify/_index.md)
  retain the accepted scope.
- [ ] Determine whether a stronger approximation argument proves
  transcendence for this word.
- [ ] Extend the finite-cluster method to schedules for which its
  fixed-dimensional height margin is not yet known.
