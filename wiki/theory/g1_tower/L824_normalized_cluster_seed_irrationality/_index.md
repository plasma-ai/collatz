---
name: theory/g1_tower/L824_normalized_cluster_seed_irrationality
desc: |
  A rational seed on a divergent symbolic schedule bounds each
  fixed cluster's next run-end distance by its logarithmic symbolic
  height. Exact denominator cancellation yields irrationality for
  an arbitrary-choice family of near-critical linear run schedules.
tags: []
sources: []
id: L824
statement: |
  Let d_j,g_j>=1 be integers, r_0=0, r_{j+1}=r_j+d_j+g_j,
  and w=1^{d_0}0^{g_0}1^{d_1}0^{g_1}....
  Put O_n=sum_{t<n}w_t, C_0=0,
  C_{n+1}=3^{w_n}C_n+w_n 2^n,
  Xhat_n=(3^{O_n}+C_n)/2^n,
  B_k=log_2(1+Xhat_{r_k}), and
  nu(w)=-sum_{t>=0}w_t 2^t/3^{O_{t+1}} in Z_2.
  Suppose Xhat_{r_k}->infinity.
  If nu(w) is rational, then for every fixed J>=1,
  limsup_{k->infinity}
  (r_{k+J}-r_k+d_{k+J})/B_k <= 1.
  In particular, for every sequence epsilon_j in {1,2},
  d_j=j+6 and g_j=floor((log_2(3)-1)d_j)-epsilon_j
  define a word with irrational seed. These words satisfy
  Xhat_n->infinity and TENDING: for every V there is N such that
  each t>=N with
  3 runDepth(t+s)-2s <= 3 runDepth(t) for all s>=0
  has runDepth(t)>V. Here runDepth(t) is the number of consecutive
  ones starting at position t, and is zero at a zero.
  Their all-one windows (t,L), with L>=1, satisfy
  floor(log_2(3^{O_t}+C_t))-t-L -> +infinity as t->infinity.
  In contrast, with d_j=floor(log_2(j+1))+6 and the same gap
  rule, every choice sequence still has DIV*, TENDING and that
  window-deficit conclusion, but the displayed cluster ratio
  tends to zero for every fixed J. No seed-value conclusion
  for this latter family is asserted.
status: proved
tier: 1
depends_on: [L823]
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T09:30:47Z
---

# theory/g1_tower/L824_normalized_cluster_seed_irrationality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_proof|_proof]]: Rationality gives an exact fixed-denominator normalized tail.
A finite-unit argument bounds its next-cluster error by its
symbolic height. Arbitrary bounded rounding choices then give
a quadratic-position DIV*/TENDING family with irrational seeds.

[[theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/_index|evidence/]]: Exact controls for near-critical gap rounding, symbolic carry
normalization, two-run distances and the suffix-score formulas.
The finite sample verifies conventions, not irrationality.

***

**Area frame.** [[theory/g1_tower/_index|The tower chapter studies
arithmetic exclusion of divergent symbolic schedules]]. The stated
TENDING condition is the literal implication-form H1 condition.

## Significance

The criterion compares a cluster with the symbolic height at its start,
not the total position. Under a hypothetical rational seed, exact
2-adic divisibility cancels the growing power-of-two denominator of
the normalized tail. Its ordinary height is then controlled by Xhat.
Corvaja–Zannier's finite-unit approximation theorem supplies the
contradiction whenever a fixed cluster exceeds this height by a
fixed factor.

The near-critical family permits independent choices at every run.
Its run starts grow quadratically, so every fixed cluster's
start-position ratio tends to one: the sufficient exclusion in
[[theory/g1_tower/L823_lacunary_run_seed_transcendence/_index|L823]]
does not cover it. The seed theorem requires no recurrence, Mahler
representation or regularity of the choice sequence.

The proof also establishes DIV*, TENDING and strict subcriticality
directly for this family.
It does not exclude every DIV*/TENDING word or settle L527. It gives
irrationality, not transcendence, for the displayed family.
The logarithmic-depth family is an explicit surviving class:
TENDING alone cannot force this criterion's sufficient height margin.

## How to verify

Read [_proof.md](_proof.md), particularly the exact cancellation of
2^r under a rationality assumption, the scalar-product height bound,
and the distinction between a finite cluster and a full prefix.
L823 supplies the literal signed telescope and strict valuation order;
its algebraic-degree conclusion is not needed here.
The published arithmetic input is
[[../library/corvaja_zannier_2002_subspace_applications/theorem_4|Corvaja–Zannier
(2002), Theorem 4]], in the exact-unit specialization stated there.

The [[theory/g1_tower/L824_normalized_cluster_seed_irrationality/evidence/_index|finite
evidence]] checks the normalization, exact gap rounding and cluster
geometry. It proves no infinite irrationality statement.

## Current standing

Proved, tier 1. The whole-conclusion review by an independent surveyor
agent using gpt-6-astra, separately graded by an independent surveyor
using the same model in a distinct fresh context, returned
**refutation-failed** for the exact criterion and both stated families.
The [complete verification record](evidence/verify/_index.md) retains the
review, grade, examined inputs, exact controls and isolation ruling.
Project mathematics is credited to Plasma AI.

The [grade](evidence/verify/grade.md) was void at its own reading solely
for L823's tier-zero standing and prescribed a dependency-ordered pass.
L823 was accepted first on 2026-10-20 under its separately filed review
and grade, covering the unchanged telescope and finite-deletion interface
at nonstale tier 1. That condition is met before accepting L824.
The original grade and its temporal qualification remain unchanged.
The grader found no material excluded exposure on the recorded reading
and communications.

The statement and mathematical proof are the examined text; the
extraction trims only a trailing space at one cut boundary. The
logarithmic-depth seeds and full tower horn remain open. No Lean proof
is asserted.

## Roadmap

- [x] Independently examine the criterion and full family statement,
  recording L823 acceptance before the consuming grade.
- [ ] Exclude rational nonnegative seeds on the surviving DIV*/TENDING
  schedules whose every fixed-cluster ratio satisfies the displayed bound.
