---
name: theory/models_computation/pair_trace/L6044_conditioned_rung_hazard
desc: "Uniform inverse-square rung hazards fail even after prior survival: dense words can release a fixed positive ternary class at arbitrarily large clocks."
tags: []
sources: []
id: L6044
statement: |
  Proposed estimate: there is C<infinity such that for every d>=2,
  with Haar initial ternary coordinate, the conditional probability of
  a first fully guarded gain at 1^d01 given no gain through 1^d0 is
  at most C/[2(3/2)^d]^2. It is false: every such conditional
  probability is at least 253/20736, despite low-count tightness.
status: refuted
tier: 0
depends_on: [L6010, L6038]
created: 2026-10-27T19:01:16Z
updated: 2026-10-27T19:08:14Z
---

# theory/models_computation/pair_trace/L6044_conditioned_rung_hazard

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6044_conditioned_rung_hazard/_refutation|_refutation]]: A common all-odd survivor set inside a ternary cylinder is released by a complete unequal-count head, disproving even history-conditioned inverse-square hazards.

[[theory/models_computation/pair_trace/L6044_conditioned_rung_hazard/evidence/_index|evidence/]]: Complete finite discrepancy closures, positive source pools and rational conditional mass bounds.

***

Let $K(z)$ be the supremum of clocks of fully guarded inverse words
at $z\in\mathbb Z_3$, including the empty word. For a formal word $w$,
$F_w(n)=(3^{|w|_1}n+C_w)/2^{|w|}$ and $A(w)=3^{|w|_1}/2^{|w|}$.
A gain at a prefix is $K(F_w(n))>A(w)$. Sample $n$ with Haar measure
$\mu$ on $\mathbb Z_3$.

For each $d\geq2$, let $S_d$ mean no gain at any prefix of $1^d0$,
and let $E_d$ mean $n\in S_d$ followed by a gain at $1^d01$.
At the odd state after $1^d0$, the first up-rung has threshold

\[
 \theta_d=2(3/2)^d.
\]

The proposed universal estimate $\mu(E_d\mid S_d)\leq C\theta_d^{-2}$,
with a finite $C$ independent of $d$, is false. In fact

\[
 \mu(E_d\mid S_d)\geq\frac{253}{20736}>0\qquad(d\geq2).
\]

The counterexample retains every incoming ternary conductor and has no
low-count gains: these are dense words covered by
[[theory/models_computation/pair_trace/L6038_dense_word_geodesics/_index|the all-length low-count theorem]].
It refutes a conditional hazard estimate, not a fixed-integer JOIN
supplier or the existence of a positive relaxed survivor set for a
particular infinite word.

The [refutation](_refutation.md) builds one positive-measure subset of
$n=60\pmod{81}$ surviving every all-odd prefix. Every point in this
subset first gains at $1^d01$. The fixed ternary integer 60 itself
has that property. No actual binary realization of all these words by
60 is asserted: 60 is even. CRT gives actual positive integer members
of the joining family for each finite $d$; their earliest gain may be
earlier.

## Standing

Author-recorded refutation, tier 0. The [exact evidence](evidence/_index.md)
checks the finite source pool, complete discrepancy closure, conditional
squared-clock sums, and actual CRT lifts.

## Roadmap

The general positive-survival
claim for arbitrary low-count-tight words remains open. A supplier must
track the word-conditioned boundary states or an equivalent joint source
coordinate; absolute rung thresholds alone do not supply the hazard.
