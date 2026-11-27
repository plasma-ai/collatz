---
name: theory/models_computation/pair_trace/L6018_short_count_barrier_alternative
desc: "A 44-symbol integer prefix refutes the alternative between a gain with no larger odd count and resolution of every nearby source by the original horizon."
tags: []
sources: []
id: L6018
statement: |
  For every positive odd integer n and t>=1, write x=T^t(n),
  A=3^O/2^t, L=x/A and J=(x+1)/A for the positive shortcut
  3x+1 map. Suppose every coefficient prefix through t is
  noncontracting and no positive integer head into x with
  odd count P<=O has clock greater than A.
  Then for every odd integer y with n<y<L there is an integer 0<=h<=t
  such that A_h(y)<1, T^h(y)/A_h(y)>=L, or
  (T^h(y)+1)/A_h(y)>=J.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:04:31Z
---

# theory/models_computation/pair_trace/L6018_short_count_barrier_alternative

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/_refutation|_refutation]]: Exact word conductors exhaust every short-count improvement at a noncontracting 44-symbol prefix, while a larger nearby source evades both completion tests.

[[theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/evidence/_index|evidence/]]: Optimization-safe exact exhaustion of short-count gains and equal-clock words accompanies the fixed integer side-survival counterexample.

[[theory/models_computation/pair_trace/L6018_short_count_barrier_alternative/word_guards|word_guards]]: Exact word and source-digit separation preserves every ternary conductor; the least binary realizer has the least ternary endpoint residue.

***

The [refutation](_refutation.md) uses the actual source
\(n=16199998659579\), the word \((11011011010)^4\), and
\(y=n+4\). It exhausts all strict improvements with \(P\leq28\),
not a capped inverse-depth search. The equal-clock word is also
unique.

## Verification

Author-recorded refutation, tier 0. The [evidence](evidence/_index.md)
uses exact integer and rational arithmetic and a decreasing-count
recursion, cross-checked against literal small-word enumeration
and a separate retained shortest-word implementation. There is
no independent review or Lean verification.

## Roadmap

The stated finite alternative is false. Improvements with
\(P>28\), universal source order, and first-gain existence remain
open. This is not a proof that the displayed original head is
maximal among all counts.
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/completion_comparison|The construction page gives the longer-prefix repair and its limitation]].
