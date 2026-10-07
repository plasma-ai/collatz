---
name: research/g2_divergence/c1/word_bound_transport_l107/doors/r1_internal_tightness
desc: |
  The exact per-depth ceiling inside the R1 class. L107(b) is
  correct but non-tight by about 2^d: entailed pre-O E-run parity
  self-improves the base to roughly d + floor(log2 x)/2, and the
  residual true-tree-versus-class delta is an O(d) slot-budget
  term. What the tight R1-internal ceiling is -- and whether any
  class member attains the improved base -- is open.
tags: []
sources: []
status: open
created: 2026-07-23T21:50:00Z
updated: 2026-10-07T21:02:06Z
---

# research/g2_divergence/c1/word_bound_transport_l107/doors/r1_internal_tightness

[[research/g2_divergence/c1/word_bound_transport_l107/doors/_index|..]]

***

**Target.** Determine the tight per-depth skeleton ceiling over the
R1 element-model class: the largest f(d, x) such that some class
member M, element n, realizes #{v in Sk_d(n) : size(v) <= x} =
f(d, x), and the matching upper law.

**What stands.** L107(b) gives the ceiling
(2d + floor(log2 x) + 1)^d from the size laws alone. Two
improvements bracket the answer without closing it. Upper side:
R1's E class law plus the exact O-domain text entail the parity of
every pre-O E-run (the class-entailment result recorded under the
claim number L132), so the class-internal base improves to roughly
d + floor(log2 x)/2 -- only terminal E-runs are unconstrained. A
cheaper mechanism already shaves the (a)-ceiling's 2d constant for
eps = +1 class-wide: the size codomain alone forces O-applicability
only at s >= 2, so every R1 member satisfies
E(w) <= d + floor(log2 x) without invoking the parity entailment at
all.
Lower side: a free-word device (every O available; not an R1 model,
since the O-domain law forbids O immediately after an E-step from
an available class) attains the word-combinatorial count within a
constant factor per fixed d, which certifies the combinatorics but
not R1-internal attainment.

**The open gap.** Between the entailed-parity base and the true
backward tree's base lies an O(d) additive base term from the per-O
slot budget.
Kill-or-confirm shape: construct an R1 element model whose skeleton
counts attain the parity-improved base (confirming that base is
tight), or prove a further class entailment that shrinks the
ceiling to the true tree's (closing the gap from above). Either
outcome sharpens what the class genuinely forgets about the true
tree in the depth channel; the value/anchor channel is separate and
carried by the offset calculus of
[[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153]].
