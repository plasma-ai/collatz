---
name: theory/models_computation/pair_trace/L6042_geometric_word_tightness
desc: "Geometric clock growth alone does not leave a positive-measure fully guarded relaxed tight set: the prefix 111100 forces a same-count gain for every ternary coordinate."
tags: []
sources: []
id: L6042
statement: |
  Proposed relaxed implication for the shortcut positive 3x+1 map:
  every infinite binary word with clock A_t=3^O_t/2^t satisfying
  A_t>=1 and A_t>=c*rho^t for some c>0,rho>1 admits a set of
  positive Haar measure of independent initial ternary coordinates with no fully
  guarded incoming gain at any time. It is false for 111100 followed
  by ones forever: at time six, word 11101 gives a full-guard gain
  two for every initial ternary coordinate.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:59:44Z
---

# theory/models_computation/pair_trace/L6042_geometric_word_tightness

[[theory/models_computation/pair_trace/_index|..]]

***

Write $w=111100$ and $v=11101$. Their affine carries are
$C_w=65$ and $C_v=73$, with common odd count four and lengths
six and five. For every ternary initial coordinate $n$,

\[
 F_v\left(\frac{n-1}{2}\right)=F_w(n),\qquad
 2^5C_w-2^6C_v=-2^5\cdot3^4.
\]

Thus the whole $3^4$ guard holds and the relative clock is two.
Every prefix of $1111001^\infty$ has clock at least one, and
$A_t\geq(1/4)(5/4)^t$. The first six times satisfy the latter
directly; later clocks multiply by $3/2>5/4$. Hence the relaxed
gain-free set is empty despite the stated geometric growth.

At the actual positive source 15, the original reaches 20 in six
steps and the new source seven reaches 20 with word $11101$ in
five steps. For multiplier five the corresponding carry difference
is $492$ modulo $625$, so this forced-guard example does not carry
over. The minus map is related by reflection, without a convergence
claim.

[[theory/models_computation/pair_trace/L6039_variable_dense_relaxed_tightness/_index|The dense common-survivor theorem]]
is a valid restricted repair: its hypothesis forbids the two
consecutive zeros in this counterexample and proves the required
low-count exclusion first. Geometric growth alone cannot replace that
hypothesis.

## Verification

Author-recorded, tier 0. The displayed arithmetic is a complete
refutation; no independent review is asserted. The
[terminal-cutoff evidence](../L6041_terminal_digit_cutoff/evidence/_index.md)
also replays this literal witness and its five-map guard failure.

## Roadmap

A fixed-positive-integer entry argument remains open even after
low-count gains are excluded.
